/* Shared script for every page of nazieraaziz.com. Each part only runs on the page that has its elements. */

/* Old single-page links (nazieraaziz.com/#kedai, shared #aktiviti-... or #soalan-... links) now live on their own pages. */
(function () {
  if (document.documentElement.dataset.page !== 'utama') return;
  const id = decodeURIComponent(location.hash.slice(1));
  if (!id) return;
  const pages = { about: '/tentang/', research: '/kajian/', education: '/tentang/#pendidikan', aktiviti: '/aktiviti/', kedai: '/kedai/', soaljawab: '/soal-jawab/', contact: '/kerjasama/' };
  if (pages[id]) location.replace(pages[id]);
  else if (id.startsWith('aktiviti-')) location.replace('/aktiviti/' + location.hash);
  else if (id.startsWith('soalan-')) location.replace('/soal-jawab/' + location.hash);
})();

(function () {
  const root = document.documentElement;
  function setLang(l) {
    root.dataset.lang = l; root.lang = l;
    document.querySelectorAll('.lang button').forEach(b => b.setAttribute('aria-pressed', String(b.dataset.set === l)));
    try { localStorage.setItem('lang', l); } catch (e) {}
    const t = root.dataset['title' + (l === 'en' ? 'En' : 'Ms')]; if (t) document.title = t;
    document.dispatchEvent(new CustomEvent('langchange'));
  }
  let saved = null;
  try { saved = localStorage.getItem('lang'); } catch (e) {}
  setLang(saved === 'en' ? 'en' : 'ms');
  document.querySelectorAll('.lang button').forEach(b => b.addEventListener('click', () => setLang(b.dataset.set)));
})();

