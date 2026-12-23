(function () {
  const book = document.getElementById('book');
  let page, flow, first = true, NP = 0;
  function newPage() {
    if (++NP > 400) { window.__err = 'too many pages'; throw new Error('loop'); }
    page = document.createElement('div'); page.className = 'page';
    if (!first) { const r = document.createElement('div'); r.className = 'runhead'; r.innerHTML = RUN; page.appendChild(r); }
    else { const h = document.createElement('div'); h.innerHTML = HEAD; page.appendChild(h.firstChild); first = false; }
    flow = document.createElement('div'); flow.className = 'flow'; page.appendChild(flow);
    book.appendChild(page);
  }
  const over = () => {
    const fb = flow.getBoundingClientRect().bottom + 0.5;
    const l = flow.lastElementChild; return l && l.getBoundingClientRect().bottom > fb;
  };
  function el(html) { const d = document.createElement('div'); d.innerHTML = html; return d.firstElementChild; }
  function node(b, words, cont) {
    if (b.k === 'para') return el(`<p class="gt">${cont ? '<span class="cont">(המשך)</span> ' : b.head + ' '}${words.join(' ')}</p>`);
    return el(`<div class="${b.cls}">${cont ? b.chead : b.head}${words.length ? '<div class="q">' + words.join(' ') + '</div>' : ''}</div>`);
  }
  // labels left alone at the bottom of a page go with what follows them
  function moveTrailingLabels() {
    const moved = [];
    while (flow.lastElementChild && flow.lastElementChild.dataset.lbl) moved.unshift(flow.lastElementChild);
    moved.forEach(m => m.remove());
    newPage(); moved.forEach(m => flow.appendChild(m));
  }
  const ready = new Promise(r => setTimeout(r, 50)).then(() => document.fonts.ready).then(() => new Promise(r => setTimeout(r, 300)));
  ready.then(() => {
    newPage();
    for (const b of BLOCKS) {
      if (b.k === 'lbl' || b.k === 'fix') {
        const n = el('<div>' + b.h + '</div>'); const kids = [...n.childNodes];
        kids.forEach(k => { if (k.dataset) k.dataset.lbl = b.k === 'lbl' ? '1' : ''; flow.appendChild(k); });
        if (over()) {
          kids.forEach(k => k.remove());
          moveTrailingLabels();
          kids.forEach(k => flow.appendChild(k));
        }
        continue;
      }
      let words = b.words.slice(), cont = false, guard = 0;
      while (guard++ < 200) {
        let n = node(b, words, cont); flow.appendChild(n);
        if (!over()) break;
        n.remove();
        let lo = 0, hi = words.length;
        while (lo < hi) { const m = Math.ceil((lo + hi) / 2); n = node(b, words.slice(0, m), cont); flow.appendChild(n); const ok = !over(); n.remove(); if (ok) lo = m; else hi = m - 1; }
        const emptyPage = !flow.children.length;
        if ((lo >= 8 && words.length - lo >= 6) || (emptyPage && lo > 0)) {
          flow.appendChild(node(b, words.slice(0, lo), cont)); words = words.slice(lo); cont = true; newPage();
        } else if (emptyPage) { flow.appendChild(node(b, words, cont)); break; }
        else moveTrailingLabels();
      }
    }
    window.__done = true;
  });
})();
