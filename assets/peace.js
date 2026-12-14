/* P.E.A.C.E. progress checklist: ticks are kept in this browser only (localStorage), nothing is sent anywhere.
   The full checklist (home page) and each week's own checklist share the same saved ticks. */
(function () {
  const boxes = document.querySelectorAll('[data-pc-progress]');
  if (!boxes.length) return;
  const KEY = 'peace-kemajuan';
  let saved = {};
  try { saved = JSON.parse(localStorage.getItem(KEY) || '{}') || {}; } catch (e) {}

  boxes.forEach(box => {
    const checks = Array.from(box.querySelectorAll('input[data-pc]'));
    const bar = box.querySelector('.pc-bar');
    const doneEl = box.querySelector('[data-pc-done]');
    const resetBtn = box.querySelector('[data-pc-reset]');

    function update() {
      const done = checks.filter(c => c.checked).length;
      if (bar) {
        bar.firstElementChild.style.width = (done / checks.length * 100) + '%';
        bar.setAttribute('aria-valuenow', String(done));
      }
      if (doneEl) doneEl.textContent = done;
      box.querySelectorAll('[data-pc-week]').forEach(el => {
        const mine = checks.filter(c => c.dataset.pc.startsWith('m' + el.dataset.pcWeek + '-'));
        el.textContent = mine.filter(c => c.checked).length + '/' + mine.length;
      });
    }
    function save() {
      checks.forEach(c => { if (c.checked) saved[c.dataset.pc] = 1; else delete saved[c.dataset.pc]; });
      try { localStorage.setItem(KEY, JSON.stringify(saved)); } catch (e) {}
    }
    checks.forEach(c => {
      c.checked = !!saved[c.dataset.pc];
      c.addEventListener('change', () => { save(); update(); });
    });
    if (resetBtn) resetBtn.addEventListener('click', () => {
      checks.forEach(c => { c.checked = false; });
      save(); update();
    });
    update();
  });
})();