/* Aktiviti Terkini: reads data/aktiviti.json (written by Pages CMS) and renders newest first. */
(function () {
  const list = document.getElementById('posts');
  if (!list) return;
  const moreBtn = document.getElementById('posts-more');
  const PAGE = 6;
  let posts = [], shown = PAGE;

  const lang = () => document.documentElement.dataset.lang === 'en' ? 'en' : 'ms';
  const pick = (p, k) => (lang() === 'en' && p[k + '_en'] && String(p[k + '_en']).trim()) ? p[k + '_en'] : (p[k] || '');
  const toDate = v => { const m = /^(\d{4})-(\d{2})-(\d{2})/.exec(String(v || '')); return m ? new Date(+m[1], m[2] - 1, +m[3]) : null; };
  // Optional gambar_en: pictures for the English view (e.g. an English poster); falls back to gambar.
  const list_ = v => (Array.isArray(v) ? v : (v ? [v] : [])).filter(x => typeof x === 'string' && x.trim());
  const imgs = p => (lang() === 'en' && list_(p.gambar_en).length) ? list_(p.gambar_en) : list_(p.gambar);
  const el = (tag, cls, text) => { const e = document.createElement(tag); if (cls) e.className = cls; if (text != null) e.textContent = text; return e; };

  function img(src, alt, eager) {
    const i = el('img'); i.src = src; i.alt = alt; i.decoding = 'async'; if (!eager) i.loading = 'lazy'; return i;
  }

  // Each post gets a stable anchor (/aktiviti/#aktiviti-<tarikh>-<tajuk>) so a shared link opens that post.
  const slug = p => 'aktiviti-' + (String(p.tarikh || '').slice(0, 10) + '-' + String(p.tajuk || ''))
    .normalize('NFKD').replace(/[̀-ͯ]/g, '').toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-+|-+$/g, '').slice(0, 80);
  const SITE = 'https://nazieraaziz.com/aktiviti/';
  const ICONS = {
    whatsapp: '<path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2Zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2Zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.2-.4.7-1.4.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.5 4c1.7.7 2.3.8 3.2.6.5-.1 1.5-.6 1.7-1.2.2-.6.2-1.1.1-1.2l-.5-.3Z"/>',
    facebook: '<path d="M22 12a10 10 0 1 0-11.6 9.9v-7H7.9V12h2.5V9.8c0-2.5 1.5-3.9 3.8-3.9 1.1 0 2.2.2 2.2.2v2.5h-1.3c-1.2 0-1.6.8-1.6 1.6V12h2.8l-.4 2.9h-2.3v7A10 10 0 0 0 22 12Z"/>',
    threads: '<path d="M16.7 11.1a7 7 0 0 0-.3-.1c-.2-3-1.8-4.7-4.6-4.7-1.7 0-3.1.7-3.9 2l1.5 1c.6-.9 1.6-1.1 2.4-1.1 1 0 1.7.3 2.2.9.3.4.6 1 .7 1.7a12 12 0 0 0-2.7-.1c-2.7.2-4.4 1.7-4.3 3.9.1 1.1.6 2 1.5 2.6.8.5 1.8.8 2.9.7 1.4-.1 2.5-.6 3.3-1.6.6-.7.9-1.7 1.1-2.9.7.4 1.100 1 1.4 1.6.5 1.1.5 2.8-.9 4.2-1.2 1.2-2.7 1.7-4.9 1.800-2.5 0-4.3-.8-5.5-2.3-1.1-1.4-1.7-3.4-1.7-6s.6-4.6 1.7-6c1.2-1.5 3-2.3 5.5-2.300s4.4.8 5.6 2.3c.6.7 1 1.7 1.3 2.8l1.8-.5c-.4-1.4-.9-2.6-1.7-3.6C17.6 2.1 15.2 1 12 1 8.9 1 6.5 2 4.9 4 3.500 5.8 2.8 8.3 2.8 11.4s.7 5.6 2.1 7.4C6.5 20.8 8.9 21.8 12 21.8c2.8 0 4.7-.7 6.3-2.3 2.1-2.1 2-4.7 1.3-6.3a5 5 0 0 0-2.9-2.1Zm-4.8 4.5c-1.1.1-2.3-.4-2.4-1.5 0-.8.6-1.7 2.5-1.8h.6c.7 0 1.3.1 1.9.2-.2 2.7-1.5 3-2.6 3.1Z"/>',
    x: '<path d="M17.8 2.5h3.1l-6.8 7.7 8 10.6h-6.2l-4.9-6.4-5.6 6.4H2.3l7.2-8.3L1.8 2.5h6.4l4.4 5.9 5.2-5.9Zm-1.1 16.5h1.7L7.4 4.3H5.6L16.7 19Z"/>',
    telegram: '<path d="M21.9 4.3 18.8 19c-.2 1-.8 1.3-1.7.8l-4.6-3.4-2.2 2.100c-.3.3-.5.5-1 .5l.3-4.7 8.6-7.8c.4-.3-.1-.5-.6-.2L7 13l-4.6-1.4c-1-.3-1-1 .2-1.5l17.9-6.9c.8-.3 1.6.2 1.4 1.1Z"/>',
    linkedin: '<path d="M20.4 2H3.6A1.6 1.6 0 0 0 2 3.6v16.8A1.6 1.6 0 0 0 3.6 22h16.8a1.6 1.6 0 0 0 1.6-1.6V3.6A1.6 1.6 0 0 0 20.4 2ZM8 19H5V9.5h3V19ZM6.5 8.2a1.7 1.7 0 1 1 0-3.5 1.7 1.7 0 0 1 0 3.500ZM19 19h-3v-4.6c0-1.1 0-2.5-1.5-2.5S12.7 13 12.7 14.3V19h-3V9.5h2.8v1.3c.4-.8 1.4-1.5 2.9-1.5 3 0 3.6 2 3.6 4.6V19Z"/>',
    link: '<path d="M10.6 13.4a1 1 0 0 1 0-1.4l3.5-3.5a1 1 0 1 1 1.4 1.4L12 13.4a1 1 0 0 1-1.4 0Zm-2.1 6.4a4.6 4.6 0 0 1-3.3-7.9l2.1-2.1a1 1 0 0 1 1.4 1.4l-2.1 2.1a2.6 2.6 0 0 0 3.7 3.7l2.1-2.1a1 1 0 0 1 1.4 1.4l-2.1 2.1a4.6 4.6 0 0 1-3.2 1.4Zm7.4-6.7a1 1 0 0 1-.7-1.7l2.1-2.1a2.6 2.6 0 0 0-3.7-3.7l-2.1 2.1a1 1 0 0 1-1.4-1.4l2.1-2.1a4.6 4.6 0 0 1 6.5 6.5l-2.1 2.1a1 1 0 0 1-.7.3Z"/>',
    share: '<path d="M18 16a3 3 0 0 0-2.4 1.2l-6.7-3.4a3 3 0 0 0 0-1.6l6.7-3.4A3 3 0 1 0 15 7l-6.7 3.4a3 3 0 1 0 0 3.3L15 17a3 3 0 1 0 3-1Z"/>'
  };
  const icon = k => '<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false">' + ICONS[k] + '</svg>';

  function shareBox(p, title) {
    const url = SITE + '#' + slug(p);
    const msg = title + ' | Naziera Aziz';
    const u = encodeURIComponent(url), t = encodeURIComponent(msg), tu = encodeURIComponent(msg + '\n' + url);
    const en = lang() === 'en';
    const box = el('div', 'share');
    box.append(el('span', 'share-label', en ? 'Share this activity' : 'Kongsi aktiviti ini'));
    const row = el('div', 'share-row');
    const link = (k, label, href) => {
      const a = el('a'); a.href = href; a.target = '_blank'; a.rel = 'noopener';
      a.innerHTML = icon(k); a.append(label);
      a.setAttribute('aria-label', (en ? 'Share on ' : 'Kongsi di ') + label);
      row.append(a);
    };
    if (navigator.share) {
      const b = el('button'); b.type = 'button'; b.innerHTML = icon('share'); b.append(en ? 'Share…' : 'Kongsi…');
      b.addEventListener('click', () => navigator.share({ title: msg, text: msg, url }).catch(() => {}));
      row.append(b);
    }
    link('whatsapp', 'WhatsApp', 'https://wa.me/?text=' + tu);
    link('facebook', 'Facebook', 'https://www.facebook.com/sharer/sharer.php?u=' + u);
    link('threads', 'Threads', 'https://www.threads.net/intent/post?text=' + tu);
    link('x', 'X', 'https://x.com/intent/post?text=' + t + '&url=' + u);
    link('telegram', 'Telegram', 'https://t.me/share/url?url=' + u + '&text=' + t);
    link('linkedin', 'LinkedIn', 'https://www.linkedin.com/sharing/share-offsite/?url=' + u);
    const copy = el('button'); copy.type = 'button';
    const copyLabel = en ? 'Copy link' : 'Salin pautan';
    copy.innerHTML = icon('link'); copy.append(copyLabel);
    copy.addEventListener('click', () => {
      const done = () => { copy.lastChild.textContent = en ? 'Copied!' : 'Disalin!'; setTimeout(() => { copy.lastChild.textContent = copyLabel; }, 2000); };
      if (navigator.clipboard) navigator.clipboard.writeText(url).then(done, () => window.prompt(copyLabel, url));
      else window.prompt(copyLabel, url);
    });
    row.append(copy);
    box.append(row);
    return box;
  }

  // Open the post named in the URL hash (e.g. from a shared link), loading more pages if needed.
  function focusHash() {
    const id = decodeURIComponent(location.hash.slice(1));
    if (!id.startsWith('aktiviti-')) return;
    const i = posts.findIndex(p => slug(p) === id);
    if (i < 0) return;
    if (i >= shown) { shown = Math.ceil((i + 1) / PAGE) * PAGE; render(); }
    const card = document.getElementById(id);
    if (!card) return;
    list.querySelectorAll('.is-target').forEach(c => c.classList.remove('is-target'));
    card.classList.add('is-target');
    card.scrollIntoView({ block: 'start' });
  }
  window.addEventListener('hashchange', focusHash);

  function render() {
    list.replaceChildren();
    const fmt = new Intl.DateTimeFormat(lang() === 'en' ? 'en-GB' : 'ms-MY', { day: 'numeric', month: 'long', year: 'numeric' });
    posts.slice(0, shown).forEach((p, idx) => {
      const title = pick(p, 'tajuk'), pics = imgs(p), d = toDate(p.tarikh);
      const card = el('article', 'post');
      card.id = slug(p);
      if (pics.length) {
        const cover = el('button', 'cover'); cover.type = 'button';
        cover.setAttribute('aria-label', (lang() === 'en' ? 'View photos: ' : 'Lihat gambar: ') + title);
        cover.style.setProperty('--bg', 'url("' + encodeURI(pics[0]) + '")');
        cover.append(img(pics[0], title, idx < 2));
        if (pics.length > 1) cover.append(el('span', 'count', '1 / ' + pics.length));
        cover.addEventListener('click', () => openViewer(pics, 0, title));
        card.append(cover);
      }
      const body = el('div', 'body');
      if (d) { const t = el('time', null, fmt.format(d)); t.dateTime = String(p.tarikh).slice(0, 10); body.append(t); }
      body.append(el('h3', null, title));
      const text = String(pick(p, 'cerita')).trim();
      if (text) {
        const box = el('div', 'text');
        text.split(/\n\s*\n/).forEach(par => {
          // Turn web addresses in the story into links.
          const para = el('p');
          par.trim().split(/(https?:\/\/[^\s<>"]+[^\s<>".,;:!?)])/).forEach((part, j) => {
            if (j % 2) { const a = el('a', null, part); a.href = part; a.target = '_blank'; a.rel = 'noopener'; para.append(a); }
            else if (part) para.append(part);
          });
          box.append(para);
        });
        body.append(box);
      }
      if (pics.length > 1) {
        const strip = el('div', 'thumbs');
        pics.slice(1).forEach((src, i) => {
          const b = el('button'); b.type = 'button';
          b.setAttribute('aria-label', (lang() === 'en' ? 'Photo ' : 'Gambar ') + (i + 2));
          b.append(img(src, '', false));
          b.addEventListener('click', () => openViewer(pics, i + 1, title));
          strip.append(b);
        });
        body.append(strip);
      }
      body.append(shareBox(p, title));
      card.append(body);
      list.append(card);
    });
    moreBtn.hidden = posts.length <= shown;
  }

  // Photo viewer
  const viewer = document.getElementById('viewer'), vImg = document.getElementById('viewer-img'), vPos = document.getElementById('viewer-pos');
  let vPics = [], vIdx = 0, vTitle = '';
  function show(i) {
    vIdx = (i + vPics.length) % vPics.length;
    vImg.src = vPics[vIdx]; vImg.alt = vTitle;
    vPos.textContent = vPics.length > 1 ? (vIdx + 1) + ' / ' + vPics.length : '';
    document.getElementById('viewer-prev').hidden = document.getElementById('viewer-next').hidden = vPics.length < 2;
  }
  function openViewer(pics, i, title) {
    vPics = pics; vTitle = title; show(i);
    if (typeof viewer.showModal === 'function') viewer.showModal(); else window.open(pics[i], '_blank', 'noopener');
  }
  document.getElementById('viewer-close').addEventListener('click', () => viewer.close());
  document.getElementById('viewer-prev').addEventListener('click', () => show(vIdx - 1));
  document.getElementById('viewer-next').addEventListener('click', () => show(vIdx + 1));
  viewer.addEventListener('click', e => { if (e.target === viewer || e.target.classList.contains('stage-img')) viewer.close(); });
  viewer.addEventListener('keydown', e => { if (e.key === 'ArrowLeft') show(vIdx - 1); if (e.key === 'ArrowRight') show(vIdx + 1); });

  moreBtn.addEventListener('click', () => { shown += PAGE; render(); });
  document.addEventListener('langchange', () => { if (posts.length) render(); });

  fetch('/data/aktiviti.json', { cache: 'no-cache' })
    .then(r => r.ok ? r.json() : [])
    .then(data => {
      posts = (Array.isArray(data) ? data : []).filter(p => p && (p.tajuk || imgs(p).length));
      posts.sort((a, b) => String(b.tarikh || '').localeCompare(String(a.tarikh || '')));
      document.getElementById('posts-empty').hidden = posts.length > 0;
      if (!posts.length) return;
      render();
      focusHash();
    })
    .catch(() => {});
})();

