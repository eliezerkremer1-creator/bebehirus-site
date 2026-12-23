(D) => {
  const letters = 'אבגדהוזחטיכלמנסעפצקרשת';
  const pages = [...document.querySelectorAll('.page')];
  const mo = pages.map(pg => [...pg.querySelectorAll('.marg')].find(m => m.dataset.sm !== undefined));
  const mi = pages.map(pg => [...pg.querySelectorAll('.marg')].find(m => m.dataset.refs !== undefined));
  // Kitzur Piskei HaRosh (outer margin) and Torah Or (inner margin)
  pages.forEach((pg, i) => {
    if (mo[i]) {
      const items = JSON.parse(mo[i].dataset.sm || '[]').filter(k => D.K[k]).map(k => '<div class="mitem"><b style="font-family:FrankX;font-size:1.15em">' + k.split(':')[1] + '</b> ' + D.K[k] + '</div>');
      mo[i].innerHTML = items.length ? '<div class="mhead">קיצור פסקי הרא״ש</div>' + items.join('') : '';
    }
    if (mi[i]) {
      const refs0 = JSON.parse(mi[i].dataset.refs || '[]');
      // a pasuk quoted twice on one page is printed once; both marks in the Gemara get its letter
      const refs = refs0.filter((r, j) => refs0.indexOf(r) === j);
      const gemEl = pg.querySelector('.gem');
      if (gemEl) [...gemEl.querySelectorAll('sup.tom')].forEach((s, j) => { if (j < refs0.length) s.textContent = '(' + letters[refs.indexOf(refs0[j]) % 22] + ')'; });
      const items = refs.map((r, j) => '<div class="mitem" style="font-family:FrankX;font-size:6.3pt;line-height:1.5"><b>(' + letters[j % 22] + ')</b> ' + ((D.T[r] || {}).t || '') + ' <span style="font-size:.85em">[' + ((D.T[r] || {}).ref || r) + ']</span></div>');
      mi[i].innerHTML = items.length ? '<div class="mhead">תورה אור</div>'.replace('תورה', 'תורה') + items.join('') : '';
    }
  });
  // Ein Mishpat Ner Mitzva: at the head of the outer margin, the entries whose letter sits in this page's Gemara
  const E = D.E || [];
  document.querySelectorAll('.emb').forEach(x => x.remove());
  if (E.length) pages.forEach((pg, i) => {
    if (!mo[i]) return;
    const ns = [...pg.querySelectorAll('sup.emm[data-n]')].map(x => +x.dataset.n);
    if (!ns.length) return;
    const box = document.createElement('div'); box.className = 'emb';
    box.innerHTML = '<div class="mhead">עין משפט</div>' + ns.map(n => '<div class="mitem"><b style="font-family:FrankX;font-size:1.1em">' + E[n].mark + '</b> ' + E[n].t.replace(/^((?:[\u05d0-\u05ea]{1,2}\s+)+)/, (m) => '<b class="eml">' + m.trim() + '</b> ') + '</div>').join('');
    mo[i].insertBefore(box, mo[i].firstChild);
  });
  const M = D.M || [];
  if (!M.length) return pages.length;
  // which page each note belongs to: the page that holds its letter inside the Rosh
  let lastPg = 0;
  const notes = M.map((m, n) => {
    const el = document.querySelector('sup.mym[data-n="' + n + '"]');
    if (el) lastPg = Math.max(lastPg, pages.indexOf(el.closest('.page')));
    const dh = m.dh ? m.dh.split(' ') : [];
    return { page: lastPg, l: m.l, words: dh.concat(m.t.split(' ')), nd: dh.length, first: !m.cont };
  });
  const head = '<div class="mhead">קרבן נתנאל</div>';
  const html = (n) => '<div class="mitem">' + (n.first && n.l ? '<b style="font-family:FrankX;font-size:1.1em">[' + n.l + ']</b> ' : '') + (n.first && n.nd ? '<b>' + n.words.slice(0, n.nd).join(' ') + '</b> ' + n.words.slice(n.nd).join(' ') : n.words.join(' ')) + '</div>';
  let q = [], ni = 0;
  // fill one margin from the queue; returns when the margin is full or the queue is empty
  const fill = (m, limit, atTop) => {
    if (!m || !q.length) return;
    const box = document.createElement('div'); box.className = 'myt' + (atTop ? '' : ' mytb');
    if (D.fs) { box.style.fontSize = D.fs + 'pt'; box.style.lineHeight = String(D.lh || 1.15); }
    if (atTop) { const eb = m.querySelector('.emb'); m.insertBefore(box, eb ? eb.nextSibling : m.firstChild); } else m.appendChild(box);
    const fits = () => m.getBoundingClientRect().height <= limit;
    let done = '';
    while (q.length) {
      const n = q[0];
      box.innerHTML = head + done + html(n);
      if (fits()) { done += html(n); q.shift(); continue; }
      let lo = 0, hi = n.words.length;
      const part = (c) => ({ l: n.l, words: n.words.slice(0, c), nd: Math.min(n.nd, c), first: n.first });
      while (hi - lo > 1) { const c = (lo + hi) >> 1; box.innerHTML = head + done + html(part(c)); if (fits()) lo = c; else hi = c; }
      if (lo > 5) { done += html(part(lo)); q[0] = { page: n.page, l: n.l, words: n.words.slice(lo), nd: Math.max(0, n.nd - lo), first: false }; }
      break;
    }
    if (done) box.innerHTML = head + done; else box.remove();
  };
  let left = 0;
  pages.forEach((pg, i) => {
    while (ni < notes.length && notes[ni].page <= i) q.push(notes[ni++]);
    const limit = pg.querySelector('.body').getBoundingClientRect().height;
    // always begin in the right-hand margin and continue in the left-hand one
    const xo = mo[i] ? mo[i].getBoundingClientRect().left : -1, xi = mi[i] ? mi[i].getBoundingClientRect().left : -1;
    if (xo >= xi) { fill(mo[i], limit, true); fill(mi[i], limit, false); }
    else { fill(mi[i], limit, false); fill(mo[i], limit, true); }
  });
  while (ni < notes.length) q.push(notes[ni++]);
  left = q.reduce((a, n) => a + n.words.length, 0);
  window.__mytLeft = left;
  return pages.length;
}
