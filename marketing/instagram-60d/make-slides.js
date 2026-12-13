// Renders the Instagram image and carousel posts (1080x1350) from SPEC below.
// Usage: ASSETS=<folder holding marketing/neo-reel, neo-bat-yam-reel, brand> node make-slides.js [postId]
// Every fact comes from docs/wiki/neo-beit-shemesh.md or docs/wiki/neo-bat-yam.md. No prices.
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');

const A = path.resolve(process.env.ASSETS || '.');
const OUT = path.join(__dirname, 'posts');
const f = (p) => 'file://' + path.join(A, p);

const THEME = {
  bs: { navy: '#0a1836', accent: '#E8622C', ink: '#fbf8f1', mist: '#ddd6c6', slate: '#9fb2db',
        logo: f('brand/neo-beit-shemesh/neo-beit-shemesh-white.png') },
  by: { navy: '#061a29', accent: '#cdb07a', ink: '#f6f1e7', mist: 'rgba(246,241,231,.78)', slate: '#9fb7c9',
        logo: f('brand/neo-bat-yam/neo-sea-bat-yam-white.png') },
};
const PHONE = '054-522-0030';
const IMG = {
  bsAerial: f('neo-reel/img/aerial.jpg'), bsLiving: f('neo-reel/img/living.jpg'),
  bsLobby: f('neo-reel/img/lobby.jpg'), bsCountry: f('neo-reel/img/country.jpg'),
  bsPlan: f('neo-reel/img/plan.png'),
  byAerialSea: f('neo-bat-yam-reel/img/aerial-sea.jpg'), byAerialTA: f('neo-bat-yam-reel/img/aerial-telaviv.jpg'),
  byLivingSea: f('neo-bat-yam-reel/img/living-sea.jpg'), byLivingCity: f('neo-bat-yam-reel/img/living-city.jpg'),
  byPenthouse: f('neo-bat-yam-reel/img/penthouse-living.jpg'),
};
const LOGO = {
  dev: f('brand/at-urban-renewal/at-urban-renewal-white.png'),
  electra: f('brand/electra-construction/electra-construction-white.png'),
  mizrahi: f('brand/mizrahi-tefahot/mizrahi-tefahot-white.png'),
  shikun: f('brand/shikun-binui-solel-boneh/shikun-binui-solel-boneh-white.png'),
  ms: f('brand/ms-group/ms-group-white.png'),
};

