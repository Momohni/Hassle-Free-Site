{
  // Mobile menu
  const btn = document.querySelector('.menu-btn');
  const nav = document.getElementById('site-nav');
  if (btn && nav) {
    btn.addEventListener('click', () => {
      const open = nav.classList.toggle('open');
      btn.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
    nav.addEventListener('click', e => { if (e.target.closest('a')) { nav.classList.remove('open'); btn.setAttribute('aria-expanded', 'false'); } });
  }

  // Package Hub: show the chosen plan's price inside the renewal terms
  const priceEl = document.getElementById('sel-price');
  document.querySelectorAll('input[name="plan"]').forEach(r => r.addEventListener('change', () => {
    if (priceEl && r.checked) priceEl.textContent = '$' + r.dataset.price + ' per month (' + r.dataset.name + ')';
    const pe = document.getElementById('plan-err'); if (pe) pe.style.display = 'none';
  }));

  // Form validation with messages next to each field
  const emailOk = v => /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v);
  const phoneOk = v => v.replace(/\D/g, '').length >= 10;
  const zipOk = v => /^\d{5}(-\d{4})?$/.test(v.trim());

  function check(el) {
    const box = el.closest('.field, .check');
    if (!box) return true;
    let ok = true, msg = '';
    const v = (el.value || '').trim();
    if (el.type === 'checkbox') ok = !el.required || el.checked;
    else if (el.required && !v) { ok = false; msg = el.tagName === 'SELECT' ? 'Please choose an option.' : 'Please fill this in.'; }
    else if (v && el.type === 'email' && !emailOk(v)) { ok = false; msg = 'Please enter a valid email address, like name@example.com.'; }
    else if (v && el.type === 'tel' && !phoneOk(v)) { ok = false; msg = 'Please enter a 10-digit phone number.'; }
    else if (v && el.name === 'b-zip' && !zipOk(v)) { ok = false; msg = 'Please enter a 5-digit ZIP code.'; }
    box.classList.toggle('bad', !ok);
    el.setAttribute('aria-invalid', ok ? 'false' : 'true');
    const err = document.getElementById(el.id + '-err');
    if (err) {
      if (msg) err.textContent = msg;
      const d = (el.getAttribute('aria-describedby') || '').split(' ').filter(x => x && x !== err.id);
      if (!ok) d.push(err.id);
      if (d.length) el.setAttribute('aria-describedby', d.join(' ')); else el.removeAttribute('aria-describedby');
    }
    return ok;
  }

  document.querySelectorAll('form[data-form]').forEach(form => {
    form.querySelectorAll('input, select, textarea').forEach(el => {
      el.addEventListener('blur', () => { if (el.type !== 'radio' && (el.value || el.type === 'checkbox')) check(el); });
      el.addEventListener('change', () => { if (el.closest('.bad')) check(el); });
    });
    form.addEventListener('submit', e => {
      e.preventDefault();
      let first = null;
      form.querySelectorAll('input:not([type=radio]), select, textarea').forEach(el => { if (!check(el) && !first) first = el; });
      const radios = form.querySelectorAll('input[type=radio][required]');
      if (radios.length && ![...radios].some(r => r.checked)) {
        const pe = document.getElementById('plan-err'); if (pe) pe.style.display = 'block';
        if (!first) first = radios[0];
      }
      if (first) { first.focus(); return; }
      const ok = document.getElementById(form.id + '-ok');
      if (ok) { ok.classList.add('show'); ok.focus(); }
      form.querySelectorAll('button[type=submit]').forEach(b => b.disabled = true);
    });
  });
}

// Scroll reveal (ui-ux-pro-max "Scroll Reveal / Standard": 24px, 500ms, 0.08s stagger, max 8 per group)
{
  const root = document.documentElement;
  if (root.classList.contains('motion') && 'IntersectionObserver' in window) {
    const groups = ['.grid', '.steps', '.plans', '.qgrid', '.proof', '.strip .wrap'];
    const singles = '.band h2, .band .lead, .split > *, details, .form, .callout, .disclosure, table, .doc > p, .doc > ul';
    const els = new Set();
    groups.forEach(sel => document.querySelectorAll(sel).forEach(g => {
      if (g.closest('.hero')) return;
      [...g.children].forEach((c, i) => { c.style.setProperty('--d', (Math.min(i, 7) * 0.08) + 's'); els.add(c); });
    }));
    document.querySelectorAll(singles).forEach(e => { if (!e.closest('.hero') && !e.closest('.grid,.steps,.plans,.qgrid')) els.add(e); });
    const io = new IntersectionObserver(entries => entries.forEach(en => {
      if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); }
    }), { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
    els.forEach(e => { e.classList.add('rv'); io.observe(e); });
    // Safety: never leave content hidden (e.g. print, very tall screens)
    window.addEventListener('beforeprint', () => els.forEach(e => e.classList.add('in')));
  }
}
