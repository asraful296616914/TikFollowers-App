(function () {
  function run() {
    try {
      var cands = document.querySelectorAll('input[type=text],input[type=url],input:not([type])');
      var inp = null;
      for (var i = 0; i < cands.length; i++) {
        var r = cands[i].getBoundingClientRect();
        if (r.width > 0 && r.height > 0) { inp = cands[i]; break; }
      }
      if (!inp) return;
      var form = inp.closest('form');
      var node = form && form.parentElement && form.parentElement !== document.body ? form.parentElement : (form || inp.parentElement);
      while (node && node !== document.body) {
        var p = node.parentElement;
        if (!p) break;
        for (var c = p.firstElementChild; c; c = c.nextElementSibling) {
          var t = c.tagName;
          if (c !== node && t !== 'SCRIPT' && t !== 'STYLE' && t !== 'LINK' && t !== 'META') {
            c.style.setProperty('display', 'none', 'important');
          }
        }
        node = p;
      }
      document.body.style.setProperty('padding-top', '16px', 'important');
      window.scrollTo(0, 0);
    } catch (e) {}
  }
  run();
  setTimeout(run, 1200);
  setTimeout(run, 3500);
})();