// Slide kinds: photo, type (apartment card), plan, logos, list, compare, summary, end.
const end = { kind: 'end' };
const SPEC = {
  '02-bs-apartment-types': { t: 'bs', slides: [
    { kind: 'photo', img: IMG.bsAerial, fy: 45, title: 'איזו דירה מתאימה לכם?', sub: 'חמישה סוגי דירות ב-NEO בית שמש', swipe: true },
    { kind: 'type', n: '01 / 05', title: '3 חדרים', big: '75', unit: 'מ״ר', rows: [['מרפסת', '10–15 מ״ר']] },
    { kind: 'type', n: '02 / 05', title: '4 חדרים', big: '85–91', unit: 'מ״ר', rows: [['מרפסת', '10–17 מ״ר']] },
    { kind: 'type', n: '03 / 05', title: '4.5 חדרים', big: '101–105', unit: 'מ״ר', rows: [['מרפסת', '10–15.5 מ״ר']] },
    { kind: 'type', n: '04 / 05', title: '5 חדרים', big: '108–121', unit: 'מ״ר', rows: [['מרפסת', '12–18 מ״ר']] },
    { kind: 'type', n: '05 / 05', title: 'דירות גן', pre: 'עד', big: '148', unit: 'מ״ר גינה פרטית', rows: [['חדרים', '4–5'], ['קומה', 'קרקע']] },
    end ] },
  '05-bs-living-room': { t: 'bs', slides: [
    { kind: 'photo', img: IMG.bsLiving, fx: 60, title: 'ההרים בתוך הסלון', sub: 'נוף פתוח ומרפסת לארוחות שקיעה' } ] },
  '06-bs-who-builds': { t: 'bs', slides: [
    { kind: 'photo', img: IMG.bsAerial, fy: 40, title: 'מי בונה את NEO בית שמש?', sub: 'חשוב לדעת מי עומד מאחורי הבית שלכם', swipe: true },
    { kind: 'logos', kicker: 'מהחברות המובילות בישראל בהתחדשות עירונית', head: 'עשרות אלפי', headSub: 'יחידות דיור',
      logos: [['יזם', LOGO.dev], ['קבלן מבצע', LOGO.electra]],
      note: 'הקבלן המבצע: אלקטרה בנייה, מקבוצת אלקטרה' },
    end ] },
  '09-bs-plan-d': { t: 'bs', slides: [
    { kind: 'plan', img: IMG.bsPlan, title: 'דירה D · 4.5 חדרים',
      rows: [['שטח הדירה', '105 מ״ר'], ['מרפסת', '10 מ״ר'], ['כיווני אוויר', 'צפון, מזרח']] } ] },
  '11-by-sea-view': { t: 'by', slides: [
    { kind: 'photo', img: IMG.byLivingSea, fx: 55, title: 'אור, ים ומרחב', sub: 'סלון פתוח אל המרפסת' } ] },
  '12-bs-3-or-4-rooms': { t: 'bs', slides: [
    { kind: 'compare', title: '3 חדרים או 4?', cols: [['3 חדרים', '75', 'מרפסת 10–15 מ״ר'], ['4 חדרים', '85–91', 'מרפסת 10–17 מ״ר']],
      q: 'מה חשוב לכם יותר: עוד חדר או מרפסת גדולה?', swipe: true },
    end ] },
  '14-by-apartment-types': { t: 'by', slides: [
    { kind: 'photo', img: IMG.byAerialTA, fy: 50, title: 'סוגי הדירות', sub: 'NEO SEA בת ים · שני מגדלים, 25 קומות', swipe: true },
    { kind: 'type', n: '01 / 04', title: '3 חדרים', big: '81–83', unit: 'מ״ר', rows: [['מרפסת', '12 מ״ר']] },
    { kind: 'type', n: '02 / 04', title: '4 חדרים', big: '113', unit: 'מ״ר', rows: [['מרפסת', '12 מ״ר']] },
    { kind: 'type', n: '03 / 04', title: '5 חדרים', big: '130–137', unit: 'מ״ר', rows: [['מרפסת', '12 מ״ר']] },
    { kind: 'type', n: '04 / 04', title: 'פנטהאוזים', big: '186', unit: 'מ״ר', rows: [['מרפסת', '50 מ״ר']] },
    end ] },
  '15-bs-5-rooms': { t: 'bs', slides: [
    { kind: 'photo', img: IMG.bsLiving, fx: 45, title: '5 חדרים למשפחה שגדלה', sub: 'NEO בית שמש', swipe: true },
    { kind: 'type', n: '', title: '5 חדרים', big: '108–121', unit: 'מ״ר', rows: [['מרפסת', '12–18 מ״ר']] },
    end ] },
  '16-by-penthouse': { t: 'by', slides: [
    { kind: 'photo', img: IMG.byPenthouse, fx: 45, title: 'פנטהאוז', sub: '186 מ״ר ומרפסת של 50 מ״ר' } ] },
  '17-bs-tu-bishvat': { t: 'bs', slides: [
    { kind: 'photo', img: IMG.bsAerial, fy: 55, dark: true, kicker: 'ט״ו בשבט שמח', title: 'גינה פרטית משלכם',
      sub: 'דירות גן של 4 עד 5 חדרים, עם גינה פרטית של עד 148 מ״ר' } ] },
  '19-by-who-builds': { t: 'by', slides: [
    { kind: 'photo', img: IMG.byAerialSea, fy: 55, title: 'מי בונה את NEO SEA?', sub: 'יזם, בנק מלווה וקבלן מבצע', swipe: true },
    { kind: 'logos', kicker: 'מהחברות המובילות בישראל בהתחדשות עירונית', head: 'עשרות אלפי', headSub: 'יחידות דיור',
      logos: [['יזם', LOGO.dev], ['בנק מלווה', LOGO.mizrahi], ['קבלן מבצע', LOGO.shikun]],
      note: 'בנק מלווה: מזרחי טפחות · קבלן מבצע: שיכון ובינוי – סולל בונה' },
    end ] },
  '21-bs-5-questions': { t: 'bs', slides: [
    { kind: 'list', kicker: 'קונים דירה על הנייר?', title: '5 שאלות לשאול לפני שחותמים', swipe: true, items: [] },
    { kind: 'list', n: '1', title: 'מי היזם, ומי הקבלן המבצע?', body: 'בדקו מה הם כבר בנו, ואיפה.' },
    { kind: 'list', n: '2', title: 'איזו בטוחה תקבלו על כל תשלום?', body: 'שאלו מה מקבלים מול כל סכום שמעבירים.' },
    { kind: 'list', n: '3', title: 'איך בנוי לוח התשלומים?', body: 'כמה משלמים, מתי, ומה קורה אם יש עיכוב.' },
    { kind: 'list', n: '4', title: 'מה כלול במפרט הטכני?', body: 'בקשו את המפרט בכתב, לפני החתימה.' },
    { kind: 'list', n: '5', title: 'מה מועד המסירה המשוער?', body: 'ומה כתוב בחוזה למקרה של איחור.' },
    { kind: 'end', head: 'על כל השאלות האלה נשמח לענות' } ] },
  '23-bs-pool': { t: 'bs', slides: [
    { kind: 'photo', img: IMG.bsCountry, fx: 70, title: 'חופשה, כל יום', sub: 'בריכה וקאנטרי קלאב בתוך הפרויקט' } ] },
  '24-bs-all-apartments': { t: 'bs', slides: [
    { kind: 'photo', img: IMG.bsAerial, fy: 45, title: 'כל הדירות במקום אחד', sub: 'NEO בית שמש, רמת לח״י', swipe: true },
    { kind: 'summary', title: 'סוגי הדירות', rows: [['3 חדרים', '75 מ״ר'], ['4 חדרים', '85–91 מ״ר'], ['4.5 חדרים', '101–105 מ״ר'], ['5 חדרים', '108–121 מ״ר'], ['דירות גן', '4–5 חדרים, גינה עד 148 מ״ר']] },
    { kind: 'end', head: 'שלחו הודעה ונחזור אליכם עם התוכניות' } ] },
  '25-by-city-view': { t: 'by', slides: [
    { kind: 'photo', img: IMG.byLivingCity, fx: 40, title: 'תל אביב מהחלון', sub: 'NEO SEA בת ים' } ] },
};

