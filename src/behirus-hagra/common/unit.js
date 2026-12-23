(function () {
  const book = document.getElementById('book');
  let page, flow, top, srcBox, first = true, NP = 0, owners, phase, pnum, seenIt = new Set(), prevSeen = new Set();
  const fb = () => flow.getBoundingClientRect().bottom + 0.5;
  function el(h) { const d = document.createElement('div'); d.innerHTML = h; return d.firstElementChild; }
  function shortG(x) {
    seenIt.add(x.id);
    if (!prevSeen.has(x.id)) return x.h;
    const d = document.createElement('div'); d.innerHTML = x.h; const p = d.firstElementChild; const b = p.querySelector('b');
    const rest = p.innerHTML.slice(p.innerHTML.indexOf('</b>') + 4).split(' ').filter(w => w);
    return '<p class="gt">' + b.outerHTML + ' ' + (rest.length > 25 ? rest.slice(0, 25).join(' ') + ' ... <span class="cont">(המשך הדיבור לעיל)</span>' : rest.join(' ')) + '</p>';
  }
  function renderTop(u) {
    const show = x => owners.has(x.id) || (pnum === 1 && x.nosrc);
    let h = '<div class="utop">' + u.sa;
    if (phase === 'b') {
      const bh = u.bh.filter(show);
      if (bh.length) h += `<div class="ubh"><div class="bh-h">באר הגולה ${pnum}</div>` + bh.map(x => `<div class="it hl">${x.h}</div>`).join('') + '</div>';
      h += '</div>';
    } else {
      h += '</div>';
      const gr = u.gr.filter(show);
      if (gr.length) h += `<div class="ugr"><div class="ugr-h">ביאור הגר"א ${pnum}</div>` + gr.map(x => shortG(x).replace('<p class="gt">', '<p class="gt hl">')).join('') + '</div>';
    }
    top.innerHTML = h;
  }
  function newPage(u) {
    if (++NP > 600) { window.__err = 'loop'; throw new Error('loop'); }
    pnum++; prevSeen = new Set(seenIt);
    page = document.createElement('div'); page.className = 'page';
    if (!first) { const r = document.createElement('div'); r.className = 'runhead'; r.innerHTML = RUN; page.appendChild(r); }
    else { const h = document.createElement('div'); h.innerHTML = HEAD; page.appendChild(h.firstChild); first = false; }
    flow = document.createElement('div'); flow.className = 'flow'; page.appendChild(flow);
    top = document.createElement('div'); flow.appendChild(top);
    srcBox = document.createElement('div'); srcBox.className = 'usrc'; flow.appendChild(srcBox);
    book.appendChild(page); owners = new Set(); renderTop(u);
    const l = el(`<div class="lbl ${phase === 'b' ? 'blbl' : ''}">${phase === 'b' ? 'מקורות הבאר הגולה' : 'מקורות הגר"א'}</div>`); srcBox.appendChild(l);
  }
  const overS = () => (srcBox.lastElementChild || top).getBoundingClientRect().bottom > fb() || top.getBoundingClientRect().bottom > fb();
  function node(s, words, cont) { return el(`<div class="${s.cls}">${cont ? s.chead : s.head}${words.length ? '<div class="q">' + words.join(' ') + '</div>' : ''}</div>`); }
  const ready = new Promise(r => setTimeout(r, 50)).then(() => document.fonts.ready).then(() => new Promise(r => setTimeout(r, 300)));
  // a short piece: Be'er HaGolah with its sources and the Gra with its sources together on one page, if all fit
  function tryCombined(u) {
    const bs = u.srcs.filter(s => s.sec === 'b'), gs = u.srcs.filter(s => s.sec === 'g');
    if (!(u.bh.length || bs.length) || !(u.gr.length || gs.length)) return false;
    const wasFirst = first;
    phase = 'b'; pnum = 0; seenIt = new Set(); prevSeen = new Set(); newPage(u);
    owners = new Set(u.srcs.map(s => s.o)); renderTop(u);
    if (bs.length) bs.forEach(s => srcBox.appendChild(node(s, s.words, false))); else srcBox.firstElementChild.remove();
    phase = 'g'; pnum = 1;
    renderTop(u); const ug = top.querySelector('.ugr'); const gh = ug ? ug.outerHTML : '';
    phase = 'b'; renderTop(u);
    const gtop = document.createElement('div'); gtop.innerHTML = gh; flow.appendChild(gtop);
    const g2 = document.createElement('div'); g2.className = 'usrc'; flow.appendChild(g2);
    if (gs.length) { g2.appendChild(el('<div class="lbl">מקורות הגר"א</div>')); gs.forEach(s => g2.appendChild(node(s, s.words, false))); }
    const last = g2.lastElementChild || gtop;
    if (last.getBoundingClientRect().bottom <= fb()) return true;
    page.remove(); NP--; first = wasFirst; return false;
  }
  ready.then(() => {
    for (const u of UNITS) {
      if (tryCombined(u)) continue;
      for (const ph of ['b', 'g']) {
        const items = ph === 'b' ? u.bh : u.gr;
        const srcs = u.srcs.filter(s => s.sec === ph);
        if (!items.length && !srcs.length) continue;
        phase = ph; pnum = 0; seenIt = new Set(); prevSeen = new Set(); newPage(u);
        if (!srcs.length) { srcBox.firstElementChild.remove(); continue; }
        for (const s of srcs) {
          let words = s.words.slice(), cont = false, g = 0;
          while (g++ < 300) {
            const had = owners.has(s.o); owners.add(s.o); renderTop(u);
            let n = node(s, words, cont); srcBox.appendChild(n);
            if (!overS()) break;
            n.remove();
            let lo = 0, hi = words.length;
            while (lo < hi) { const m = Math.ceil((lo + hi) / 2); n = node(s, words.slice(0, m), cont); srcBox.appendChild(n); const ok = !overS(); n.remove(); if (ok) lo = m; else hi = m - 1; }
            const empty = srcBox.childElementCount <= 1;
            if ((lo >= 6 && words.length - lo >= 4) || (empty && lo > 0)) {
              srcBox.appendChild(node(s, words.slice(0, lo), cont)); words = words.slice(lo); cont = true;
            } else {
              if (!had) { owners.delete(s.o); renderTop(u); }
              if (empty) { srcBox.appendChild(node(s, words, cont)); break; }
            }
            newPage(u);
          }
        }
      }
    }
    window.__done = true;
  });
})();