/* Kedai: reads data/kedai.json, which a GitHub Action (.github/workflows/kedai-etsy.yml) refreshes from the Etsy shop RSS feed. */
(function () {
  const list = document.getElementById('products');
  if (!list) return;
  const moreBtn = document.getElementById('products-more');
  const PAGE = 6;
  let items = [], shown = PAGE;
  const OK_LINK = /^https:\/\/www\.etsy\.com\/listing\/\d+/;
  const OK_IMG = /^https:\/\/i\.etsystatic\.com\//;
  const el = (tag, cls, text) => { const e = document.createElement(tag); if (cls) e.className = cls; if (text != null) e.textContent = text; return e; };
  const both = (cls, ms, en) => { const w = el('span', cls); w.append(el('span', 'ms', ms), el('span', 'en', en)); return w; };

  function card(p) {
    // Etsy titles are keyword lists: the first part is the product name, the next few describe it.
    const parts = String(p.tajuk).split(/\s*,\s*/).filter(Boolean);
    const li = el('li', 'product');
    const a = el('a'); a.href = p.pautan; a.rel = 'noopener';
    const pic = el('span', 'pic');
    if (p.gambar && OK_IMG.test(p.gambar)) {
      const i = el('img'); i.src = p.gambar; i.alt = parts[0] || ''; i.loading = 'lazy'; i.decoding = 'async'; pic.append(i);
    }
    const info = el('span', 'info');
    info.append(el('h3', null, parts[0] || p.tajuk));
    if (parts.length > 1) info.append(el('span', 'desc', parts.slice(1, 4).join(' · ')));
    info.append(both('go', 'Lihat di Etsy ↗', 'View on Etsy ↗'));
    a.append(pic, info); li.append(a);
    return li;
  }

  function render() {
    list.replaceChildren(...items.slice(0, shown).map(card));
    list.hidden = !items.length;
    moreBtn.hidden = items.length <= shown;
  }

  moreBtn.addEventListener('click', () => { shown += PAGE; render(); });
  fetch('/data/kedai.json', { cache: 'no-cache' })
    .then(r => r.ok ? r.json() : [])
    .then(d => {
      items = (Array.isArray(d) ? d : []).filter(p => p && p.tajuk && OK_LINK.test(String(p.pautan || '')))
        .sort((x, y) => String(y.tarikh || '').localeCompare(String(x.tarikh || '')));
      render();
    })
    .catch(() => {});
})();

/* Soal Jawab: shows answered questions from data/soaljawab.json (edited in Pages CMS) and
   e-mails new questions to Naziera through FormSubmit. Nothing a visitor sends is published automatically. */
