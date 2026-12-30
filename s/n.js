// ตัวนับคนเข้าเว็บแบบยอดรวมรายวัน ไม่เก็บชื่อ IP คุกกี้ หรือรหัสเครื่อง  เจ้าของเปิด ?me=1 ครั้งเดียวเพื่อไม่นับตัวเอง
(() => {
  const L = { get(k) { try { return localStorage.getItem(k) } catch { return null } }, set(k, v) { try { localStorage.setItem(k, v) } catch {} } };
  const q = new URLSearchParams(location.search);
  if (q.get('me') === '1') L.set('lg-me', '1');
  if (q.get('me') === '0') { try { localStorage.removeItem('lg-me') } catch {} }
  const test = window.__N;
  if (!test && (L.get('lg-me') || navigator.webdriver || location.hostname !== 'longeolife.github.io')) return;
  const day = new Date(Date.now() + 7 * 36e5).toISOString().slice(0, 10).replace(/-/g, '');
  const ua = navigator.userAgent, ref = document.referrer, own = ref.startsWith(location.origin);
  const from = () => {
    const f = (q.get('f') || q.get('utm_source') || '').toLowerCase(), h = ref && !own ? new URL(ref).hostname : '';
    const m = [['ig', /instagram|^ig$/], ['fb', /facebook|^fb|messenger|FBAN|FBAV/i], ['tt', /tiktok|^tt$|musical_ly|bytedance/i], ['yt', /youtube|^yt$|youtu\.be/], ['google', /google\./], ['line', /line\.me|^line$| Line\//]];
    for (const s of [f, h, ua]) for (const [k, r] of m) if (s && r.test(s)) return k;
    return q.has('fbclid') ? 'fb' : h ? 'other' : 'direct';
  };
  const page = (location.pathname.replace(/index\.html$/, '').replace(/^\/|\/$/g, '').replace(/\//g, '-') || 'home').slice(0, 30);
  const sent = new Set();
  const hit = (...ids) => {
    const root = 'projects/longeo-7dc10/databases/(default)/documents/stat/';
    const w = ids.map(i => `${day}_${i}`.toLowerCase().replace(/[^a-z0-9_-]/g, '')).filter(i => !sent.has(i) && sent.add(i));
    if (!w.length) return;
    if (test) return test(w);
    for (const i of w) fetch('https://firestore.googleapis.com/v1/projects/longeo-7dc10/databases/(default)/documents:commit?key=AIzaSyDDnNY0Pr-2A1gR5uV5v-UYC4Yah5NDCs4', { method: 'POST', keepalive: true, body: JSON.stringify({ writes: [{ transform: { document: root + i, fieldTransforms: [{ fieldPath: 'n', increment: { integerValue: '1' } }] } }] }) }).catch(() => {});
  };
  let src = 'direct';
  try { src = sessionStorage.getItem('lg-src') || ''; } catch {}
  const start = !src;
  if (start) { src = from(); try { sessionStorage.setItem('lg-src', src) } catch {} }
  const go = () => {
    hit('page_' + page);
    if (start) hit('visit_' + src, `land_${src}-${page}`.slice(0, 40));
    if (L.get('lg-day') !== day) { L.set('lg-day', day); hit('people_all'); }
  };
  document.visibilityState === 'visible' ? go() : document.addEventListener('visibilitychange', go, { once: true });
  addEventListener('click', e => {
    const a = e.target.closest?.('a,button,[data-t]'); if (!a) return;
    const u = a.href || '';
    if (/ashare\.me/.test(u)) hit('go_signup', 'signup_' + src);
    else if (/shopee/.test(u)) hit('go_shopee');
    else if (/m\.me|ig\.me|line\.me/.test(u)) hit('go_chat', 'chat_' + src);
    if (a.closest('ul.food')) hit('food_done');
    if (a.dataset.t) hit('click_' + a.dataset.t);
  }, true);
  window.lgHit = hit;
})();
