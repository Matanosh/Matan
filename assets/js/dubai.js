/* Dubai landing page: lead form with a simple A/B/C rating, ad-source tracking, and the phone's sticky button. */
(() => {
  const year = document.querySelector('[data-year]');
  if (year) year.textContent = new Date().getFullYear();

  // Remember where the visitor came from (ad campaign tags), so each lead shows its source.
  const q = new URLSearchParams(location.search);
  const TAGS = ['utm_source', 'utm_medium', 'utm_campaign', 'utm_content', 'utm_term'];
  let source = {};
  try { source = JSON.parse(sessionStorage.getItem('lp-source') || '{}'); } catch {}
  TAGS.forEach((k) => { if (q.get(k)) source[k] = q.get(k).slice(0, 120); });
  if (q.get('gclid')) source.click = 'Google Ads';
  if (q.get('fbclid')) source.click = 'Facebook/Instagram';
  try { sessionStorage.setItem('lp-source', JSON.stringify(source)); } catch {}

  const form = document.querySelector('[data-lead-form]');
  const status = document.querySelector('[data-lead-status]');
  if (!form) return;

  // "Details on X" links tick that project in the form.
  document.querySelectorAll('[data-project]').forEach((a) => a.addEventListener('click', () => {
    const box = form.querySelector(`input[name="project"][value="${a.dataset.project}"]`);
    if (box) box.checked = true;
  }));

  // Lead rating. A: buying in the coming months with a known budget. B: within a year, or a known budget. C: everyone else.
  const rate = (budget, when) => {
    const knownBudget = budget && budget !== 'עוד לא יודע/ת';
    if (when === 'בחודשים הקרובים' && knownBudget) return 'A';
    if (when === 'בחודשים הקרובים' || when === 'בתוך שנה' || knownBudget) return 'B';
    return 'C';
  };

  const ENDPOINT = 'https://formsubmit.co/ajax/office@msgp.co.il';
  form.addEventListener('submit', async (e) => {
    e.preventDefault();
    const checks = [
      ['#l-name', '#le-name', (v) => v.trim().length > 1],
      ['#l-phone', '#le-phone', (v) => v.replace(/[^\d]/g, '').length >= 9],
    ];
    let first = null;
    checks.forEach(([i, er, ok]) => {
      const el = form.querySelector(i), err = form.querySelector(er), good = ok(el.value);
      el.setAttribute('aria-invalid', String(!good)); err.hidden = good;
      if (!good && !first) first = el;
    });
    const privacy = form.querySelector('#l-privacy');
    form.querySelector('#le-privacy').hidden = privacy.checked;
    privacy.setAttribute('aria-invalid', String(!privacy.checked));
    if (!privacy.checked && !first) first = privacy;
    if (first) { first.focus(); return; }

    const d = new FormData(form);
    if (d.get('_honey')) return;
    const grade = rate(d.get('budget'), d.get('when'));
    const rows = {
      'דירוג ליד': grade,
      'שם': d.get('name'), 'טלפון': d.get('phone'),
      'תקציב': d.get('budget') || 'לא צוין', 'מתי': d.get('when') || 'לא צוין',
      'מטרה': d.get('goal') || 'לא צוין', 'פרויקטים': d.getAll('project').join(', ') || 'לא צוין',
      'חזרה ב': d.get('reach') || 'לא צוין',
      'אישור עדכונים': d.get('marketing') ? 'כן' : 'לא',
      'אישור מדיניות פרטיות': 'כן',
      'דף': 'דף נחיתה דובאי',
      'מקור': [source.click, source.utm_source, source.utm_campaign, source.utm_content].filter(Boolean).join(' / ') || 'ישיר',
    };
    const subject = `[${grade}] ליד דובאי: ${rows['שם']}`;
    const btn = form.querySelector('button[type="submit"]');
    btn.disabled = true; status.textContent = 'שולחים...';
    try {
      const res = await fetch(ENDPOINT, { method: 'POST', headers: { 'Content-Type': 'application/json', Accept: 'application/json' },
        body: JSON.stringify({ ...rows, _subject: subject, _template: 'table', _captcha: 'false' }) });
      const data = await res.json().catch(() => ({}));
      if (!res.ok || String(data.success) !== 'true') throw new Error('send');
      form.reset();
      status.textContent = 'תודה! קיבלנו את הפרטים ונחזור אליכם בהקדם.';
      (window.dataLayer = window.dataLayer || []).push({ event: 'lead', lead_grade: grade, page: 'dubai' });
      if (typeof window.fbq === 'function') window.fbq('track', 'Lead');
    } catch {
      const body = Object.entries(rows).map(([k, v]) => `${k}: ${v}`).join('\n');
      location.href = `mailto:office@msgp.co.il?subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(body)}`;
      status.textContent = 'ניסינו לפתוח הודעת מייל מוכנה עם הפרטים. אם היא לא נפתחה, התקשרו 072-2133266 או כתבו ל־office@msgp.co.il.';
    } finally { btn.disabled = false; }
  });

  // Phone: hide the sticky button while the form is on screen.
  const sticky = document.querySelector('.lp-sticky');
  const lead = document.getElementById('lead');
  if (sticky && lead && 'IntersectionObserver' in window) {
    new IntersectionObserver(([en]) => sticky.classList.toggle('is-hidden', en.isIntersecting)).observe(lead);
  }
})();
