// Techta — mobilní menu a odeslání formulářů e-mailem
(function () {
  var btn = document.querySelector('.menu-btn');
  var nav = document.getElementById('menu');
  if (btn && nav) {
    btn.addEventListener('click', function () {
      var open = nav.classList.toggle('open');
      btn.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
  }

  // Dokud nemáme backend, formulář připraví e-mail v poštovním klientovi návštěvníka.
  document.querySelectorAll('form[data-mailto]').forEach(function (form) {
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      if (!form.reportValidity()) return;
      var data = new FormData(form);
      var lines = [];
      data.forEach(function (value, key) {
        var field = form.querySelector('[name="' + key + '"]');
        var label = field && field.closest('label') ? field.closest('label').childNodes[0].textContent.trim() : key;
        if (String(value).trim()) lines.push(label + ': ' + value);
      });
      var subject = form.getAttribute('data-subject') || 'Poptávka z webu Techta';
      var href = 'mailto:' + form.getAttribute('data-mailto') +
        '?subject=' + encodeURIComponent(subject) +
        '&body=' + encodeURIComponent(lines.join('\n'));
      window.location.href = href;
      var msg = form.querySelector('.form-msg');
      if (msg) msg.classList.add('show');
    });
  });
})();