(function () {
  if (!document.getElementById('qa-list')) return;
  const ASK_TO = 'https://formsubmit.co/ajax/nazieraaziz92@gmail.com';
  const list = document.getElementById('qa-list'), moreBtn = document.getElementById('qa-more'), empty = document.getElementById('qa-empty');
  const PAGE = 8;
  let items = [], shown = PAGE;
  const lang = () => document.documentElement.dataset.lang === 'en' ? 'en' : 'ms';
  const pick = (p, k) => (lang() === 'en' && p[k + '_en'] && String(p[k + '_en']).trim()) ? p[k + '_en'] : (p[k] || '');
  const el = (tag, cls, text) => { const e = document.createElement(tag); if (cls) e.className = cls; if (text != null) e.textContent = text; return e; };
  const toDate = v => { const m = /^(\d{4})-(\d{2})-(\d{2})/.exec(String(v || '')); return m ? new Date(+m[1], m[2] - 1, +m[3]) : null; };
  const slug = p => 'soalan-' + (String(p.tarikh || '').slice(0, 10) + '-' + String(p.soalan || '').slice(0, 60))
    .normalize('NFKD').replace(/[̀-ͯ]/g, '').toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-+|-+$/g, '').slice(0, 80);

  function paras(text) {
    const box = document.createDocumentFragment();
    String(text).trim().split(/\n\s*\n/).forEach(par => {
      const p = el('p');
      par.trim().split(/(https?:\/\/[^\s<>"]+[^\s<>".,;:!?)])/).forEach((part, j) => {
        if (j % 2) { const a = el('a', null, part); a.href = part; a.target = '_blank'; a.rel = 'noopener'; p.append(a); }
        else if (part) p.append(part);
      });
      box.append(p);
    });
    return box;
  }

  function render() {
    const en = lang() === 'en';
    const fmt = new Intl.DateTimeFormat(en ? 'en-GB' : 'ms-MY', { day: 'numeric', month: 'long', year: 'numeric' });
    list.replaceChildren(...items.slice(0, shown).map(p => {
      const d = el('details', 'qa'); d.id = slug(p);
      const s = el('summary');
      s.append(el('span', 'q', en ? 'Q' : 'S'), el('span', null, pick(p, 'soalan')), el('span', 'tog'));
      s.firstChild.setAttribute('aria-hidden', 'true'); s.lastChild.setAttribute('aria-hidden', 'true');
      const ans = el('div', 'ans');
      // Optional screenshot of the original question (names must already be covered before upload).
      const shot = String(p.tangkapan || '').trim();
      if (shot) {
        const fig = el('figure', 'shot');
        const a = el('a'); a.href = shot; a.target = '_blank'; a.rel = 'noopener';
        const img = el('img'); img.src = shot; img.loading = 'lazy'; img.decoding = 'async';
        img.alt = en ? 'Screenshot of the original question (name hidden)' : 'Tangkapan skrin soalan asal (nama disembunyikan)';
        a.append(img); fig.append(a);
        fig.append(el('figcaption', null, en ? 'Original question' + (p.sumber ? ' on ' + p.sumber : '') + ', name hidden' : 'Soalan asal' + (p.sumber ? ' di ' + p.sumber : '') + ', nama disembunyikan'));
        ans.append(fig);
      }
      ans.append(el('span', 'by', en ? 'Naziera answers' : 'Jawapan Naziera'), paras(pick(p, 'jawapan')));
      const meta = el('div', 'meta');
      const dt = toDate(p.tarikh); if (dt) meta.append(el('span', null, fmt.format(dt)));
      if (p.sumber && !shot) meta.append(el('span', null, (en ? 'Asked on ' : 'Ditanya di ') + p.sumber));
      const copy = el('button'); copy.type = 'button';
      const label = en ? 'Copy link to this question' : 'Salin pautan soalan ini';
      copy.textContent = label;
      copy.addEventListener('click', () => {
        const url = 'https://nazieraaziz.com/soal-jawab/#' + d.id;
        const done = () => { copy.textContent = en ? 'Copied!' : 'Disalin!'; setTimeout(() => { copy.textContent = label; }, 2000); };
        if (navigator.clipboard) navigator.clipboard.writeText(url).then(done, () => window.prompt(label, url)); else window.prompt(label, url);
      });
      meta.append(copy); ans.append(meta);
      d.append(s, ans);
      return d;
    }));
    list.hidden = !items.length; empty.hidden = !!items.length;
    moreBtn.hidden = items.length <= shown;
  }

  function focusHash() {
    const id = decodeURIComponent(location.hash.slice(1));
    if (!id.startsWith('soalan-')) return;
    const i = items.findIndex(p => slug(p) === id);
    if (i < 0) return;
    if (i >= shown) { shown = Math.ceil((i + 1) / PAGE) * PAGE; render(); }
    const d = document.getElementById(id); if (!d) return;
    list.querySelectorAll('.is-target').forEach(x => x.classList.remove('is-target'));
    d.open = true; d.classList.add('is-target'); d.scrollIntoView({ block: 'start' });
  }
  window.addEventListener('hashchange', focusHash);
  moreBtn.addEventListener('click', () => { shown += PAGE; render(); });
  document.addEventListener('langchange', () => { const open = [...list.querySelectorAll('details[open]')].map(x => x.id); render(); open.forEach(id => { const x = document.getElementById(id); if (x) x.open = true; }); });

  fetch('/data/soaljawab.json', { cache: 'no-cache' })
    .then(r => r.ok ? r.json() : [])
    .then(data => {
      // Only questions with an answer, and not switched off with "Paparkan".
      items = (Array.isArray(data) ? data : []).filter(p => p && p.paparkan !== false && String(p.soalan || '').trim() && String(p.jawapan || '').trim());
      items.sort((a, b) => String(b.tarikh || '').localeCompare(String(a.tarikh || '')));
      render(); focusHash();
    })
    .catch(() => {});

  // Question form
  const form = document.getElementById('ask'), send = document.getElementById('ask-send'), status = document.getElementById('ask-status'), q = document.getElementById('ask-q');
  function say(kind, ms, en, mail) {
    status.className = 'status ' + kind; status.replaceChildren();
    const t = lang() === 'en' ? en : ms;
    status.append(t);
    if (mail) {
      const a = el('a', null, 'nazieraaziz92@gmail.com');
      a.href = 'mailto:nazieraaziz92@gmail.com?subject=' + encodeURIComponent('Soalan untuk Naziera') + '&body=' + encodeURIComponent(q.value);
      status.append(' ', a, '.');
    }
    status.hidden = false;
  }
  form.addEventListener('submit', e => {
    e.preventDefault();
    if (form.elements._honey.value) return;
    if (!q.value.trim()) { say('err', 'Sila tulis soalan anda dahulu.', 'Please write your question first.'); q.focus(); return; }
    const em = form.elements.email;
    if (em.value && !em.checkValidity()) { say('err', 'Alamat e-mel itu nampaknya tidak lengkap.', 'That email address looks incomplete.'); em.focus(); return; }
    send.disabled = true; status.hidden = true;
    const body = {
      _subject: 'Soalan baharu dari nazieraaziz.com',
      _template: 'box',
      Soalan: q.value.trim(),
      Nama: form.elements.nama.value.trim() || '(tiada)',
      Bahasa: lang() === 'en' ? 'English' : 'Bahasa Melayu',
      Nota: 'Untuk menjawab secara awam: buka Pages CMS > Soal Jawab, tambah soalan ini bersama jawapan anda.'
    };
    if (em.value.trim()) body.email = em.value.trim(); // FormSubmit uses this as the reply-to address
    fetch(ASK_TO, { method: 'POST', headers: { 'Content-Type': 'application/json', 'Accept': 'application/json' }, body: JSON.stringify(body) })
      .then(r => r.json().catch(() => ({})).then(j => ({ ok: r.ok, j })))
      .then(({ ok, j }) => {
        if (ok && String(j.success) === 'true') {
          form.reset();
          say('ok', 'Terima kasih! Soalan anda telah dihantar kepada Naziera. Jika dijawab, ia akan dipaparkan di bahagian ini.', 'Thank you! Your question has been sent to Naziera. If answered, it will appear in this section.');
        } else throw new Error('send failed');
      })
      .catch(() => say('err', 'Maaf, soalan tidak dapat dihantar sekarang. Anda boleh cuba lagi atau e-mel terus ke', 'Sorry, the question could not be sent right now. You can try again or email', true))
      .finally(() => { send.disabled = false; });
  });
})();