// Escapes text, keeps number ranges (10–15) left-to-right, and pins a trailing "?" after Latin text to the RTL end.
const esc = (s) => String(s ?? '')
  .replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]))
  .replace(/\d[\d.]*–\d[\d.]*/g, (m) => `<span dir="ltr" style="unicode-bidi:isolate">${m}</span>`)
  .replace(/\?$/, '?\u200F');

function slideHTML(s, th, t) {
  const tag = (txt) => `<div class="tag">${txt}</div>`;
  const logo = `<img class="logo" src="${th.logo}">`;
  const swipe = s.swipe ? `<div class="swipe">החליקו ←</div>` : '';
  switch (s.kind) {
    case 'photo': return `
      <div class="bg" style="background-image:url('${s.img}');background-position:${s.fx ?? 50}% ${s.fy ?? 50}%"></div>
      <div class="shade ${s.dark ? 'dark' : ''}"></div>${tag('הדמיה')}${logo}
      <div class="photo-text">${s.kicker ? `<div class="kicker">${esc(s.kicker)}</div>` : ''}
        <h1>${esc(s.title)}</h1><div class="rule"></div><p>${esc(s.sub)}</p></div>${swipe}`;
    case 'type': return `${logo}<div class="center">
      <div class="kicker">סוגי הדירות</div>${s.n ? `<div class="num">${s.n}</div>` : ''}
      <h2>${esc(s.title)}</h2>
      <div class="box">${s.pre ? `<div class="pre">${s.pre}</div>` : ''}<div class="big">${s.big}</div><div class="unit">${esc(s.unit)}</div></div>
      <div class="rows">${s.rows.map(([k, v]) => `<div class="row"><span>${esc(k)}</span><b>${esc(v)}</b></div>`).join('')}</div></div>`;
    case 'plan': return `${logo}<div class="center">
      <div class="kicker">תוכנית דירה</div><h2>${esc(s.title)}</h2>
      <div class="plan"><img src="${s.img}"></div>
      <div class="rows">${s.rows.map(([k, v]) => `<div class="row"><span>${esc(k)}</span><b>${esc(v)}</b></div>`).join('')}</div>
      <div class="fine">התוכנית להמחשה בלבד</div></div>`;
    case 'logos': return `${logo}<div class="center">
      <div class="kicker">${esc(s.kicker)}</div><div class="head">${esc(s.head)}</div><div class="headsub">${esc(s.headSub)}</div><div class="rule c"></div>
      <div class="logos">${s.logos.map(([k, src]) => `<div class="lg"><span>${esc(k)}</span><img src="${src}"></div>`).join('')}</div>
      <div class="fine">${esc(s.note)}</div></div>`;
    case 'list': return `${logo}<div class="center ${s.n ? '' : 'cover'}">
      ${s.kicker ? `<div class="kicker">${esc(s.kicker)}</div>` : ''}${s.n ? `<div class="qnum">${s.n}</div>` : ''}
      <h2 class="${s.n ? 'q' : 'big2'}">${esc(s.title)}</h2>${s.body ? `<div class="rule c"></div><p class="body">${esc(s.body)}</p>` : ''}</div>${swipe}`;
    case 'compare': return `${logo}<div class="center">
      <h2 class="big2">${esc(s.title)}</h2>
      <div class="cmp">${s.cols.map(([h, n, b]) => `<div class="col"><div class="ch">${esc(h)}</div><div class="cn">${n}</div><div class="cu">מ״ר</div><div class="cb">${esc(b)}</div></div>`).join('')}</div>
      <p class="body">${esc(s.q)}</p></div>${swipe}`;
    case 'summary': return `${logo}<div class="center">
      <div class="kicker">NEO בית שמש</div><h2>${esc(s.title)}</h2><div class="rule c"></div>
      <div class="rows wide">${s.rows.map(([k, v]) => `<div class="row"><b>${esc(k)}</b><span>${esc(v)}</span></div>`).join('')}</div></div>`;
    case 'end': return `
      <div class="bg dim" style="background-image:url('${t === 'bs' ? IMG.bsAerial : IMG.byAerialSea}')"></div>${tag('הדמיה')}
      <div class="center endc"><img class="endlogo" src="${th.logo}">
        <div class="endhead">${esc(s.head || 'תאמו פגישה במשרד המכירות')}</div>
        <div class="phone">${PHONE}</div>
        <div class="ms"><span>שיווק</span><img src="${LOGO.ms}"></div></div>`;
  }
}

