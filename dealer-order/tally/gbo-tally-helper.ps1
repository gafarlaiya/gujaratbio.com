# GBO Tally helper
# Runs on the office computer that has TallyPrime. Every 15 seconds it asks the GBO team desk
# for orders the team marked "Send to Tally", posts each one to TallyPrime on this computer
# (localhost port 9000) and reports the Tally voucher number or Tally's error back to the team desk.
#
# It needs tally-key.txt (made on the team page, Prices tab, Tally Prime) in this same folder.
# That key can only collect orders for Tally and report the result. Keep it on this computer only.
# A log is kept in tally-helper.log in this folder.

$ErrorActionPreference = 'Stop'
try { [Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12 } catch {}

$Here   = Split-Path -Parent $MyInvocation.MyCommand.Path
$Api    = 'https://filbmvtclfcrrvxckema.supabase.co/rest/v1/rpc/'
$Pub    = 'sb_publishable_qbndsVEhemxGLYZa6P3PyQ_iDNmsmmT'   # public page key, same as the order page
$Tally  = 'http://localhost:9000'
$Every  = 15
$Log    = Join-Path $Here 'tally-helper.log'

function Write-Log([string]$m) {
  $line = (Get-Date -Format 'yyyy-MM-dd HH:mm:ss') + '  ' + $m
  try {
    if ((Test-Path $Log) -and ((Get-Item $Log).Length -gt 2MB)) { Move-Item $Log ($Log + '.old') -Force }
    Add-Content -Path $Log -Value $line -Encoding UTF8
  } catch {}
  Write-Host $line
}

# Only one helper at a time
$created = $false
$mutex = New-Object System.Threading.Mutex($true, 'GBOTallyHelper', [ref]$created)
if (-not $created) { Write-Host 'The GBO Tally helper is already running.'; exit }

function Get-Key {
  $f = Get-ChildItem -Path $Here -Filter 'tally-key*.txt' -ErrorAction SilentlyContinue | Sort-Object LastWriteTime -Descending | Select-Object -First 1
  if (-not $f) { return $null }
  $k = (Get-Content -Path $f.FullName -Raw).Trim()
  if ($k -notmatch '^gbotally_[0-9a-f]{48}$') { return $null }
  return $k
}

function Get-ErrText($err) {
  $t = $err.Exception.Message
  try {
    if ($err.ErrorDetails -and $err.ErrorDetails.Message) {
      $o = $err.ErrorDetails.Message | ConvertFrom-Json
      if ($o.message) { $t = $o.message }
    }
  } catch {}
  return $t
}

function Invoke-Rpc([string]$fn, $body) {
  $json  = $body | ConvertTo-Json -Compress -Depth 5
  $bytes = [Text.Encoding]::UTF8.GetBytes($json)
  return Invoke-RestMethod -Method Post -Uri ($Api + $fn) -Headers @{ apikey = $Pub } `
    -ContentType 'application/json; charset=utf-8' -Body $bytes -TimeoutSec 60
}

function Send-Tally([string]$xml, [int]$timeoutMs) {
  $req = [Net.HttpWebRequest]::Create($Tally)
  $req.Method = 'POST'
  $req.Proxy = $null
  $req.ContentType = 'text/xml; charset=utf-8'
  $req.Timeout = $timeoutMs
  $req.ReadWriteTimeout = $timeoutMs
  $bytes = [Text.Encoding]::UTF8.GetBytes($xml)
  $req.ContentLength = $bytes.Length
  $s = $req.GetRequestStream(); $s.Write($bytes, 0, $bytes.Length); $s.Close()
  $resp = $req.GetResponse()
  $ms = New-Object IO.MemoryStream
  $rs = $resp.GetResponseStream(); $rs.CopyTo($ms); $rs.Close(); $resp.Close()
  $b = $ms.ToArray()
  if ($b.Length -ge 2 -and $b[0] -eq 0xFF -and $b[1] -eq 0xFE) { return [Text.Encoding]::Unicode.GetString($b, 2, $b.Length - 2) }
  return [Text.Encoding]::UTF8.GetString($b)
}

function Test-Tally {
  try { [void](Send-Tally '<ENVELOPE></ENVELOPE>' 5000); return $true } catch { return $false }
}

function Get-Tag([string]$text, [string]$tag) {
  $m = [regex]::Match($text, '<' + $tag + '>([^<]*)</' + $tag + '>')
  if ($m.Success) { return $m.Groups[1].Value.Trim() } else { return '' }
}

function Get-Company([string]$xml) {
  $m = [regex]::Match($xml, '<SVCURRENTCOMPANY>([^<]*)</SVCURRENTCOMPANY>')
  if ($m.Success) { return $m.Groups[1].Value } else { return '' }
}

# Best effort: ask Tally for the voucher number of the voucher it just made
function Get-VoucherNo([string]$masterId, [string]$companyXml) {
  if (-not ($masterId -match '^\d+$')) { return '' }
  $q = '<ENVELOPE><HEADER><VERSION>1</VERSION><TALLYREQUEST>Export</TALLYREQUEST><TYPE>Collection</TYPE><ID>GBOVchByMid</ID></HEADER>' +
       '<BODY><DESC><STATICVARIABLES><SVEXPORTFORMAT>$$SysName:XML</SVEXPORTFORMAT>'
  if ($companyXml) { $q += '<SVCURRENTCOMPANY>' + $companyXml + '</SVCURRENTCOMPANY>' }
  $q += '</STATICVARIABLES><TDL><TDLMESSAGE>' +
        '<COLLECTION NAME="GBOVchByMid" ISMODIFY="No"><TYPE>Voucher</TYPE><FETCH>VoucherNumber, MasterID</FETCH><FILTER>GBOMidFilter</FILTER></COLLECTION>' +
        '<SYSTEM TYPE="Formulae" NAME="GBOMidFilter">$MasterID = ' + $masterId + '</SYSTEM>' +
        '</TDLMESSAGE></TDL></DESC></BODY></ENVELOPE>'
  try {
    $r = Send-Tally $q 30000
    $n = Get-Tag $r 'VOUCHERNUMBER'
    if ($n) { return $n }
  } catch {}
  return ''
}

function Get-TallyError([string]$r) {
  $errs = [regex]::Matches($r, '<LINEERROR>([^<]*)</LINEERROR>') | ForEach-Object { $_.Groups[1].Value.Trim() } | Where-Object { $_ }
  if ($errs) { return (($errs | Select-Object -Unique) -join ' ') }
  $plain = ([regex]::Replace($r, '<[^>]+>', ' ') -replace '\s+', ' ').Trim()
  if ($plain.Length -gt 300) { $plain = $plain.Substring(0, 300) }
  if (-not $plain) { $plain = 'Tally gave no answer.' }
  return 'Tally did not make the invoice: ' + $plain
}

function Send-Order($job, [string]$key) {
  $id = [int64]$job.order_id
  $no = [string]$job.order_no
  try {
    $r = Send-Tally ([string]$job.xml) 120000
  } catch {
    Write-Log ($no + ': could not reach Tally (' + $_.Exception.Message + ')')
    try { [void](Invoke-Rpc 'tally_helper_done' @{ p_key = $key; p_order_id = $id; p_result = 'retry'; p_voucher = $null; p_error = 'Tally is not open on the office computer, or its Connectivity setting is off. It will go as soon as Tally is open.' }) } catch { Write-Log ($no + ': could not report back: ' + (Get-ErrText $_)) }
    return
  }
  $created = 0; [void][int]::TryParse((Get-Tag $r 'CREATED'), [ref]$created)
  $errors  = 0; [void][int]::TryParse((Get-Tag $r 'ERRORS'), [ref]$errors)
  if ($created -ge 1 -and $errors -eq 0) {
    $mid = Get-Tag $r 'LASTVCHID'
    $vno = Get-VoucherNo $mid (Get-Company ([string]$job.xml))
    if ($vno) { $label = $vno } elseif ($mid) { $label = 'Tally ID ' + $mid } else { $label = 'made' }
    Write-Log ($no + ': in Tally, voucher ' + $label)
    try { [void](Invoke-Rpc 'tally_helper_done' @{ p_key = $key; p_order_id = $id; p_result = 'ok'; p_voucher = $label; p_error = $null }) } catch { Write-Log ($no + ': made in Tally but could not report back: ' + (Get-ErrText $_)) }
  } else {
    $e = Get-TallyError $r
    Write-Log ($no + ': ' + $e)
    try { [void](Invoke-Rpc 'tally_helper_done' @{ p_key = $key; p_order_id = $id; p_result = 'error'; p_voucher = $null; p_error = $e }) } catch { Write-Log ($no + ': could not report back: ' + (Get-ErrText $_)) }
  }
}

Write-Log 'GBO Tally helper started.'
$lastState = ''
while ($true) {
  $state = ''
  try {
    $key = Get-Key
    if (-not $key) {
      $state = 'No tally-key.txt in ' + $Here + '. Make the key on the team page (Prices tab, Tally Prime) and save it in this folder.'
    } else {
      $up = Test-Tally
      $jobs = Invoke-Rpc 'tally_helper_next' @{ p_key = $key; p_tally_up = $up }
      if ($up) { $state = 'Connected. Tally is open.' } else { $state = 'Connected. Tally is not open, or its Connectivity setting is off.' }
      foreach ($job in @($jobs)) { if ($job -and $job.order_id) { Send-Order $job $key } }
    }
  } catch {
    $state = 'Problem: ' + (Get-ErrText $_)
  }
  if ($state -ne $lastState) { Write-Log $state; $lastState = $state }
  Start-Sleep -Seconds $Every
}
