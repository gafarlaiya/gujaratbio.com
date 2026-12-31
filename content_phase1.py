# Phase 1 website upgrade (owner's list, 31 Dec 2026): trust bar, home hero CTAs, quick 3-field enquiry form,
# district delivery check and shipping strip. Executed from build.py; uses its helpers (esc, wa, WA_SVG, TEL, PHONE).
# Every visible line here has a Gujarati and Hindi entry (i18n/srcp20261231.json + i18n/tr/??p20261231_01.tsv).

P1_VALUE = "Manufacturer since 2006 &middot; Own factory in Shihor, Bhavnagar &middot; 36 FCO Schedule VI biostimulant grades &amp; 11 biofertilizer types"
P1_TRUST = ["Since 2006", "Shihor own factory", "36 FCO Schedule VI grades", "11 biofertilizer types", "4.9/5 Google reviews", "IFOAM member"]

# Shipping and order facts: only what the site already states (/shipping-and-returns). Payment line waits for the owner.
P1_SHIP = [("Dispatch", "1 to 7 working days after order confirmation"),
           ("Delivery", "Courier or transport, across India from Bhavnagar"),
           ("Tracking", "Details shared on WhatsApp")]
P1_PAY = ("Payment", "Advance by UPI or QR before dispatch")   # owner, 31 Dec 2026: no COD; COD is not mentioned on the strip

# Gujarat districts (34, incl. Vav-Tharad, 2025). Surat and Navsari: local dealer / mandali contact; all others: direct dispatch.
P1_LOCAL = ("Surat", "Navsari")
P1_DISTRICTS = ["Ahmedabad", "Amreli", "Anand", "Aravalli", "Banaskantha", "Bharuch", "Bhavnagar", "Botad", "Chhota Udaipur", "Dahod", "Dang",
                "Devbhumi Dwarka", "Gandhinagar", "Gir Somnath", "Jamnagar", "Junagadh", "Kheda", "Kutch", "Mahisagar", "Mehsana", "Morbi",
                "Narmada", "Navsari", "Panchmahal", "Patan", "Porbandar", "Rajkot", "Sabarkantha", "Surat", "Surendranagar", "Tapi",
                "Vadodara", "Valsad", "Vav-Tharad"]

def p1_trust_bar(cls=""):
    return f'<ul class="tbar{(" " + cls) if cls else ""}" aria-label="Why farmers trust us">' + "".join(f"<li>{esc(t)}</li>" for t in P1_TRUST) + "</ul>"

def p1_ship_strip():
    rows = P1_SHIP + ([P1_PAY] if P1_PAY else [])
    return '<ul class="ship">' + "".join(f"<li><b>{esc(k)}:</b> {esc(v)}</li>" for k, v in rows) + "</ul>"

_QF_N = [0]
def p1_quick_form(where, title="Get a call back", sub="Leave 3 details. Our team calls or WhatsApps you with the right product and dose."):
    """Compact 3-field enquiry form (saved to the same lead table as the other site forms), with WhatsApp and Call next to it."""
    _QF_N[0] += 1; k = f"qf{_QF_N[0]}"
    return (f'<div class="qf" id="{k}"><form class="qform" data-qf="{esc(where)}" novalidate>'
            f'<p class="qf-h">{esc(title)}</p><p class="qf-s">{esc(sub)}</p>'
            f'<div><label for="{k}n">Your name</label><input id="{k}n" name="name" required autocomplete="name" maxlength="80"></div>'
            f'<div><label for="{k}p">Mobile / WhatsApp number</label><input id="{k}p" name="phone" required inputmode="tel" autocomplete="tel" maxlength="16" data-ph="phone"></div>'
            f'<div><label for="{k}c">Crop &amp; district</label><input id="{k}c" name="crop_district" required maxlength="80" data-ph="crop"></div>'
            f'<p class="qf-err" role="alert"></p><button class="btn btn-leaf" type="submit">Send enquiry</button></form>'
            f'<div class="qf-done" role="status" hidden></div>'
            f'<div class="qf-or"><p>Or talk to us now</p><div class="btns">{btn_wa("Hello Gujarat Bio Organics, I need help with my crop. Crop: / District:", "WhatsApp")}{btn_call("Call")}</div></div></div>')

def p1_home_ctas():
    return ('<div class="btns hcta">'
            f'<a class="btn btn-wa" href="{wa("Hello Gujarat Bio Organics, please send the dose for my crop. Crop: / Stage: / Acres: / Village and district:")}" data-ev="click_whatsapp">{WA_SVG}Get dose on WhatsApp</a>'
            '<a class="btn btn-sun" href="/where-to-buy#check" data-ev="order_direct_click">Order direct</a>'
            '<a class="btn btn-line" href="/dealers" data-ev="dealer_enquiry_click">Dealer enquiry</a></div>')