/* Utama and Advokasi: a short list of the newest posts from data/aktiviti.json, each linking to the post on /aktiviti/. */
(function () {
  const lists = document.querySelectorAll('[data-latest]');
  if (!lists.length) return;
  const lang = () => document.documentElement.dataset.lang === 'en' ? 'en' : 'ms';
  const pick = (p, k) => (lang() === 'en' && p[k + '_en'] && String(p[k + '_en']).trim()) ? p[k + '_en'] : (p[k] || '');
  const slug = p => 'aktiviti-' + (String(p.tarikh || '').slice(0, 10) + '-' + String(p.tajuk || ''))
    .normalize('NFKD').replace(/[\u0300-\u036f]/g, '').toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-+|-+$/g, '').slice(0, 80);
  let posts = [];
  function render() {
    const fmt = new Intl.DateTimeFormat(lang() === 'en' ? 'en-GB' : 'ms-MY', { day: 'numeric', month: 'short', year: 'numeric' });
    lists.forEach(list => {
      list.replaceChildren(...posts.slice(0, +list.dataset.latest || 3).map(p => {
        const li = document.createElement('li'), a = document.createElement('a'), t = document.createElement('time'), s = document.createElement('span');
        a.href = '/aktiviti/#' + slug(p);
        const m = /^(\d{4})-(\d{2})-(\d{2})/.exec(String(p.tarikh || ''));
        if (m) { t.dateTime = m[0]; t.textContent = fmt.format(new Date(+m[1], m[2] - 1, +m[3])); }
        s.textContent = pick(p, 'tajuk');
        a.append(t, s); li.append(a); return li;
      }));
    });
  }
  document.addEventListener('langchange', () => { if (posts.length) render(); });
  fetch('/data/aktiviti.json', { cache: 'no-cache' })
    .then(r => r.ok ? r.json() : [])
    .then(d => {
      posts = (Array.isArray(d) ? d : []).filter(p => p && p.tajuk)
        .sort((a, b) => String(b.tarikh || '').localeCompare(String(a.tarikh || '')));
      if (posts.length) render();
    })
    .catch(() => {});
})();

/* Phone and tablet menu: the "Menu" button opens a full-screen list under the header. */
(function () {
  const btn = document.querySelector('.menu-btn'), drawer = document.getElementById('drawer'), head = document.querySelector('.site-head');
  if (!btn || !drawer || !head) return;
  const setOpen = open => {
    if (open) document.documentElement.style.setProperty('--head-h', Math.round(head.getBoundingClientRect().bottom) + 'px');
    drawer.hidden = !open; btn.setAttribute('aria-expanded', String(open)); document.body.classList.toggle('menu-open', open);
  };
  btn.addEventListener('click', () => setOpen(drawer.hidden));
  drawer.addEventListener('click', e => { if (e.target.closest('a')) setOpen(false); });
  document.addEventListener('keydown', e => { if (e.key === 'Escape' && !drawer.hidden) { setOpen(false); btn.focus(); } });
  window.addEventListener('resize', () => { if (!drawer.hidden && window.innerWidth > 1290) setOpen(false); });
})();

/* Utama: "Penulisan & aktiviti terpilih" adds the newest posts that have a picture (data/aktiviti.json) after the fixed article card. */
(function () {
  const list = document.querySelector('[data-pilihan]');
  if (!list) return;
  const n = +list.dataset.pilihan || 2;
  const skip = (list.dataset.skip || '').split(',').filter(Boolean);
  const lang = () => document.documentElement.dataset.lang === 'en' ? 'en' : 'ms';
  const pick = (p, k) => (lang() === 'en' && p[k + '_en'] && String(p[k + '_en']).trim()) ? p[k + '_en'] : (p[k] || '');
  // Optional gambar_en: pictures for the English view (e.g. an English poster); falls back to gambar.
  const list_ = v => (Array.isArray(v) ? v : (v ? [v] : [])).filter(x => typeof x === 'string' && x.trim());
  const imgs = p => (lang() === 'en' && list_(p.gambar_en).length) ? list_(p.gambar_en) : list_(p.gambar);
  const slug = p => 'aktiviti-' + (String(p.tarikh || '').slice(0, 10) + '-' + String(p.tajuk || ''))
    .normalize('NFKD').replace(/[̀-ͯ]/g, '').toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-+|-+$/g, '').slice(0, 80);
  let posts = [], made = [];
  function render() {
    made.forEach(li => li.remove());
    const fmt = new Intl.DateTimeFormat(lang() === 'en' ? 'en-GB' : 'ms-MY', { day: 'numeric', month: 'long', year: 'numeric' });
    made = posts.slice(0, n).map(p => {
      const li = document.createElement('li'), a = document.createElement('a'), th = document.createElement('div'), im = document.createElement('img');
      const tag = document.createElement('span'), h = document.createElement('h3'), t = document.createElement('time');
      li.className = 'h-post'; a.href = '/aktiviti/#' + slug(p); th.className = 'thumb';
      im.src = imgs(p)[0]; th.style.setProperty('--bg', 'url("' + encodeURI(imgs(p)[0]) + '")'); im.alt = ''; im.loading = 'lazy'; im.decoding = 'async'; th.append(im);
      tag.className = 'tag'; tag.textContent = lang() === 'en' ? 'Activity' : 'Aktiviti';
      h.textContent = pick(p, 'tajuk');
      const m = /^(\d{4})-(\d{2})-(\d{2})/.exec(String(p.tarikh || ''));
      if (m) { t.dateTime = m[0]; t.textContent = fmt.format(new Date(+m[1], m[2] - 1, +m[3])); }
      a.append(th, tag, h, t); li.append(a); list.append(li); return li;
    });
  }
  document.addEventListener('langchange', () => { if (posts.length) render(); });
  fetch('/data/aktiviti.json', { cache: 'no-cache' })
    .then(r => r.ok ? r.json() : [])
    .then(d => {
      posts = (Array.isArray(d) ? d : []).filter(p => p && p.tajuk && imgs(p).length && !imgs(p).some(x => skip.includes(x)))
        .sort((a, b) => String(b.tarikh || '').localeCompare(String(a.tarikh || '')));
      if (posts.length) render();
    })
    .catch(() => {});
})();

/* Kiraan pelawat: jumlah dari GoatCounter (counter/TOTAL.json) + nombor permulaan pelawat_mula dalam _config.yml.
   Kekal tersembunyi jika kaunter belum aktif atau tidak dapat dicapai. */
