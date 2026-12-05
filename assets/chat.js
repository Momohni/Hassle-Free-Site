window.HF_KB={"name": "Hassle-Free Services", "phone": "(516) 814-9833", "phoneE164": "+15168149833", "email": "Hasslefree718@gmail.com", "hours": [["Monday to Friday", "8:00 AM to 6:00 PM"], ["Saturday", "10:00 AM to 6:00 PM"], ["Sunday", "Closed"]], "logo": "assets/img/logo-mark.webp", "preview": false, "endpoint": "", "services": [{"id": "senior", "name": "Senior Errand & Companion", "price": 100, "minimum": "Includes up to 2 hours", "extra": "$50 per additional hour", "blurb": "Friendly companionship and errand help for older adults: grocery and pharmacy runs, post office and package errands, conversation and company.", "note": "Non-medical only. No bathing, dressing, toileting, lifting, feeding or medication administration."}, {"id": "pharmacy", "name": "Pharmacy Pickup & Delivery", "price": 45, "minimum": "1 hour minimum", "extra": "$20 per additional hour", "blurb": "We pick up prepared pharmacy orders and bring them to your door, sealed and unopened.", "note": "You make sure the order is ready and give any authorization the pharmacy requires. Medication cost is billed separately."}, {"id": "packages", "name": "Package Pickup & Drop-Off", "price": 35, "minimum": "1 hour minimum", "extra": "$15 per additional hour", "blurb": "Returns and shipments taken off your hands: prepaid, packaged USPS, UPS, FedEx and Amazon returns and other approved shipments.", "note": "Packages must be prepaid and properly packed. Extra fees may apply for long distances."}, {"id": "grocery", "name": "Grocery & Personal Shopping", "price": 45, "minimum": "1 hour minimum", "extra": "$15 per additional hour", "blurb": "Send us your list. We shop, check with you before any big substitution, and deliver.", "note": "The cost of groceries and items is billed separately, at cost."}, {"id": "laundry", "name": "Laundry Pickup & Drop-Off", "price": 40, "minimum": "1 hour minimum", "extra": "$15 per additional hour", "blurb": "We take your laundry to the laundromat or dry cleaner and bring it back when it's done.", "note": "Laundromat and dry-cleaning charges are separate from our fee."}, {"id": "home-cleaning", "name": "Residential House Cleaning", "price": 175, "minimum": "2 hour minimum", "extra": "$75 per additional hour", "blurb": "Light housekeeping for your home: kitchens, bathrooms, floors, dusting and trash.", "note": "Final price depends on the size and condition of the home and the services requested. We confirm it before we start."}, {"id": "office-cleaning", "name": "Commercial & After-Hours Cleaning", "price": 350, "minimum": "2 hour minimum", "extra": "$175 per additional hour", "blurb": "After-hours cleaning for offices and other approved commercial spaces.", "note": "Final price depends on the size of the space, frequency and services requested. We confirm it before we start."}, {"id": "hair", "name": "Hair Care Treatment & Wash", "price": 25, "minimum": "Booking fee", "extra": "Treatment price confirmed when we book you in", "blurb": "In-home hair care treatment and wash, by appointment.", "note": "The $25 booking fee secures your appointment and is non-refundable, as set out in our cancellation policy."}], "plans": [{"name": "HFS Basic", "price": 10, "limit": "Up to 5 standard packages a month"}, {"name": "HFS Plus", "price": 15, "limit": "Up to 15 standard packages a month"}, {"name": "HFS Premium", "price": 25, "limit": "Up to 25 standard packages a month"}, {"name": "HFS Business", "price": 45, "limit": "High-volume business receiving. Package limits agreed with you."}]};
// Chat assistant. Answers only from the facts on this site (HF_KB, generated from data.py),
// so it never invents prices or promises. Can take a call request or a message.
// It is rule-based on purpose: no AI service sees visitor data and nothing is made up.
(() => {
  const KB = window.HF_KB; if (!KB) return;
  const L = p => (window.HF_BUNDLE && /\.html$/.test(p) ? '#' + p.replace(/\.html$/, '').replace(/^index$/, 'home') : p);
  const esc = s => String(s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  const link = (p, t) => `<a href="${L(p)}">${esc(t)}</a>`;
  const ICON = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" focusable="false">';

  // ---- markup
  const fab = document.createElement('button');
  fab.type = 'button'; fab.className = 'chat-fab'; fab.setAttribute('aria-expanded', 'false'); fab.setAttribute('aria-controls', 'hf-chat');
  fab.innerHTML = `<span class="dot" aria-hidden="true"></span>${ICON}<path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/></svg><span class="lbl">Questions? Chat with us</span>`;
  fab.setAttribute('aria-label', 'Open chat: ask a question or book a call');
  const box = document.createElement('section');
  box.className = 'chat'; box.id = 'hf-chat'; box.hidden = true;
  box.setAttribute('role', 'dialog'); box.setAttribute('aria-modal', 'false'); box.setAttribute('aria-labelledby', 'hf-chat-title');
  box.innerHTML = `
   <div class="chat-head"><span class="av"><img src="${KB.logo}" alt="" width="30" height="30"></span>
    <div><h2 id="hf-chat-title">Hassle-Free assistant</h2><p>Answers about our services, or book a call</p></div>
    <button type="button" class="chat-x" aria-label="Close chat">${ICON}<path d="M18 6 6 18M6 6l12 12"/></svg></button></div>
   <p class="chat-note">Automated assistant, not a person. Please don't share medical, card or bank details here. In an emergency, call 911.</p>
   <div class="chat-log" role="log" aria-live="polite" aria-relevant="additions"></div>
   <p class="chat-err" id="hf-chat-err" role="alert"></p>
   <form class="chat-form" novalidate><label class="sr" for="hf-chat-in">Type your message</label>
    <input id="hf-chat-in" autocomplete="off" placeholder="Type a question…" aria-describedby="hf-chat-err">
    <button type="submit" aria-label="Send">${ICON}<path d="m22 2-7 20-4-9-9-4z"/><path d="M22 2 11 13"/></svg></button></form>`;
  document.body.append(fab, box);
  const log = box.querySelector('.chat-log'), form = box.querySelector('form'), input = box.querySelector('input'), err = box.querySelector('.chat-err');

  // ---- helpers
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const scroll = () => { log.scrollTop = log.scrollHeight; };
  function say(html, who = 'bot') { const d = document.createElement('div'); d.className = 'msg ' + who; d.innerHTML = html; log.append(d); scroll(); return d; }
  function bot(html, chips) {
    return new Promise(res => {
      const t = document.createElement('div'); t.className = 'msg bot typing'; t.setAttribute('aria-hidden', 'true'); t.innerHTML = '<i></i><i></i><i></i>';
      log.append(t); scroll();
      setTimeout(() => { t.remove(); say(html); if (chips) showChips(chips); res(); }, reduce ? 0 : 450);
    });
  }
  function showChips(list) {
    clearChips();
    const w = document.createElement('div'); w.className = 'chips'; w.setAttribute('role', 'group'); w.setAttribute('aria-label', 'Suggested replies');
    list.forEach(([label, fn, cls]) => {
      const b = document.createElement('button'); b.type = 'button'; b.className = 'chip' + (cls ? ' ' + cls : ''); b.textContent = label;
      b.addEventListener('click', () => { clearChips(); say(esc(label), 'me'); fn(); });
      w.append(b);
    });
    log.append(w); scroll();
  }
  function clearChips() { log.querySelectorAll('.chips').forEach(c => c.remove()); }
  const MAIN = () => [['Prices', prices], ['Package Hub', hub], ['Hours & area', hours], ['Book a call', startCall, 'lime'], ['Leave a message', startMsg]];
  const more = () => showChips([['Book a call', startCall, 'lime'], ['Something else', menu]]);
  function menu() { bot('What can I help with?', MAIN()); }

  // ---- answers (all text comes from the site's own data)
  function prices() {
    const rows = KB.services.map(s => `• ${esc(s.name)}: from $${s.price} (${esc(s.minimum)}${s.extra ? ', ' + esc(s.extra) : ''})`).join('\n');
    bot(`Our starting prices:\n${rows}\n\nAnything we buy for you is billed at cost, with the receipt. Full details: ${link('services.html', 'Services & prices')}.`).then(more);
  }
  function hub() {
    const rows = KB.plans.map(p => `• ${esc(p.name)}: $${p.price}/month, ${esc(p.limit.charAt(0).toLowerCase() + p.limit.slice(1))}`).join('\n');
    bot(`The Package Hub receives and holds your packages so nothing gets stolen from your doorstep.\n${rows}\n\nPlans renew monthly until you cancel, and you can ${link('cancel.html', 'cancel online')} any time. ${link('package-hub.html', 'See the Package Hub')}.`).then(more);
  }
  function hours() { bot(`We're open ${KB.hours.map(h => h[0] + ' ' + h[1]).join(', ')}.\nWe serve clients in New York and confirm we can reach your address before anything is booked.\nCall ${link('tel:' + KB.phoneE164, KB.phone)} or email ${link('mailto:' + KB.email, KB.email)}.`).then(more); }
  function service(s) { bot(`${esc(s.name)}: from $${s.price}, ${esc(s.minimum.toLowerCase())}${s.extra ? ', ' + esc(s.extra.charAt(0).toLowerCase() + s.extra.slice(1)) : ''}.\n${esc(s.blurb)}${s.note ? '\n\n' + esc(s.note) : ''}\n\n${link('book.html', 'Book this service')}`).then(more); }
  const say1 = t => () => bot(t).then(more);

  const INTENTS = [
    [/emergenc|911|ambulance|chest pain|can'?t breathe|fell|fall(en)?\b/, say1('If this is an emergency, please call 911 now. We are a non-medical service and can\'t help in an emergency.')],
    [/human|\bperson\b|someone|agent|talk to|speak to|call me|phone call|book.*call|schedule.*call|consult/, () => startCall()],
    [/message|email you|contact|reach you|get in touch/, () => startMsg()],
    [/cancel.*(member|plan|hub|subscri)|unsubscri|stop.*(plan|member)/, say1(`You can cancel your Package Hub membership any time on our ${link('cancel.html', 'Cancel Membership page')}, by email or by phone. You won't be charged again after cancelling.`)],
    [/cancel|reschedul/, say1(`You can cancel or reschedule a booking with at least 24 hours' notice. Later cancellations may carry a fee. Details are in our ${link('terms.html', 'Terms of Service')}.`)],
    [/package hub|membership|member|plan|hold.*package|receive.*package|mailbox|stolen/, hub],
    [/hour|open|close|when|saturday|sunday|weekend|area|where|location|borough|brooklyn|queens|bronx|manhattan|staten|long island|nassau|suffolk|serve/, hours],
    [/pay|card|cash|zelle|venmo|stripe|square|invoice/, say1('Nothing is charged when you request a booking. Once we confirm the details, we send you a secure payment link. Package Hub memberships are paid monthly by card on a secure checkout page.')],
    [/medic|nurs|bath|dress|toilet|lift|feed|medication|insulin|wound|home care|hha|aide/, say1('Our senior companion and pharmacy services are non-medical. We don\'t bathe, dress, lift, feed or give medication. For that kind of care, please contact a licensed home care agency.')],
    [/privacy|data|personal information/, say1(`You can read how we handle your information in our ${link('privacy.html', 'Privacy Policy')}.`)],
    [/text|sms/, say1('We only text you if you tick the box to agree to texts. You can reply STOP at any time to opt out.')],
    [/refund|complain|problem|damag|lost|broken|unhappy/, say1(`Sorry to hear that. Please tell us within 48 hours by phone or email and we'll make it right. Our ${link('terms.html', 'Terms of Service')} explain how.`)],
    [/price|cost|how much|rate|fee|charge|cheap|expensive|\$/, prices],
    [/book|appointment|reserve|hire|schedule/, say1(`You can request a service on our ${link('book.html', 'booking page')}. Nothing is charged until we confirm the details with you.`)],
    [/^(hi|hello|hey|good (morning|afternoon|evening))\b/, menu],
    [/thank/, say1('You\'re welcome! Anything else?')],
  ];
  const SVC_WORDS = { senior: /senior|elder|companion|older|grand|mom|dad|parent/, pharmacy: /pharma|prescription|drug|medicine|cvs|walgreen|rite aid/, packages: /return|ship|drop[- ]?off|usps|ups|fedex|amazon|post office/, grocery: /grocer|shop|food|supermarket|store/, laundry: /laundr|wash|dry ?clean|clothes/, 'home-cleaning': /house|home clean|apartment|clean my|residential/, 'office-cleaning': /office|commercial|business clean|after[- ]hours/, hair: /hair|braid|wash and set|scalp/ };

  function answer(text) {
    const t = text.toLowerCase();
    for (const [re, fn] of INTENTS.slice(0, 3)) if (re.test(t)) return fn();
    for (const s of KB.services) if (SVC_WORDS[s.id] && SVC_WORDS[s.id].test(t) && !/package hub|member/.test(t)) return service(s);
    for (const [re, fn] of INTENTS.slice(3)) if (re.test(t)) return fn();
    bot('I\'m not sure I can answer that one. Would you like to book a call with our team, or leave a message?', [['Book a call', startCall, 'lime'], ['Leave a message', startMsg], ['See the menu', menu]]);
  }

  // ---- step-by-step forms inside the chat (call request / message)
  let flow = null;
  const emailOk = v => /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v);
  const phoneOk = v => v.replace(/\D/g, '').length >= 10;
  function ask(step) {
    input.type = step.type || 'text'; input.autocomplete = step.auto || 'off';
    input.placeholder = step.ph || 'Type your answer…';
    return bot(step.q, step.chips);
  }
  function openDays() {
    // next 6 open days, starting tomorrow (Eastern Time is shown to the visitor)
    const out = [], d = new Date(); d.setHours(12, 0, 0, 0);
    while (out.length < 6) { d.setDate(d.getDate() + 1); if (d.getDay() !== 0) out.push(new Date(d)); }
    return out;
  }
  function slots(day) {
    const start = day.getDay() === 6 ? 10 : 9, out = [];
    for (let h = start; h < 18; h++) for (const m of [0, 30]) { if (h === 17 && m === 30) continue; const ap = h < 12 ? 'AM' : 'PM'; out.push(`${((h + 11) % 12) + 1}:${m ? '30' : '00'} ${ap}`); }
    return out;
  }
  const fmtDay = d => d.toLocaleDateString('en-US', { weekday: 'long', month: 'long', day: 'numeric' });

  function startCall() {
    flow = { kind: 'call', data: {}, steps: [
      { key: 'name', q: 'Happy to set up a call. What\'s your name?', auto: 'name', ph: 'Your name' },
      { key: 'email', q: 'Thanks! What email should we send the confirmation to?', type: 'email', auto: 'email', ph: 'name@example.com', check: v => emailOk(v) || 'Please enter a valid email address, like name@example.com.' },
      { key: 'phone', q: 'And the best phone number to call you on?', type: 'tel', auto: 'tel', ph: '(516) 555-1234', check: v => phoneOk(v) || 'Please enter a 10-digit phone number.' },
      { key: 'day', q: 'Which day suits you?', pick: () => openDays().map(d => [fmtDay(d), d]) },
      { key: 'time', q: 'What time? (Eastern Time)', pick: () => slots(flow.data.dayObj).map(s => [s, s]) },
      { key: 'topic', q: 'What would you like to talk about? A sentence is plenty.', ph: 'For example: weekly grocery runs for my mom' },
    ] };
    next();
  }
  function startMsg() {
    flow = { kind: 'msg', data: {}, steps: [
      { key: 'name', q: 'Sure. What\'s your name?', auto: 'name', ph: 'Your name' },
      { key: 'email', q: 'What email should we reply to?', type: 'email', auto: 'email', ph: 'name@example.com', check: v => emailOk(v) || 'Please enter a valid email address, like name@example.com.' },
      { key: 'topic', q: 'What\'s your message?', ph: 'Type your message' },
    ] };
    next();
  }
  function next() {
    const step = flow.steps.find(s => !(s.key in flow.data));
    if (!step) return confirmFlow();
    flow.cur = step;
    if (step.pick) {
      const opts = step.pick();
      ask(step).then(() => showChips(opts.map(([label, val]) => [label, () => { flow.data[step.key] = label; if (step.key === 'day') flow.data.dayObj = val; next(); }])));
    } else ask(step).then(() => input.focus());
  }
  function confirmFlow() {
    flow.cur = null; const d = flow.data;
    const sum = flow.kind === 'call'
      ? `Please check your call request:\n• Name: ${esc(d.name)}\n• Email: ${esc(d.email)}\n• Phone: ${esc(d.phone)}\n• When: ${esc(d.day)} at ${esc(d.time)} (Eastern Time)\n• About: ${esc(d.topic)}`
      : `Please check your message:\n• Name: ${esc(d.name)}\n• Email: ${esc(d.email)}\n• Message: ${esc(d.topic)}`;
    bot(sum).then(() => {
      const c = document.createElement('label'); c.className = 'chat-consent';
      c.innerHTML = `<input type="checkbox" id="hf-chat-ok"><span>Email me ${flow.kind === 'call' ? 'a confirmation and a reminder about this call' : 'a reply'}. I've read the ${link('privacy.html', 'Privacy Policy')}.</span>`;
      log.append(c); scroll();
      showChips([[flow.kind === 'call' ? 'Send call request' : 'Send message', send, 'lime'], ['Start again', () => (flow.kind === 'call' ? startCall() : startMsg())], ['Cancel', menu]]);
    });
  }
  function send() {
    const ok = document.getElementById('hf-chat-ok');
    if (!ok || !ok.checked) {
      err.textContent = 'Please tick the box so we can email you.';
      showChips([[flow.kind === 'call' ? 'Send call request' : 'Send message', send, 'lime'], ['Cancel', menu]]);
      ok && ok.focus(); return;
    }
    err.textContent = ''; ok.disabled = true;
    const F = flow; flow = null; // keep this request's answers even after the chat moves on
    const payload = { type: F.kind, ...F.data, page: location.href, sentAt: new Date().toISOString() }; delete payload.dayObj;
    // At launch: POST payload to the form/booking endpoint (KB.endpoint), which emails the owner and the visitor.
    const done = () => bot(F.kind === 'call'
      ? `Done! We've got your call request for ${esc(F.data.day)} at ${esc(F.data.time)}. You'll get an email at ${esc(F.data.email)} confirming the time. If that slot is taken, we'll offer the closest one.`
      : `Thanks, ${esc(F.data.name)}! Your message is in. We'll reply to ${esc(F.data.email)}.`, [['Ask something else', menu]]);
    if (KB.endpoint) fetch(KB.endpoint, { method: 'POST', headers: { 'Content-Type': 'application/json', Accept: 'application/json' }, body: JSON.stringify(payload) })
      .then(r => { if (!r.ok) throw 0; done(); })
      .catch(() => bot(`Sorry, that didn't send. Please call ${link('tel:' + KB.phoneE164, KB.phone)} or email ${link('mailto:' + KB.email, KB.email)}.`, [['Try again', () => { flow = F; send(); }], ['Menu', menu]]));
    else if (KB.preview) { say('<em>Preview: nothing is sent yet. At launch this goes to the owner\'s email and booking calendar.</em>'); done(); }
    else bot(`Online requests aren't switched on yet. Please call ${link('tel:' + KB.phoneE164, KB.phone)} or email ${link('mailto:' + KB.email, KB.email)} and we'll set it up.`, [['Menu', menu]]);
  }

  form.addEventListener('submit', e => {
    e.preventDefault();
    const v = input.value.trim(); if (!v) return;
    if (flow && flow.cur && !flow.cur.pick) {
      const r = flow.cur.check ? flow.cur.check(v) : true;
      if (r !== true) { err.textContent = r; input.setAttribute('aria-invalid', 'true'); return; }
      err.textContent = ''; input.removeAttribute('aria-invalid');
      say(esc(v), 'me'); input.value = ''; clearChips();
      flow.data[flow.cur.key] = v.slice(0, 600); next(); return;
    }
    if (flow && flow.cur && flow.cur.pick) { err.textContent = 'Please pick one of the options above.'; return; }
    say(esc(v), 'me'); input.value = ''; clearChips(); answer(v);
  });

  // ---- open / close
  let started = false;
  function open() {
    box.hidden = false; fab.setAttribute('aria-expanded', 'true');
    if (!started) { started = true; bot(`Hi! I can answer questions about ${esc(KB.name)}: prices, the Package Hub, hours, or set up a call with our team.`, MAIN()); }
    setTimeout(() => input.focus(), 50);
  }
  function close() { box.hidden = true; fab.setAttribute('aria-expanded', 'false'); fab.focus(); }
  fab.addEventListener('click', open);
  box.querySelector('.chat-x').addEventListener('click', close);
  box.addEventListener('keydown', e => { if (e.key === 'Escape') close(); });
  document.addEventListener('click', e => { const a = e.target.closest('a[href="#chat"],a[href="#open-chat"]'); if (a) { e.preventDefault(); open(); } });
  log.addEventListener('click', e => { const a = e.target.closest('a'); if (a && a.getAttribute('href').startsWith('#') && innerWidth < 521) close(); });
})();