def p1_district_check():
    opts = "".join(f'<option value="{esc(d)}">{esc(d)}</option>' for d in P1_DISTRICTS) + '<option value="other">Outside Gujarat (any state)</option>'
    return (f'<div class="dcheck" id="check"><p class="dc-h">Check delivery for your district</p>'
            f'<label for="dcsel">Your district</label><select id="dcsel"><option value="">Choose your district</option>{opts}</select>'
            '<div class="dc-res" data-r="local" hidden><p><b>Surat and Navsari:</b> we share the contact of your nearest Immunity dealer or co-operative society (mandali). Send us your village on WhatsApp.</p>'
            f'<div class="btns"><a class="btn btn-wa" href="{wa("Hello Gujarat Bio Organics, please share the nearest Immunity dealer or mandali. District: / Village: / Crop:")}" data-ev="click_whatsapp" data-dc="local">{WA_SVG}Get nearest dealer on WhatsApp</a></div></div>'
            '<div class="dc-res" data-r="direct" hidden><p><b>Direct from Bhavnagar:</b> we dispatch your order direct from our factory by courier or transport.</p>'
            f'<div class="ordrow"><a class="btn btn-wa" href="{wa("Hello Gujarat Bio Organics, I want to order Immunity. District: / Village: / Crop: / Product and pack:")}" data-ev="click_whatsapp" data-dc="direct">{WA_SVG}Order on WhatsApp</a>{p1_ship_strip()}</div></div></div>')

