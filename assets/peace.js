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

/* Parent self-check (Refleksi page): ratings kept in this browser only. */
(function () {
  const box = document.querySelector('[data-pc-diri]');
  if (!box) return;
  const KEY = 'peace-semak-diri';
  const sels = Array.from(box.querySelectorAll('select[data-pc-skor]'));
  const out = box.querySelector('[data-pc-diri-ringkasan]');
  let saved = {};
  try { saved = JSON.parse(localStorage.getItem(KEY) || '{}') || {}; } catch (e) {}
  const en = () => document.documentElement.dataset.lang === 'en';
  function summary() {
    const avg = end => {
      const v = sels.filter(s => s.dataset.pcSkor.endsWith(end) && s.value).map(s => +s.value);
      return v.length ? (v.reduce((a, b) => a + b, 0) / v.length).toFixed(1) : null;
    };
    const a = avg('-awal'), b = avg('-akhir');
    if (!a && !b) { out.textContent = ''; return; }
    out.textContent = en()
      ? 'Average: start ' + (a || '–') + (b ? ', after 4 weeks ' + b : '') + ' (out of 5).'
      : 'Purata: awal ' + (a || '–') + (b ? ', selepas 4 minggu ' + b : '') + ' (daripada 5).';
  }
  sels.forEach(s => {
    if (saved[s.dataset.pcSkor]) s.value = saved[s.dataset.pcSkor];
    s.addEventListener('change', () => {
      if (s.value) saved[s.dataset.pcSkor] = s.value; else delete saved[s.dataset.pcSkor];
      try { localStorage.setItem(KEY, JSON.stringify(saved)); } catch (e) {}
      summary();
    });
  });
  document.addEventListener('langchange', summary);
  summary();
})();
