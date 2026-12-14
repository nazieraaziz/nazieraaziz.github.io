/* P.E.A.C.E. progress checklist: ticks are kept in this browser only (localStorage), nothing is sent anywhere. */
(function () {
  const box = document.querySelector('[data-pc-progress]');
  if (!box) return;
  const KEY = 'peace-kemajuan';
  const checks = Array.from(box.querySelectorAll('input[data-pc]'));
  const bar = box.querySelector('.pc-bar');
  let saved = {};
  try { saved = JSON.parse(localStorage.getItem(KEY) || '{}') || {}; } catch (e) {}

  function update() {
    const done = checks.filter(c => c.checked).length;
    bar.firstElementChild.style.width = (done / checks.length * 100) + '%';
    bar.setAttribute('aria-valuenow', String(done));
    box.querySelector('[data-pc-done]').textContent = done;
    box.querySelectorAll('[data-pc-week]').forEach(el => {
      const w = el.dataset.pcWeek;
      const mine = checks.filter(c => c.dataset.pc.startsWith('m' + w + '-'));
      el.textContent = mine.filter(c => c.checked).length + '/' + mine.length;
    });
  }
  function save() {
    const s = {};
    checks.forEach(c => { if (c.checked) s[c.dataset.pc] = 1; });
    try { localStorage.setItem(KEY, JSON.stringify(s)); } catch (e) {}
  }
  checks.forEach(c => {
    c.checked = !!saved[c.dataset.pc];
    c.addEventListener('change', () => { save(); update(); });
  });
  box.querySelector('[data-pc-reset]').addEventListener('click', () => {
    checks.forEach(c => { c.checked = false; });
    save(); update();
  });
  update();
})();