P1_JS = ("(function(){var lg=document.documentElement.lang;lg=(lg==='gu'||lg==='hi')?lg:'en';"
 "var T={en:{phone:'10 digit mobile number',crop:'e.g. Sugarcane, Navsari',en:'Please write your name.',ep:'Please write a 10 digit mobile number.',ec:'Please write your crop and district.',snd:'Sending...',"
 "ok:'Thank you',got:'We have your enquiry.',nx:'Our team will call or WhatsApp you on ',nd:'. You do not need to do anything else.',fw:'Want a faster reply? Chat on WhatsApp',fail:'We could not send this just now. Please send it on WhatsApp or call us.'},"
 "gu:{phone:'10 આંકડાનો મોબાઈલ નંબર',crop:'જેમ કે શેરડી, નવસારી',en:'કૃપા કરીને તમારું નામ લખો.',ep:'કૃપા કરીને 10 આંકડાનો મોબાઈલ નંબર લખો.',ec:'કૃપા કરીને પાક અને જિલ્લો લખો.',snd:'મોકલી રહ્યા છીએ...',"
 "ok:'આભાર',got:'અમને તમારી પૂછપરછ મળી ગઈ છે.',nx:'અમારી ટીમ તમને આ નંબર પર ફોન કે WhatsApp કરશે: ',nd:'. તમારે બીજું કંઈ કરવાનું નથી.',fw:'જલ્દી જવાબ જોઈએ? WhatsApp પર વાત કરો',fail:'હમણાં મોકલી શકાયું નહીં. કૃપા કરીને WhatsApp પર મોકલો અથવા ફોન કરો.'},"
 "hi:{phone:'10 अंकों का मोबाइल नंबर',crop:'जैसे गन्ना, नवसारी',en:'कृपया अपना नाम लिखें।',ep:'कृपया 10 अंकों का मोबाइल नंबर लिखें।',ec:'कृपया फसल और जिला लिखें।',snd:'भेज रहे हैं...',"
 "ok:'धन्यवाद',got:'हमें आपकी पूछताछ मिल गई है।',nx:'हमारी टीम आपको इस नंबर पर कॉल या WhatsApp करेगी: ',nd:'। आपको और कुछ करने की ज़रूरत नहीं है।',fw:'जल्दी जवाब चाहिए? WhatsApp पर बात करें',fail:'अभी भेजा नहीं जा सका। कृपया WhatsApp पर भेजें या कॉल करें।'}}[lg];"
 "function e(v){return String(v==null?'':v).replace(/[&<>\"']/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','\"':'&quot;',\"'\":'&#39;'}[c]})}"
 "function L(k){try{return localStorage.getItem(k)||''}catch(x){return ''}}"
 "document.querySelectorAll('form[data-qf]').forEach(function(F){var B=F.querySelector('button[type=submit]'),E=F.querySelector('.qf-err'),box=F.parentNode,D=box.querySelector('.qf-done'),lab=B.textContent,go=false;"
 "F.querySelectorAll('[data-ph]').forEach(function(i){i.placeholder=T[i.dataset.ph]});"
 "F.addEventListener('focusin',function(){if(!go){go=true;(window.dataLayer=window.dataLayer||[]).push({event:'form_start',form_name:'farmer_site_quick_'+F.dataset.qf})}});"
 "F.addEventListener('submit',function(ev){ev.preventDefault();var n=F.name.value.trim(),p=F.phone.value.replace(/\\D/g,''),c=F.crop_district.value.trim();"
 "if(p.length===12&&p.indexOf('91')===0)p=p.slice(2);if(p.length===11&&p[0]==='0')p=p.slice(1);"
 "if(!n){E.textContent=T.en;F.name.focus();return}if(!/^[6-9]\\d{9}$/.test(p)){E.textContent=T.ep;F.phone.focus();return}if(!c){E.textContent=T.ec;F.crop_district.focus();return}E.textContent='';"
 "B.disabled=true;B.textContent=T.snd;var eid='gbo-'+Date.now()+'-'+Math.random().toString(36).slice(2,8);"
 "var m='Hello Gujarat Bio Organics, I sent an enquiry on your website.\\nName: '+n+'\\nMobile: '+p+'\\nCrop and district: '+c+'\\nPage: '+location.pathname;"
 "var waU='https://wa.me/919978791167?text='+encodeURIComponent(m);"
 "function ck(k){var x=document.cookie.match('(?:^|; )'+k+'=([^;]*)');return x?decodeURIComponent(x[1]):''}var ga=ck('_ga').split('.');"
 "var r={name:n,phone:p,country:'India',interest:c,grades:c,form:'Farmer site: Quick enquiry ('+F.dataset.qf+')',channel:'website',message:'Crop and district: '+c,raw:{name:n,phone:p,crop_district:c,lang:lg,vid:L('gbo_vid')},event_id:eid,"
 "page:location.href,site:location.host,utm_source:L('gbo_utm_source'),utm_medium:L('gbo_utm_medium'),utm_campaign:L('gbo_utm_campaign'),utm_content:L('gbo_utm_content'),utm_term:L('gbo_utm_term'),"
 "gclid:L('gbo_gclid'),fbclid:L('gbo_fbclid'),referrer:L('gbo_ref'),landing:L('gbo_landing'),fbp:ck('_fbp'),fbc:ck('_fbc')||L('gbo_fbc'),ga_client_id:ga.length>=4?ga[2]+'.'+ga[3]:''};"
 "try{r.timezone=Intl.DateTimeFormat().resolvedOptions().timeZone}catch(x){}"
 "function post(x){return fetch(SB+'/rest/v1/leads',{method:'POST',keepalive:true,headers:{apikey:SK,'Content-Type':'application/json',Prefer:'return=minimal'},body:JSON.stringify(x)}).catch(function(){return null})}"
 "post(r).then(function(x){if(x&&x.ok)return true;if(x&&x.status<500)return post({name:r.name,phone:r.phone,country:r.country,interest:r.interest,form:r.form,channel:r.channel,message:r.message,page:r.page,site:r.site}).then(function(y){return !!(y&&y.ok)});return false}).then(function(ok){"
 "if(ok){(window.dataLayer=window.dataLayer||[]).push({event:'generate_lead',form_name:'farmer_site_quick_'+F.dataset.qf,lead_channel:'website_form',event_id:eid});"
 "try{if(window.crypto&&crypto.subtle)crypto.subtle.digest('SHA-256',new TextEncoder().encode('91'+p)).then(function(b){try{localStorage.setItem('gbo_ph',Array.from(new Uint8Array(b)).map(function(z){return z.toString(16).padStart(2,'0')}).join(''))}catch(z){}})}catch(z){}"
 "F.hidden=true;D.hidden=false;D.innerHTML='<p class=\"qf-ok\">&#10004; '+T.ok+', '+e(n.split(' ')[0])+'. '+T.got+'</p><p>'+T.nx+'<b>+91 '+e(p.slice(0,5))+' '+e(p.slice(5))+'</b>'+T.nd+'</p><div class=\"btns\"><a class=\"btn btn-wa\" data-ev=\"click_whatsapp\" href=\"'+waU+'\">'+T.fw+'</a></div>';"
 "box.scrollIntoView({behavior:'smooth',block:'center'})}else{B.disabled=false;B.textContent=lab;E.innerHTML=e(T.fail)+' <a href=\"'+waU+'\">WhatsApp</a> &middot; <a href=\"tel:+919978791167\">+91 99787 91167</a>'}})})});"
 "var S=document.getElementById('dcsel');if(S){var loc=" + json.dumps(list(P1_LOCAL)) + ";"
 "function sh(){var v=S.value,k=!v?'':(loc.indexOf(v)>-1?'local':'direct');document.querySelectorAll('.dc-res').forEach(function(x){x.hidden=x.dataset.r!==k});"
 "document.querySelectorAll('a[data-dc]').forEach(function(a){var d=v==='other'?'Outside Gujarat':v;a.href=a.href.replace(/District%3A[^/]*\\//,'District%3A%20'+encodeURIComponent(d)+'%20/')});"
 "if(v)(window.dataLayer=window.dataLayer||[]).push({event:'district_check',district:v,fulfilment:k})}"
 "S.addEventListener('change',sh);if(location.hash==='#check'){try{S.focus({preventScroll:true})}catch(x){}}}})();")