function page(s, th, t) {
  return `<!doctype html><html lang="he" dir="rtl"><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Heebo:wght@200;300;400;500;700&family=Frank+Ruhl+Libre:wght@300;400;500&display=swap" rel="stylesheet">
<style>
*{margin:0;box-sizing:border-box}
html,body{width:1080px;height:1350px;overflow:hidden}
body{position:relative;font-family:Heebo,sans-serif;color:${th.ink};
  background:radial-gradient(120% 80% at 50% 0%, color-mix(in oklab, ${th.navy} 75%, #2a4a8a) 0%, ${th.navy} 60%, color-mix(in oklab, ${th.navy} 80%, #000) 100%)}
.bg{position:absolute;inset:0;background-size:cover}
.bg.dim{filter:brightness(.32) saturate(.8)}
.shade{position:absolute;inset:0;background:linear-gradient(to top, rgba(4,10,24,.9) 0%, rgba(4,10,24,.55) 30%, rgba(4,10,24,0) 58%)}
.shade.dark{background:linear-gradient(to top, rgba(4,10,24,.92) 0%, rgba(4,10,24,.6) 45%, rgba(4,10,24,.25) 100%)}
.tag{position:absolute;top:44px;left:48px;font-size:22px;letter-spacing:.04em;padding:6px 14px;background:rgba(0,0,0,.35);border:1px solid rgba(255,255,255,.25);border-radius:4px;color:#fff;z-index:3}
.logo{position:absolute;top:40px;right:48px;height:64px;z-index:3}
.photo-text{position:absolute;right:72px;left:72px;bottom:110px;z-index:2}
h1{font-family:"Frank Ruhl Libre",serif;font-weight:400;font-size:92px;line-height:1.08}
.rule{width:96px;height:3px;background:${th.accent};margin:28px 0}
.rule.c{margin:32px auto}
.photo-text p{font-size:38px;font-weight:300;color:${th.mist};line-height:1.35}
.kicker{font-size:28px;letter-spacing:.06em;color:${th.accent};font-weight:500;margin-bottom:18px}
.swipe{position:absolute;bottom:44px;left:56px;font-size:26px;color:${th.mist};z-index:3}
.center{position:absolute;inset:150px 80px 110px;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center}
.num{direction:ltr;unicode-bidi:isolate;font-size:26px;color:${th.accent};letter-spacing:.12em;margin-bottom:14px}
h2{font-family:"Frank Ruhl Libre",serif;font-weight:400;font-size:96px;line-height:1.1}
h2.big2{font-size:104px}
h2.q{font-size:76px;line-height:1.2}
.box{margin:56px 0 48px;border:2px solid ${th.accent};padding:44px 70px;min-width:460px}
.pre{font-size:30px;color:${th.mist};margin-bottom:4px}
.big{font-size:150px;font-weight:200;line-height:1;direction:ltr}
.unit{font-size:32px;color:${th.mist};margin-top:12px}
.rows{width:620px}
.rows.wide{width:860px}
.row{display:flex;justify-content:space-between;align-items:baseline;padding:20px 4px;border-top:1px solid rgba(255,255,255,.16);font-size:34px}
.row span{color:${th.mist};font-weight:300}
.row b{font-weight:500}
.rows.wide .row{font-size:40px;padding:26px 4px}
.plan{background:#fff;border-radius:6px;padding:24px;margin:40px 0 36px;width:900px}
.plan img{width:100%;display:block}
.fine{font-size:22px;color:${th.mist};margin-top:28px;opacity:.8}
.head{font-family:"Frank Ruhl Libre",serif;font-size:120px;font-weight:400;color:${th.accent === '#cdb07a' ? th.accent : th.ink};margin-top:10px}
.headsub{font-size:44px;font-weight:300;color:${th.mist}}
.logos{display:flex;gap:70px;justify-content:center;align-items:flex-end;margin-top:30px;flex-wrap:wrap}
.lg{display:flex;flex-direction:column;align-items:center;gap:22px}
.lg span{font-size:26px;color:${th.accent};letter-spacing:.06em}
.lg img{height:120px;max-width:300px;object-fit:contain}
.qnum{font-family:"Frank Ruhl Libre",serif;font-size:220px;line-height:1;color:${th.accent};font-weight:300;margin-bottom:20px}
.body{font-size:42px;font-weight:300;color:${th.mist};line-height:1.45;max-width:820px}
.cover h2{margin-top:10px}
.cmp{display:flex;gap:40px;margin:64px 0 56px}
.col{border:2px solid ${th.accent};padding:44px 40px;width:400px}
.ch{font-size:40px;font-weight:500}
.cn{white-space:nowrap;font-size:104px;font-weight:200;line-height:1.1;margin-top:18px;direction:ltr}
.cu{font-size:30px;color:${th.mist}}
.cb{font-size:28px;color:${th.mist};margin-top:22px;padding-top:22px;border-top:1px solid rgba(255,255,255,.16)}
.endc{inset:0 80px}
.endlogo{height:170px;margin-bottom:70px}
.endhead{font-size:54px;font-weight:300;line-height:1.3;max-width:820px}
.phone{font-size:96px;font-weight:400;margin-top:30px;direction:ltr;letter-spacing:.02em}
.ms{position:absolute;bottom:90px;display:flex;flex-direction:column;align-items:center;gap:10px;font-size:22px;color:${th.mist}}
.ms img{height:56px}
</style></head><body>${slideHTML(s, th, t)}</body></html>`;
}

(async () => {
  const only = process.argv[2];
  const browser = await chromium.launch();
  const ctx = await browser.newContext({ viewport: { width: 1080, height: 1350 }, deviceScaleFactor: 1 });
  const pg = await ctx.newPage();
  for (const [id, post] of Object.entries(SPEC)) {
    if (only && id !== only) continue;
    const th = THEME[post.t];
    const multi = post.slides.length > 1;
    const dir = multi ? path.join(OUT, id) : OUT;
    fs.mkdirSync(dir, { recursive: true });
    for (let i = 0; i < post.slides.length; i++) {
      const tmp = path.join(A, `_slide.html`);
      fs.writeFileSync(tmp, page(post.slides[i], th, post.t));
      await pg.goto('file://' + tmp, { waitUntil: 'networkidle' });
      await pg.evaluate(() => document.fonts.ready);
      const file = multi ? path.join(dir, `${String(i + 1).padStart(2, '0')}.jpg`) : path.join(OUT, `${id}.jpg`);
      await pg.screenshot({ path: file, type: 'jpeg', quality: 90 });
    }
    console.log('ok', id, post.slides.length);
  }
  await browser.close();
})();