(function () {
  const box = document.getElementById('pelawat');
  if (!box) return;
  const base = parseInt(box.dataset.mula, 10) || 0;
  let total = null;
  /* Label dan nombor dimasukkan serentak, hanya apabila nombor tersedia,
     supaya pembaca teks tidak nampak label tanpa nombor. */
  const show = () => {
    if (total === null) return;
    const en = document.documentElement.dataset.lang === 'en';
    const ms = document.createElement('span'); ms.className = 'ms'; ms.textContent = box.dataset.labelMs;
    const enl = document.createElement('span'); enl.className = 'en'; enl.textContent = box.dataset.labelEn;
    const b = document.createElement('b'); b.id = 'pelawat-n';
    b.textContent = total.toLocaleString(en ? 'en-GB' : 'ms-MY');
    box.replaceChildren(ms, enl, document.createTextNode(' '), b);
    box.hidden = false;
  };
  const read = url => fetch(url, { cache: 'no-store' })
    .then(r => r.ok ? r.json() : Promise.reject(r.status))
    .then(d => { const n = parseInt(String(d.count || '').replace(/\D/g, ''), 10); if (!n) throw 0; return n; });
  /* Cuba GoatCounter dahulu (angka terkini). Jika disekat oleh penyekat iklan atau mod privasi,
     guna salinan harian data/pelawat.json daripada laman sendiri. */
  read('https://' + encodeURIComponent(box.dataset.kod) + '.goatcounter.com/counter/TOTAL.json')
    .catch(() => read('/data/pelawat.json'))
    .then(n => { total = base + n; show(); })
    .catch(() => {});
  document.addEventListener('langchange', show);
})();

/* Artikel: tapis mengikut kategori (butang .tapis, item li[data-kategori]) */
(function () {
  const group = document.querySelector('.tapis');
  const list = document.getElementById('senarai-artikel');
  if (!group || !list) return;
  const items = Array.from(list.querySelectorAll('li[data-kategori]'));
  const buttons = Array.from(group.querySelectorAll('button[data-kategori]'));
  const count = document.querySelector('.tapis-kira');
  let current = 'semua';
  const label = n => document.documentElement.dataset.lang === 'en'
    ? n + (n === 1 ? ' article' : ' articles')
    : n + ' artikel';
  const apply = () => {
    let shown = 0;
    items.forEach(li => {
      const match = current === 'semua' || li.dataset.kategori.split(' ').includes(current);
      li.hidden = !match;
      if (match) shown++;
    });
    buttons.forEach(b => b.setAttribute('aria-pressed', String(b.dataset.kategori === current)));
    if (count) count.textContent = label(shown);
  };
  buttons.forEach(b => b.addEventListener('click', () => { current = b.dataset.kategori; apply(); }));
  document.addEventListener('langchange', apply);
  // Pautan menu /artikel/#topik-<kategori>
  const fromHash = () => {
    const m = /^#topik-(\w+)$/.exec(location.hash);
    if (m && buttons.some(b => b.dataset.kategori === m[1])) { current = m[1]; apply(); }
    else if (!location.hash) { current = 'semua'; apply(); }
  };
  window.addEventListener('hashchange', fromHash);
  apply(); fromHash();
})();

/* Direktori: kira entri setiap negeri dan jumlah keseluruhan terus daripada senarai,
   supaya angka sentiasa sepadan apabila entri ditambah atau dibuang. */
(function () {
  const states = document.querySelectorAll('.direktori-negeri details.negeri');
  if (!states.length) return;
  let total = 0;
  states.forEach(d => {
    const n = d.querySelectorAll('ul.entri > li').length;
    total += n;
    const out = d.querySelector('.negeri-bil .kira');
    if (out) out.textContent = n;
  });
  document.querySelectorAll('.kira-jumlah').forEach(b => { b.textContent = total; });
})();

// Print only the RPI question card
(function () {
  const btn = document.getElementById('cetak-kad-rpi');
  if (!btn) return;
  const root = document.documentElement;
  btn.addEventListener('click', () => { root.classList.add('cetak-kad'); window.print(); });
  window.addEventListener('afterprint', () => root.classList.remove('cetak-kad'));
})();

/* Tetapan bacaan: saiz teks dan rata kiri. Kotak dibina di atas setiap panduan/artikel dan di /kebolehcapaian/.
   head.html memasang pilihan yang disimpan sebelum halaman dilukis. */
(function () {
  const root = document.documentElement;
  const fixed = document.querySelector('[data-bacaan]');
  const status = !fixed && document.querySelector('.guide .content > .status');
  if (!fixed && !status) return;
  const two = (ms, en) => '<span class="ms">' + ms + '</span><span class="en">' + en + '</span>';
  const inner = '<div class="bacaan-isi"><div role="group" aria-labelledby="bacaan-saiz"><span id="bacaan-saiz">' + two('Saiz teks', 'Text size') + '</span>' +
    '<button type="button" data-saiz="">' + two('Biasa', 'Normal') + '</button><button type="button" data-saiz="2">' + two('Besar', 'Large') + '</button><button type="button" data-saiz="3">' + two('Lebih besar', 'Larger') + '</button></div>' +
    '<button type="button" data-kiri>' + two('Rata kiri', 'Left-aligned text') + '</button></div>';
  let box;
  if (fixed) { box = fixed; box.innerHTML = inner; }
  else {
    box = document.createElement('details'); box.className = 'bacaan';
    box.innerHTML = '<summary>' + two('Tetapan bacaan', 'Reading settings') + '</summary>' + inner;
    status.after(box);
  }
  const sync = () => {
    box.querySelectorAll('button[data-saiz]').forEach(b => b.setAttribute('aria-pressed', String(b.dataset.saiz === (root.dataset.saiz || ''))));
    box.querySelector('button[data-kiri]').setAttribute('aria-pressed', String('kiri' in root.dataset));
  };
  box.addEventListener('click', ev => {
    const b = ev.target.closest('button'); if (!b) return;
    if ('kiri' in b.dataset) { if ('kiri' in root.dataset) delete root.dataset.kiri; else root.dataset.kiri = '1'; }
    else if (b.dataset.saiz) root.dataset.saiz = b.dataset.saiz;
    else delete root.dataset.saiz;
    try { localStorage.setItem('bacaan', JSON.stringify({ saiz: root.dataset.saiz || '', kiri: 'kiri' in root.dataset })); } catch (e) {}
    sync();
  });
  sync();
})();

/* Pautan ke #bacaan-mudah atau #<negeri> membuka kotak <details> itu. */
(function () {
  const open = () => {
    let el = null;
    try { el = document.getElementById(decodeURIComponent(location.hash.slice(1))); } catch (e) {}
    if (el && el.tagName === 'DETAILS') { el.open = true; el.scrollIntoView(); }
  };
  window.addEventListener('hashchange', open);
  open();
})();

