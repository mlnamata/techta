// Techta — mobilní menu a odeslání formulářů e-mailem
(function () {
  var btn = document.querySelector('.menu-btn');
  var nav = document.getElementById('menu');

  function setMenu(open) {
    if (!btn || !nav) return;
    nav.classList.toggle('open', open);
    btn.setAttribute('aria-expanded', open ? 'true' : 'false');
    btn.setAttribute('aria-label', open ? 'Zavřít menu' : 'Menu');
  }

  if (btn && nav) {
    btn.addEventListener('click', function () {
      setMenu(!nav.classList.contains('open'));
    });
    // Zavřít po kliknutí na odkaz (i kotvy na stejné stránce)
    nav.addEventListener('click', function (e) {
      if (e.target.closest('a')) setMenu(false);
    });
    // Zavřít klávesou Escape a vrátit fokus na tlačítko
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && nav.classList.contains('open')) { setMenu(false); btn.focus(); }
    });
    // Zavřít kliknutím mimo menu
    document.addEventListener('click', function (e) {
      if (nav.classList.contains('open') && !e.target.closest('header.site')) setMenu(false);
    });
    // Zavřít při přechodu na širší obrazovku (otočení tabletu)
    var mq = window.matchMedia('(min-width: 1081px)');
    var onChange = function (m) { if (m.matches) setMenu(false); };
    if (mq.addEventListener) mq.addEventListener('change', onChange);
    else if (mq.addListener) mq.addListener(onChange); // starší Safari
  }

  // Dokud nemáme backend, formulář připraví e-mail v poštovním klientovi návštěvníka.
  var forms = document.querySelectorAll('form[data-mailto]');
  Array.prototype.forEach.call(forms, function (form) {
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      if (form.reportValidity && !form.reportValidity()) return;
      var lines = [];
      Array.prototype.forEach.call(form.elements, function (field) {
        if (!field.name || !String(field.value).trim()) return;
        var label = field.closest('label');
        var text = label ? label.childNodes[0].textContent.trim() : field.name;
        lines.push(text + ': ' + field.value);
      });
      var subject = form.getAttribute('data-subject') || 'Poptávka z webu Techta';
      window.location.href = 'mailto:' + form.getAttribute('data-mailto') +
        '?subject=' + encodeURIComponent(subject) +
        '&body=' + encodeURIComponent(lines.join('\n'));
      var msg = form.querySelector('.form-msg');
      if (msg) msg.classList.add('show');
    });
  });
})();
