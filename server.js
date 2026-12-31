// Zero-dependency static server: clean URLs, 301 redirects, 404 page, caching.
const http = require('http'), fs = require('fs'), path = require('path'), zlib = require('zlib');
const GZ = new Map();  // in-memory gzip cache
const ROOT = __dirname, PORT = process.env.PORT || 3000;
const MIME = {'.html':'text/html; charset=utf-8','.css':'text/css; charset=utf-8','.js':'application/javascript; charset=utf-8','.svg':'image/svg+xml','.webp':'image/webp','.png':'image/png','.jpg':'image/jpeg','.xml':'application/xml','.txt':'text/plain; charset=utf-8','.json':'application/json','.ico':'image/x-icon','.woff2':'font/woff2','.mp4':'video/mp4','.pdf':'application/pdf'};
// Meta pixel upgrade for pages built before it (visitor id, ViewContent, click event ids). Rebuilt pages already
// contain it, so these edits then find nothing to change. Safe to delete px-patch.json after the next full rebuild.
let PXP = []; try { PXP = JSON.parse(fs.readFileSync(path.join(__dirname, 'px-patch.json'), 'utf8')); } catch (e) {}
function patchHtml(buf) { if (!PXP.length) return buf; let s = buf.toString('utf8'), ch = false; for (const [a, b] of PXP) if (s.includes(a) && !s.includes(b)) { s = s.split(a).join(b); ch = true; } return ch ? Buffer.from(s, 'utf8') : buf; }
let REDIRECTS = {};  // old www.gujaratbio.com URLs -> new pages; filled from redirects.json at launch
try { REDIRECTS = JSON.parse(fs.readFileSync(path.join(__dirname, 'redirects.json'), 'utf8')); } catch (e) {}
function redirectFor(p) {
  if (REDIRECTS[p]) return REDIRECTS[p];
  const lang = p.match(/^\/(gu|hi)(\/.*)?$/);           // old Gujarati/Hindi copies
  if (lang && fs.existsSync(path.join(__dirname, p, 'index.html'))) return null;   // translated page exists
  if (lang && Object.keys(REDIRECTS).length) { const rest = lang[2] || '/'; const to = REDIRECTS[rest] || rest; const lt = '/' + lang[1] + (to === '/' ? '' : to); return (to.startsWith('/') && fs.existsSync(path.join(__dirname, lt, 'index.html'))) ? lt : to; }   // keep the visitor's language when that page is translated
  return null;
}
function send(res, code, file, extra, req) {
  if (path.extname(file) === '.mp4') {            // videos: stream with byte ranges (needed by iPhone/Safari)
    return fs.stat(file, (e, st) => {
      if (e) { res.writeHead(404); return res.end(); }
      const h = {'Content-Type': 'video/mp4', 'Accept-Ranges': 'bytes', 'Cache-Control': 'public, max-age=31536000, immutable'};
      const m = /bytes=(\d*)-(\d*)/.exec((req && req.headers.range) || '');
      if (m) {
        let start = m[1] ? parseInt(m[1], 10) : 0, end = m[2] ? parseInt(m[2], 10) : st.size - 1;
        if (!m[1] && m[2]) { start = st.size - parseInt(m[2], 10); end = st.size - 1; }
        if (start >= st.size || end >= st.size || start > end) { res.writeHead(416, {'Content-Range': 'bytes */' + st.size}); return res.end(); }
        res.writeHead(206, Object.assign(h, {'Content-Range': `bytes ${start}-${end}/${st.size}`, 'Content-Length': end - start + 1}));
        return fs.createReadStream(file, {start, end}).pipe(res);
      }
      res.writeHead(200, Object.assign(h, {'Content-Length': st.size}));
      fs.createReadStream(file).pipe(res);
    });
  }
  if (path.extname(file) === '.html') {   // HTML: serve the patched + gzipped page from memory while the file is unchanged (faster first byte)
    return fs.stat(file, (se, st) => {
      const c = !se && HTMLC.get(file);
      if (c && c.m === st.mtimeMs && c.s === st.size) return sendHtml(res, code, c, extra, req);
      readHtml(res, code, file, extra, req, st);
    });
  }
  readAny(res, code, file, extra, req);
}
const HTMLC = new Map();   // file -> {m: mtime, s: size, raw: patched buffer, gz: gzipped buffer}
function htmlHeaders(extra) {
  return Object.assign({'Content-Type': MIME['.html'], 'X-Content-Type-Options': 'nosniff', 'Vary': 'Accept-Encoding', 'Strict-Transport-Security': 'max-age=31536000', 'X-Frame-Options': 'SAMEORIGIN', 'Referrer-Policy': 'strict-origin-when-cross-origin', 'Permissions-Policy': 'camera=(), microphone=(), geolocation=()'}, extra || {}, {'Cache-Control': 'public, max-age=300'});
}
function sendHtml(res, code, c, extra, req) {
  const h = htmlHeaders(extra);
  if (req && /\bgzip\b/.test(req.headers['accept-encoding'] || '')) { h['Content-Encoding'] = 'gzip'; res.writeHead(code, h); return res.end(c.gz); }
  res.writeHead(code, h); res.end(c.raw);
}
function readHtml(res, code, file, extra, req, st) {
  fs.readFile(file, (e, buf) => {
    if (e) return readAny(res, code, file, extra, req);   // keeps the retry and 503 handling below
    const raw = patchHtml(buf), c = {m: st ? st.mtimeMs : 0, s: st ? st.size : -1, raw, gz: zlib.gzipSync(raw, {level: 9})};
    if (st) { HTMLC.set(file, c); if (HTMLC.size > 4000) HTMLC.clear(); }
    sendHtml(res, code, c, extra, req);
  });
}
function readAny(res, code, file, extra, req) {
  fs.readFile(file, (e, buf) => {
    if (e && !(req && req._retried)) { if (req) req._retried = true; return setTimeout(() => send(res, code, file, extra, req), 150); }  // one quick retry (files can be mid-deploy)
    if (e) { res.writeHead(503, {'Retry-After': '120', 'Cache-Control': 'no-store'}); return res.end('Temporarily unavailable'); }  // 503 = "try later" to Google, not a permanent error
    const ext = path.extname(file);
    if (ext === '.html') buf = patchHtml(buf);
    const h = Object.assign({'Content-Type': MIME[ext] || 'application/octet-stream', 'X-Content-Type-Options': 'nosniff', 'Vary': 'Accept-Encoding', 'Strict-Transport-Security': 'max-age=31536000', 'X-Frame-Options': 'SAMEORIGIN', 'Referrer-Policy': 'strict-origin-when-cross-origin', 'Permissions-Policy': 'camera=(), microphone=(), geolocation=()'}, extra || {});
    h['Cache-Control'] = ext === '.html' ? 'public, max-age=300' : (ext === '.css' || ext === '.js') ? 'public, max-age=31536000, immutable' : 'public, max-age=31536000, immutable';
    const textual = /^(\.html|\.css|\.js|\.svg|\.xml|\.txt|\.json)$/.test(ext);
    if (textual && req && /\bgzip\b/.test(req.headers['accept-encoding'] || '')) {
      let z = GZ.get(file);
      if (!z || z.len !== buf.length) { z = {len: buf.length, data: zlib.gzipSync(buf, {level: 9})}; GZ.set(file, z); }
      h['Content-Encoding'] = 'gzip'; res.writeHead(code, h); return res.end(z.data);
    }
    res.writeHead(code, h); res.end(buf);
  });
}
let HOST = {};  // live build only: {"canonical": "...", "redirect_hosts": [...]}
try { HOST = JSON.parse(fs.readFileSync(path.join(__dirname, 'host.json'), 'utf8')); } catch (e) {}
// ---- Meta Conversions API forwarder (server-side Contact only; Lead is already sent server-side by the CRM, deduplicated with the browser pixel by event_id) ----
// Needs env META_CAPI_TOKEN (Events Manager > pixel > Settings > Conversions API > Generate access token). Without it the route just returns 204.
// Optional: META_PIXEL_ID, META_API_VERSION, META_TEST_EVENT_CODE (shows events under Events Manager > Test events).
const https = require('https'), crypto = require('crypto');
const CAPI_PIXEL = process.env.META_PIXEL_ID || '262993145477487', CAPI_VER = process.env.META_API_VERSION || 'v21.0';
const sha = v => crypto.createHash('sha256').update(String(v).trim().toLowerCase()).digest('hex');
const HITS = new Map();   // ip -> [count, windowStart]
function capiHandle(req, res) {
  const done = c => { res.writeHead(c, {'Cache-Control': 'no-store'}); res.end(); };
  const ip = String(req.headers['x-forwarded-for'] || req.socket.remoteAddress || '').split(',')[0].trim();
  const now = Date.now(), h = HITS.get(ip) || [0, now];
  if (now - h[1] > 60000) { h[0] = 0; h[1] = now; } h[0]++; HITS.set(ip, h);
  if (HITS.size > 5000) HITS.clear();
  if (h[0] > 90) return done(429);
  let body = '', big = false;
  req.on('data', c => { body += c; if (body.length > 4096) { big = true; req.destroy(); } });
  req.on('end', () => {
    if (big) return;
    done(204);                                    // always answer fast; the forward below is fire-and-forget
    const token = process.env.META_CAPI_TOKEN; if (!token) return;
    let d; try { d = JSON.parse(body); } catch (e) { return; }
    const ua = String(req.headers['user-agent'] || '');
    if (!d || !/^(Contact|PageView|ViewContent)$/.test(d.event_name || '') || !/^[\w.\-]{6,80}$/.test(d.event_id || '') || /bot|crawl|spider|headless|lighthouse/i.test(ua)) return;
    const ud = {client_ip_address: ip, client_user_agent: ua, country: [sha('in')]};
    if (/^fb\.\d\.\d+\.[\w.\-]+$/.test(d.fbp || '')) ud.fbp = d.fbp;
    if (/^fb\.\d\.\d+\.[\w.\-]+$/.test(d.fbc || '')) ud.fbc = d.fbc;
    if (/^[\w.\-]{4,80}$/.test(d.vid || '')) ud.external_id = [sha(d.vid)];
    let ph = String(d.phone || '').replace(/\D/g, ''); if (ph.length === 10) ph = '91' + ph;
    if (ph.length >= 11 && ph.length <= 15) ud.ph = [sha(ph)];
    const payload = {data: [{event_name: d.event_name, event_time: Math.floor(now / 1000), event_id: d.event_id, action_source: 'website',
      event_source_url: 'https://' + ((req.headers.host || 'www.gujaratbio.com').split(':')[0]) + String(d.path || '/').replace(/[^\w\-\/.%]/g, '').slice(0, 200), user_data: ud}]};
    if (d.event_name === 'Contact' && /^(whatsapp|phone|email)$/.test(d.channel || '')) payload.data[0].custom_data = {contact_channel: d.channel};
    if (d.event_name === 'ViewContent' && /^[a-z0-9-]{1,80}$/.test(d.cid || '')) payload.data[0].custom_data = {content_type: 'product', content_ids: [d.cid], content_category: d.cc === 'crop' ? 'crop' : 'product', content_name: String(d.cn || '').replace(/[^\w .,&()\-]/g, '').slice(0, 100)};
    if (process.env.META_TEST_EVENT_CODE) payload.test_event_code = process.env.META_TEST_EVENT_CODE;
    const out = JSON.stringify(payload);
    const r = https.request({hostname: 'graph.facebook.com', path: `/${CAPI_VER}/${CAPI_PIXEL}/events?access_token=${encodeURIComponent(token)}`, method: 'POST', headers: {'Content-Type': 'application/json', 'Content-Length': Buffer.byteLength(out)}, timeout: 8000}, resp => {
      let t = ''; resp.on('data', c => t += c); resp.on('end', () => { if (resp.statusCode !== 200) console.log('capi error', resp.statusCode, t.slice(0, 300)); else if (process.env.META_TEST_EVENT_CODE) console.log('capi ok', d.event_name, t.slice(0, 200)); });
    });
    r.on('error', e => console.log('capi error', e.message)); r.on('timeout', () => r.destroy()); r.end(out);
  });
}
http.createServer((req, res) => {
  const host = (req.headers.host || '').toLowerCase().split(':')[0];
  // gujaratbio.com (no www) -> https://www.gujaratbio.com, same path. Only the exact bare host; never cached, so the CDN cannot serve it to www.
  // aminoacidfertilizers.com (old amino acid microsite): every URL goes to the matching b2b page, one 301 hop.
  if (host === 'aminoacidfertilizers.com' || host === 'www.aminoacidfertilizers.com') { res.writeHead(301, {Location: 'https://b2b.gujaratbio.com/amino-acid-protein-hydrolysate-manufacturer-india', 'Cache-Control': 'no-store', 'Vary': 'Host'}); return res.end(); }
  if (host === 'gujaratbio.com' || host === 'en.gujaratbio.com') { res.writeHead(301, {Location: 'https://www.gujaratbio.com' + req.url, 'Cache-Control': 'no-store', 'Vary': 'Host'}); return res.end(); }
  if (HOST.canonical && (HOST.redirect_hosts || []).includes(host)) { res.writeHead(301, {Location: 'https://' + HOST.canonical + req.url}); return res.end(); }
  if (req.url.split('?')[0].startsWith('/api/')) res.setHeader('X-Robots-Tag', 'noindex');
  if (req.method === 'POST' && req.url.split('?')[0] === '/api/meta-event') return capiHandle(req, res);
  let p; try { p = decodeURIComponent(new URL(req.url, 'http://x').pathname); } catch (e) { res.writeHead(400); return res.end('Bad request'); }
  if (p.length > 1 && p.endsWith('/')) { const q = req.url.indexOf('?'); res.writeHead(301, {Location: encodeURI(p.slice(0, -1)) + (q > -1 ? req.url.slice(q) : '')}); return res.end(); }  // one URL per page
  if (p === '/gu/product') { res.writeHead(301, {Location: '/gu/products'}); return res.end(); }
  if (p === '/hi/product') { res.writeHead(301, {Location: '/hi/products'}); return res.end(); }
  const to = redirectFor(p); if (to && to !== p) { const q = req.url.indexOf('?'); res.writeHead(301, {Location: to + (q > -1 && !to.includes('?') ? req.url.slice(q) : '')}); return res.end(); }
  const full = path.normalize(path.join(ROOT, p));
  if (!full.startsWith(ROOT) || /(^|\/)\.|server\.js$|package\.json$|\.py$|\.md$|\.gs$|^\/(redirects|host|redirects-at-launch|content_articles|px-patch)\.json$|\.csv$/.test(p)) return send(res, 404, path.join(ROOT, '404.html'), null, req);
  fs.stat(full, (e, st) => {
    if (!e && st.isFile()) return send(res, 200, full, null, req);
    const idx = path.join(full, 'index.html');
    fs.stat(idx, (e2, st2) => (!e2 && st2.isFile()) ? send(res, 200, idx, null, req) : send(res, 404, path.join(ROOT, '404.html'), null, req));
  });
}).listen(PORT, () => console.log('Listening on ' + PORT));