/* Carian (/cari/?q=...): indeks data/cari.json dijana oleh Jekyll. Mencari dalam BM dan EN serentak. */
(function () {
  const out = document.getElementById('cari-hasil');
  if (!out) return;
  const input = document.getElementById('cari-q'), status = document.getElementById('cari-status');
  const MAX = 30;
  const en = () => document.documentElement.dataset.lang === 'en';
  // Satu aksara kekal satu aksara, supaya kedudukan padanan sama dengan teks asal.
  const fold = s => Array.from(String(s || ''), c => { const f = c.normalize('NFD')[0].toLowerCase(); return f.length === c.length ? f : c; }).join('').replace(/[‘’]/g, "'");
  const q = (new URLSearchParams(location.search).get('q') || '').trim().slice(0, 80);
  input.value = q;
  const words = [...new Set(fold(q).split(/[^\p{L}\p{N}]+/u).filter(w => w.length > 1))];
  if (!q) return;
  const kinds = [['/panduan/', 'Panduan', 'Guide'], ['/artikel/', 'Artikel', 'Article'], ['/direktori/', 'Direktori', 'Directory'], ['/kajian/', 'Kajian', 'Research'], ['/peace/', 'P.E.A.C.E.', 'P.E.A.C.E.'], ['/soal-jawab/', 'Soal Jawab', 'Q&A']];
  let hits = null, failed = false;

  const starts = (text, w) => { // padanan di awal perkataan
    for (let i = text.indexOf(w); i >= 0; i = text.indexOf(w, i + 1)) if (i === 0 || !/[\p{L}\p{N}]/u.test(text[i - 1])) return i;
    return -1;
  };
  function score(p) {
    const title = fold(p.tm + ' | ' + p.te), desc = fold(p.d), body = fold(p.m + ' | ' + p.e);
    let s = 0;
    for (const w of words) {
      const v = (starts(title, w) >= 0 ? 10 : 0) + (starts(desc, w) >= 0 ? 4 : 0) + (starts(body, w) >= 0 ? 1 + Math.min(body.split(w).length - 1, 10) / 5 : 0);
      if (!v) return 0;
      s += v;
    }
    return s;
  }
  function mark(node, text) {
    const f = fold(text); let i = 0;
    while (i < text.length) {
      let at = -1, len = 0;
      for (const w of words) { const k = starts(f.slice(i), w); if (k >= 0 && (at < 0 || i + k < at)) { at = i + k; len = w.length; } }
      if (at < 0) break;
      node.append(text.slice(i, at)); const m = document.createElement('mark'); m.textContent = text.slice(at, at + len); node.append(m); i = at + len;
    }
    node.append(text.slice(i));
  }
  function snippet(p) {
    // Buang tajuk dan baris penulis di awal supaya petikan datang daripada isi halaman.
    const body = ((en() ? p.e : p.m) || '').replace(/^.{0,500}?(Ditulis oleh|Written by) Naziera Aziz\s*/, '');
    const text = body || p.d || '', f = fold(text);
    const at = words.map(w => starts(f, w)).filter(i => i >= 0).sort((a, b) => a - b)[0];
    if (at === undefined) return text.length > 170 ? text.slice(0, text.lastIndexOf(' ', 170)) + '…' : text;
    let a = Math.max(0, at - 60), b = Math.min(text.length, at + 120);
    if (a) a = text.indexOf(' ', a) + 1;
    if (a > at) a = at;
    if (b < text.length) b = Math.max(text.lastIndexOf(' ', b), at + 1);
    return (a ? '…' : '') + text.slice(a, b) + (b < text.length ? '…' : '');
  }
  function render() {
    if (failed) { status.textContent = en() ? 'Search could not load. Please try again.' : 'Carian tidak dapat dimuatkan. Sila cuba lagi.'; return; }
    if (!hits) { status.textContent = en() ? 'Searching…' : 'Sedang mencari…'; return; }
    const n = hits.length, more = n > MAX;
    status.textContent = !n
      ? (en() ? 'No results for “' + q + '”. Try one shorter word.' : 'Tiada hasil untuk “' + q + '”. Cuba satu perkataan yang lebih pendek.')
      : (en() ? n + (n === 1 ? ' result' : ' results') + ' for “' + q + '”' + (more ? ', showing the first ' + MAX : '') : n + ' hasil untuk “' + q + '”' + (more ? ', ' + MAX + ' yang pertama dipaparkan' : ''));
    out.replaceChildren(...hits.slice(0, MAX).map(p => {
      const li = document.createElement('li'), k = kinds.find(k => p.u.startsWith(k[0]));
      const jenis = document.createElement('span'); jenis.className = 'jenis'; jenis.textContent = k ? k[en() ? 2 : 1] : (en() ? 'Page' : 'Halaman');
      const a = document.createElement('a'); a.href = p.u; mark(a, (en() ? p.te : p.tm) || p.tm);
      const t = document.createElement('p'); mark(t, snippet(p));
      li.append(jenis, a, t); return li;
    }));
  }
  render();
  document.addEventListener('langchange', render);
  const get = u => fetch(u).then(r => r.ok ? r.json() : Promise.reject(r.status));
  Promise.all([get('/data/cari.json'), get('/data/soaljawab.json').catch(() => [])]).then(([pages, qa]) => {
    const asked = (Array.isArray(qa) ? qa : []).filter(x => x.soalan && x.jawapan && x.paparkan !== false).map(x => ({ u: '/soal-jawab/', tm: x.soalan, te: x.soalan_en || x.soalan, m: x.jawapan, e: x.jawapan_en || x.jawapan }));
    hits = words.length ? pages.concat(asked).map(p => [score(p), p]).filter(x => x[0]).sort((a, b) => b[0] - a[0]).map(x => x[1]) : [];
    render();
  }).catch(() => { failed = true; render(); });
})();

/* Panduan dan artikel: senarai "Dalam halaman ini" daripada h2, dan pautan saiz penuh untuk infografik menegak.
   Halaman baharu mendapatnya sendiri; tiada apa-apa perlu ditambah dalam HTML. */
