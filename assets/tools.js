// Outfit color matcher and style quiz (everything runs in the browser).
(function () {
  var cw = document.querySelector('[data-colors]');
  if (cw) {
    cw.querySelectorAll('[data-c]').forEach(function (b) {
      b.addEventListener('click', function () {
        cw.querySelectorAll('[data-c]').forEach(function (x) { x.classList.toggle('on', x === b); });
        cw.querySelectorAll('[data-pane]').forEach(function (p) { p.hidden = p.dataset.pane !== b.dataset.c; });
      });
    });
  }
  var qz = document.querySelector('[data-quiz]');
  if (qz) {
    var QD = JSON.parse(qz.querySelector('.quiz-data').textContent), qo = qz.querySelector('[data-out]'), rs = qz.querySelector('[data-reset]');
    var qe = function (s) { var x = document.createElement('div'); x.textContent = s; return x.innerHTML; };
    qz.querySelector('[data-go]').addEventListener('click', function () {
      var tally = {}, order = [];
      qz.querySelectorAll('input[type=radio]:checked').forEach(function (r) {
        if (!(r.value in tally)) { tally[r.value] = 0; order.push(r.value); }
        tally[r.value]++;
      });
      if (!order.length) { var f = qz.querySelector('.chk-q'); if (f) f.scrollIntoView({ behavior: 'smooth', block: 'center' }); return; }
      var best = order.reduce(function (a, b) { return tally[b] > tally[a] ? b : a; });
      var r = QD.res[best];
      qo.hidden = false;
      qo.innerHTML = '<div class="qres">' + (r.img ? '<img src="/assets/img/' + r.img + '.webp" alt="" width="120" height="120">' : '') +
        '<div><div>' + qe(QD.result) + '</div><div class="lvl">' + qe(r.h) + '</div><p>' + qe(r.p) + '</p>' +
        '<a class="btn btn-primary" href="' + r.u + '">' + qe(QD.read) + ' →</a></div></div>';
      if (rs) rs.hidden = false;
      qo.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
    });
    if (rs) rs.addEventListener('click', function () {
      qz.querySelectorAll('input[type=radio]').forEach(function (r) { r.checked = false; });
      qo.hidden = true; rs.hidden = true; qz.scrollIntoView({ behavior: 'smooth' });
    });
  }
})();
