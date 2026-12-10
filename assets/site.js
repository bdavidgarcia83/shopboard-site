/* ShopBoard site: language switch and waitlist form. */
(function () {
  var root = document.documentElement;

  function setLang(lang) {
    root.setAttribute('data-lang', lang);
    root.setAttribute('lang', lang);
    try { localStorage.setItem('sb-lang', lang); } catch (e) {}
    // Text that can't hold two spans (select options, the page title)
    document.querySelectorAll('[data-en]').forEach(function (el) {
      el.textContent = el.getAttribute('data-' + lang);
    });
    var t = document.querySelector('meta[name="title-' + lang + '"]');
    if (t) document.title = t.getAttribute('content');
  }

  document.querySelectorAll('.lang [data-set]').forEach(function (b) {
    b.addEventListener('click', function () { setLang(b.getAttribute('data-set')); });
  });
  setLang(root.getAttribute('data-lang') || 'en');

  // Waitlist form (only on the home page)
  var f = document.getElementById('wl');
  if (!f) return;
  var URL = 'https://njrkcbezrrtcidpejgsg.supabase.co/rest/v1/waitlist';
  var KEY = 'sb_publishable_gY8KQShsuKE8aNgqQhOMfA_on3kEKys';
  var btn = document.getElementById('wl-btn');
  var err = document.getElementById('wl-err');
  var msg = {
    en: { bad: 'Please enter a valid email address.', fail: 'Something went wrong. Please try again in a minute.', sending: 'Sending…', again: "You're already on the list. We'll be in touch." },
    es: { bad: 'Escribe un correo electrónico válido.', fail: 'Algo salió mal. Inténtalo de nuevo en un minuto.', sending: 'Enviando…', again: 'Ya estás en la lista. Te contactaremos.' }
  };
  function L() { return root.getAttribute('data-lang') === 'es' ? 'es' : 'en'; }
  function done(already) {
    f.style.display = 'none';
    document.getElementById('wl-done').style.display = 'flex';
    if (already) document.querySelectorAll('.wl-thanks').forEach(function (el) { el.style.display = 'none'; });
    if (already) document.querySelectorAll('.wl-again').forEach(function (el) { el.style.display = ''; });
  }
  f.addEventListener('submit', function (e) {
    e.preventDefault();
    err.textContent = '';
    var v = function (n) { var x = (f.elements[n].value || '').trim(); return x || null; };
    if (v('website')) return done(false);
    var email = v('email');
    if (!email || !/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email)) { err.textContent = msg[L()].bad; f.elements.email.focus(); return; }
    btn.disabled = true;
    var label = btn.innerHTML;
    btn.textContent = msg[L()].sending;
    fetch(URL, {
      method: 'POST',
      headers: { 'apikey': KEY, 'Content-Type': 'application/json', 'Prefer': 'return=minimal' },
      body: JSON.stringify({ name: v('name'), email: email, company: v('company'), crew_size: v('crew_size'), trade: v('trade') })
    }).then(function (r) {
      if (r.ok) return done(false);
      if (r.status === 409) return done(true);
      throw new Error(String(r.status));
    }).catch(function () {
      err.textContent = msg[L()].fail;
      btn.disabled = false;
      btn.innerHTML = label;
    });
  });
})();
