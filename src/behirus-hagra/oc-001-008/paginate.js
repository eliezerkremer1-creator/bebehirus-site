(function () {
  const book = document.getElementById('book');
  let page, main, notesEl, H;
  let pending = [];   // notes (or note remainders) waiting for space: {n, words, cont}
  let curGraBox = null;

  function measureH() {
    const d = document.createElement('div');
    d.style.height = '268mm'; book.appendChild(d);
    const h = d.getBoundingClientRect().height; d.remove(); return h - 4;
  }
  function used() {
    let h = main.getBoundingClientRect().height;
    if (notesEl.childElementCount) h += notesEl.getBoundingClientRect().height + 8;
    return h;
  }
  const fits = () => used() <= H;
  function newPage() {
    page = document.createElement('div'); page.className = 'page';
    main = document.createElement('div'); main.className = 'pmain';
    notesEl = document.createElement('div'); notesEl.className = 'pnotes';
    page.appendChild(main); page.appendChild(notesEl); book.appendChild(page);
    curGraBox = null;
    flushPending();
  }
  function ensureNotesLabel() {
    if (!notesEl.childElementCount) {
      const l = document.createElement('div'); l.className = 'lbl'; l.textContent = 'מקורות';
      notesEl.appendChild(l);
    }
  }
  function noteNode(n, words, cont) {
    const N = NOTES[n];
    const d = document.createElement('div'); d.className = 'fn';
    let h = N.head;
    if (cont) h = `<span class="num">${n}</span><span class="cont">(המשך)</span> `;
    h += '<div class="q">' + (!cont && N.dh ? `<b>${N.dh}</b> ` : '') + words.join(' ') + '</div>';
    d.innerHTML = h; return d;
  }
  // try to place note (or part of it) on current page; returns remaining words ([] if all placed)
  function placeNote(item) {
    ensureNotesLabel();
    let node = noteNode(item.n, item.words, item.cont);
    notesEl.appendChild(node);
    if (fits()) return [];
    node.remove();
    // binary search for the largest word prefix that fits (need at least 8 words to be worth it)
    let lo = 0, hi = item.words.length;
    while (lo < hi) {
      const mid = Math.ceil((lo + hi) / 2);
      node = noteNode(item.n, item.words.slice(0, mid), item.cont);
      notesEl.appendChild(node);
      const ok = fits(); node.remove();
      if (ok) lo = mid; else hi = mid - 1;
    }
    if (lo >= 8 && item.words.length - lo >= 8) {
      notesEl.appendChild(noteNode(item.n, item.words.slice(0, lo), item.cont));
      return item.words.slice(lo);
    }
    if (notesEl.childElementCount === 1) notesEl.firstChild.remove(); // only label
    return item.words;
  }
  function flushPending() {
    while (pending.length) {
      const item = pending[0];
      const rest = placeNote(item);
      if (rest.length === 0) { pending.shift(); continue; }
      item.words = rest; item.cont = true;
      newPage(); return; // newPage calls flushPending again
    }
  }
  function graBox(contLabel) {
    if (curGraBox) return curGraBox;
    curGraBox = document.createElement('div'); curGraBox.className = 'grabox';
    const l = document.createElement('div'); l.className = 'lbl glbl'; l.textContent = 'ביאור הגר"א';
    curGraBox.appendChild(l);
    if (contLabel) { const c = document.createElement('div'); c.className = 'gcont'; c.textContent = '(המשך)'; curGraBox.appendChild(c); }
    main.appendChild(curGraBox); return curGraBox;
  }
  // place a Gra paragraph with its notes; returns false if the paragraph itself didn't fit
  function placePara(p, contLabel) {
    const hadBox = !!curGraBox;
    const box = graBox(contLabel);
    const el = document.createElement('div'); el.innerHTML = p.html; const pn = el.firstChild;
    box.appendChild(pn);
    const queue = p.notes.map(n => ({ n, words: NOTES[n].words.slice(), cont: false }));
    // paragraph + first note (or at least part of it) should fit
    if (!fits()) { pn.remove(); if (!hadBox) { box.remove(); curGraBox = null; } return false; }
    if (pending.length) { pending.push(...queue); return true; }
    for (let k = 0; k < queue.length; k++) {
      const rest = placeNote(queue[k]);
      if (rest.length) {
        if (k === 0 && rest.length === queue[k].words.length && main.childElementCount > 1 && !hadBox) {
          // nothing of its notes fits: move paragraph to the next page with the notes
        }
        queue[k].words = rest; queue[k].cont = rest.length !== NOTES[queue[k].n].words.length ? true : queue[k].cont;
        pending.push(...queue.slice(k)); break;
      }
    }
    return true;
  }

  document.fonts.ready.then(() => {
    H = measureH();
    newPage();
    const h = document.createElement('div'); h.innerHTML = HEAD; main.appendChild(h.firstChild);
    DATA.forEach((s, i) => {
      // Shulchan Aruch block of the seif, kept together with the first Gra paragraph
      const sa = document.createElement('div'); sa.className = 'sablk'; sa.innerHTML = s.sa;
      curGraBox = null;
      main.appendChild(sa);
      let ok = fits();
      if (ok && s.gra.length) {
        ok = placePara(s.gra[0], false);
        if (!ok) { sa.remove(); }
      } else if (!ok) sa.remove();
      if (!ok) {
        newPage(); curGraBox = null; main.appendChild(sa);
        if (s.gra.length) placePara(s.gra[0], false);
      }
      for (let j = 1; j < s.gra.length; j++) {
        if (!placePara(s.gra[j], false)) { newPage(); placePara(s.gra[j], true); }
      }
    });
    while (pending.length) newPage();
    // drop trailing empty page
    const last = book.lastElementChild;
    if (last && !last.querySelector('.pmain').childElementCount && !last.querySelector('.pnotes').childElementCount) last.remove();
    window.__done = true;
  });
})();