P1_CSS = (".tbar{list-style:none;margin:0 0 12px;padding:0;display:flex;flex-wrap:wrap;gap:6px}"
          ".tbar li{background:rgba(255,255,255,.14);color:#fff;border:1px solid rgba(255,255,255,.28);border-radius:999px;padding:3px 11px;font-size:.84rem;font-weight:700;line-height:1.35;white-space:nowrap}"
          ".hero.light .tbar li,.tbar.onlight li{background:#fff;color:var(--leafd);border-color:var(--line)}"
          ".hvalue{margin:0 0 6px;color:#f6dfa4;font-weight:700;font-size:.98rem}"
          ".hcta{margin:14px 0 6px}.hcta .btn{min-width:200px}"
          ".ship{list-style:none;margin:0;padding:10px 14px;background:var(--turl);border:1px solid #efd9a0;border-radius:10px;display:grid;gap:4px;font-size:.93rem;color:var(--ink)}"
          ".ordrow{display:grid;grid-template-columns:auto 1fr;gap:12px;align-items:center;margin:12px 0}"
          ".qf{background:#fff;color:var(--ink);border:2px solid var(--leaf);border-radius:var(--r);padding:16px 18px;max-width:460px}"
          ".qf .qf-h{font:800 1.3rem 'Baloo 2',sans-serif;color:var(--leafd);margin:0}.qf .qf-s{margin:2px 0 10px;color:var(--ink2);font-size:.93rem}"
          ".qform{display:grid;gap:9px}.qform[hidden]{display:none}.qform label{font-weight:700;display:block;margin-bottom:3px;font-size:.95rem}"
          ".qform input{width:100%;font:inherit;padding:10px 12px;border:1px solid #c9d3bf;border-radius:10px;background:#fff}"
          ".qform .btn{width:100%}.qf-err{color:#b3261e;font-weight:700;margin:0;min-height:0}.qf-err:empty{display:none}"
          ".qf-or{border-top:1px solid var(--line);margin-top:12px;padding-top:8px}.qf-or p{margin:0;font-weight:700;font-size:.92rem;color:var(--ink2)}.qf-or .btns{margin:6px 0 0}.qf-or .btn{flex:1}"
          ".qf-done .qf-ok{font:800 1.2rem 'Baloo 2',sans-serif;color:var(--leafd);margin:0 0 6px}.qf-done p{margin:0 0 6px}"
          ".dcheck{background:#fff;border:1px solid var(--line);border-radius:var(--r);padding:16px 18px;margin-top:16px;max-width:620px}"
          ".dcheck .dc-h{font:800 1.25rem 'Baloo 2',sans-serif;color:var(--leafd);margin:0 0 8px}.dcheck label{font-weight:700;display:block;margin-bottom:4px}"
          ".dcheck select{width:100%;font:inherit;padding:11px 12px;border:1px solid #c9d3bf;border-radius:10px;background:#fff}.dc-res{margin-top:12px}.dc-res p{margin:0 0 6px}"
          ".wtb-grid{display:grid;grid-template-columns:minmax(0,1.25fr) minmax(0,1fr);gap:28px;align-items:start}"
          ".p1buy{display:grid;grid-template-columns:minmax(0,1.2fr) minmax(0,1fr);gap:24px;align-items:start;margin-top:14px}"
          "@media(max-width:820px){.wtb-grid,.p1buy{grid-template-columns:1fr}.ordrow{grid-template-columns:1fr}.qf{max-width:none}}"
          "@media(max-width:720px){.mhero .hero-grid>div{width:100%;max-width:100%}.tbar{max-width:100%;flex-wrap:nowrap;overflow-x:auto;scrollbar-width:none;margin-bottom:8px}.tbar::-webkit-scrollbar{display:none}.tbar li{font-size:.76rem;padding:2px 9px}"
          ".hvalue{font-size:.86rem}.hcta{flex-direction:column;gap:8px;margin:10px 0 4px}.hcta .btn{width:100%;min-height:46px}}")