(function () {
  const content = document.querySelector('.guide .content');
  if (!content || !content.querySelector(':scope > .status') || document.querySelector('[data-bacaan]')) return;
  const two = (ms, en) => '<span class="ms">' + ms + '</span><span class="en">' + en + '</span>';
  const tall = [...content.querySelectorAll('figure.artikel-gambar')].filter(f => {
    const i = f.querySelector('img'); return i && +i.getAttribute('height') > 1.3 * +i.getAttribute('width');
  });
  tall.forEach(f => {
    const a = document.createElement('a');
    a.className = 'buka-penuh'; a.href = f.querySelector('img').getAttribute('src'); a.target = '_blank'; a.rel = 'noopener';
    a.innerHTML = two('Buka infografik saiz penuh (tab baharu)', 'Open the full-size infographic (new tab)');
    f.append(a);
  });
  const heads = [...content.querySelectorAll('h2')];
  if (heads.length < 3) return;
  const nav = document.createElement('nav'), ul = document.createElement('ul');
  nav.className = 'isi'; nav.setAttribute('aria-labelledby', 'isi-tajuk');
  nav.innerHTML = '<b id="isi-tajuk">' + two('Dalam halaman ini', 'On this page') + '</b>';
  heads.forEach((h, n) => {
    if (!h.id) h.id = 'bahagian-' + (n + 1);
    const li = document.createElement('li'), a = document.createElement('a');
    a.href = '#' + h.id; a.innerHTML = h.innerHTML; li.append(a); ul.append(li);
  });
  nav.append(ul);
  // Sebelum infografik menegak atau tajuk pertama, yang mana dahulu.
  const first = [...content.children].find(e => tall.includes(e) || e.contains(heads[0]));
  content.insertBefore(nav, first);
  // Pautan dari luar ke #bahagian-n: sasaran baru wujud sekarang.
  if (/^#bahagian-\d+$/.test(location.hash)) { const t = document.getElementById(location.hash.slice(1)); if (t) t.scrollIntoView(); }
})();

/* Kongsi PDF artikel: hantar fail PDF terus ke WhatsApp dan aplikasi lain. Butang kekal tersembunyi jika pelayar tidak menyokongnya. */
(function () {
  const butang = document.querySelectorAll('[data-kongsi-pdf]');
  if (!butang.length || !navigator.canShare) return;
  const jadiFail = (blob, url) => new File([blob], url.split('/').pop(), { type: 'application/pdf' });
  if (!navigator.canShare({ files: [jadiFail(new Blob(['x']), 'x.pdf')] })) return;
  butang.forEach(b => {
    let fail = null;
    b.hidden = false;
    b.addEventListener('click', async () => {
      const url = b.dataset.kongsiPdf;
      b.disabled = true;
      try {
        if (!fail) {
          const r = await fetch(url);
          if (!r.ok) throw new Error('PDF ' + r.status);
          fail = jadiFail(await r.blob(), url);
        }
        await navigator.share({ files: [fail], title: b.dataset.tajuk });
      } catch (e) {
        // AbortError: pengguna menutup menu kongsi. Selain itu, buka PDF supaya masih boleh dikongsi.
        if (e.name !== 'AbortError') location.href = url;
      } finally { b.disabled = false; }
    });
  });
})();

/* Menu jatuh: keluar apabila tetikus di atas pilihan, atau apabila anak panah ditekan (papan kekunci, sentuh).
   Esc menutup. Butang yang sama membuka sub topik dalam laci telefon. */
(function () {
  const items = [...document.querySelectorAll('.site-head li.ada-anak')];
  const set = (li, open) => {
    li.querySelector('.buka').setAttribute('aria-expanded', String(open));
    li.querySelector('.anak').hidden = !open; li.classList.toggle('buka-kini', open);
  };
  const isOpen = li => !li.querySelector('.anak').hidden;
  const closeOthers = li => items.forEach(o => { if (o !== li && isOpen(o)) set(o, false); });
  items.forEach(li => {
    const top = !li.closest('.drawer'), btn = li.querySelector('.buka');
    let timer, byHover = false;
    btn.addEventListener('click', () => {
      // Tetikus sudah membukanya: klik anak panah mengekalkannya terbuka, bukan menutupnya.
      if (byHover && isOpen(li)) { byHover = false; return; }
      closeOthers(li); set(li, !isOpen(li));
    });
    li.querySelector('.anak').addEventListener('click', e => { if (top && e.target.closest('a')) set(li, false); });
    if (!top) return;
    li.addEventListener('pointerenter', e => {
      if (e.pointerType !== 'mouse') return;
      clearTimeout(timer);
      if (!isOpen(li)) { closeOthers(li); set(li, true); byHover = true; }
    });
    li.addEventListener('pointerleave', e => {
      if (e.pointerType !== 'mouse') return;
      timer = setTimeout(() => { byHover = false; set(li, false); }, 180);
    });
    li.addEventListener('focusout', e => { if (e.relatedTarget && !li.contains(e.relatedTarget)) set(li, false); });
  });
  document.addEventListener('keydown', e => {
    if (e.key !== 'Escape') return;
    items.filter(li => !li.closest('.drawer') && isOpen(li)).forEach(li => {
      if (li.querySelector('.anak').contains(document.activeElement)) li.querySelector('.buka').focus();
      set(li, false);
    });
  });
  document.addEventListener('pointerdown', e => { items.forEach(li => { if (!li.closest('.drawer') && isOpen(li) && !li.contains(e.target)) set(li, false); }); });
})();

/* Hubungi: borang dihantar ke e-mel Naziera melalui FormSubmit (sama seperti Soal Jawab). ?jenis=ceramah memilih jenis. */
(function () {
  const form = document.getElementById('hubungi-borang');
  if (!form) return;
  const f = form.elements, status = document.getElementById('hubungi-status'), send = form.querySelector('button[type="submit"]');
  const en = () => document.documentElement.dataset.lang === 'en';
  const want = new URLSearchParams(location.search).get('jenis');
  if (want) form.querySelectorAll('input[name="jenis"]').forEach(r => { if (r.dataset.id === want) r.checked = true; });
  function say(kind, ms, e, mail) {
    status.className = 'status ' + kind; status.replaceChildren(en() ? e : ms);
    if (mail) {
      const a = document.createElement('a'); a.textContent = 'nazieraaziz92@gmail.com';
      a.href = 'mailto:nazieraaziz92@gmail.com?subject=' + encodeURIComponent(f.jenis.value) + '&body=' + encodeURIComponent(f.mesej.value);
      status.append(' ', a, '.');
    }
    status.hidden = false;
  }
  form.addEventListener('submit', ev => {
    ev.preventDefault();
    if (f._honey.value) return;
    if (!f.nama.value.trim()) { say('err', 'Sila tulis nama anda.', 'Please write your name.'); f.nama.focus(); return; }
    if (!f.email.value.trim() || !f.email.checkValidity()) { say('err', 'Sila tulis alamat e-mel yang lengkap supaya Naziera boleh membalas.', 'Please write a complete email address so Naziera can reply.'); f.email.focus(); return; }
    if (!f.mesej.value.trim()) { say('err', 'Sila tulis mesej anda.', 'Please write your message.'); f.mesej.focus(); return; }
    send.disabled = true; status.hidden = true;
    fetch('https://formsubmit.co/ajax/nazieraaziz92@gmail.com', {
      method: 'POST', headers: { 'Content-Type': 'application/json', 'Accept': 'application/json' },
      body: JSON.stringify({ _subject: 'Mesej dari nazieraaziz.com: ' + f.jenis.value, _template: 'box', Jenis: f.jenis.value, Nama: f.nama.value.trim(), email: f.email.value.trim(), Mesej: f.mesej.value.trim(), Bahasa: en() ? 'English' : 'Bahasa Melayu' })
    }).then(r => r.json().catch(() => ({})).then(j => { if (!r.ok || String(j.success) !== 'true') throw new Error('send failed'); }))
      .then(() => { form.reset(); say('ok', 'Terima kasih! Mesej anda telah dihantar kepada Naziera.', 'Thank you! Your message has been sent to Naziera.'); })
      .catch(() => say('err', 'Maaf, mesej tidak dapat dihantar sekarang. Cuba lagi atau e-mel terus ke', 'Sorry, the message could not be sent right now. Try again or email', true))
      .finally(() => { send.disabled = false; });
  });
})();
