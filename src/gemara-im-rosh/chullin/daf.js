// One amud per page, Vilna-style: the Gemara is surrounded on all sides —
// Rashi (binding side) and Rosh (outer side) start above it, run beside it and close under it,
// and both end on the same line at the bottom.
(function () {
  const MM = 96 / 25.4;
  const W = OPT.W * MM, P = OPT.P * MM, GAP = 2.4 * MM, VGAP = 1.0 * MM;
  const book = document.getElementById('book');
  const join = (a) => a.join(' ');

  function newPage() {
    const p = document.createElement('div');
    p.className = 'page';
    p.innerHTML = '<div class="hdr"><div class="mid"></div><div class="daf"></div></div><div class="row"><div class="marg mi"></div><div class="body"></div><div class="marg mo"></div></div>';
    book.appendChild(p);
    return p;
  }

  function comBlock(side, w, T, Hg, html) {
    const half = (W - GAP) / 2;
    const d = document.createElement('div');
    d.className = 'blk com';
    d.style[side] = '0px';
    d.style.width = half + 'px';
    const fl = side === 'right' ? 'left' : 'right';
    d.innerHTML =
      '<div style="float:' + fl + ';width:0;height:' + T + 'px"></div>' +
      '<div style="float:' + fl + ';clear:' + fl + ';width:' + Math.max(0, half - w) + 'px;height:' + (Hg + VGAP) + 'px"></div>' +
      html;
    return d;
  }

  // I = inner html, O = outer html; wI / wO narrow widths beside the gemara
  function layout(body, s, gHtml, I, O, wI, wO, innerSide) {
    body.style.setProperty('--s', s);
    body.innerHTML = '';
    const outerSide = innerSide === 'right' ? 'left' : 'right';
    const lineH = 7.8 * s * 1.2 * 96 / 72;
    const T = (I || O) ? Math.round(OPT.topLines * lineH + 1.5 * lineH) : 0;
    const g = document.createElement('div');
    g.className = 'blk gem';
    g.style.left = '0px'; g.style.width = W + 'px'; g.style.top = T + 'px';
    const wR = innerSide === 'right' ? wI : wO, wL = innerSide === 'right' ? wO : wI;
    let sp = '';
    if (wR) sp += '<div class="sp spr" style="width:' + (wR + GAP) + 'px;height:100000px"></div>';
    if (wL) sp += '<div class="sp spl" style="width:' + (wL + GAP) + 'px;height:100000px"></div>';
    g.innerHTML = sp + gHtml + '<span class="endm"></span>';
    body.appendChild(g);
    const Hg = g.querySelector('.endm').getBoundingClientRect().bottom - g.getBoundingClientRect().top + 2;
    const res = { Hg, T, hi: 0, ho: 0 };
    if (I) { const d = comBlock(innerSide, wI, T, Hg, I); body.appendChild(d); res.hi = d.offsetHeight; }
    if (O) { const d = comBlock(outerSide, wO, T, Hg, O); body.appendChild(d); res.ho = d.offsetHeight; }
    res.lineH = lineH;
    res.h = Math.max(T + Hg, res.hi, res.ho);
    // the commentaries must reach below the gemara to close it from underneath
    res.closed = Math.min(I ? res.hi : 1e9, O ? res.ho : 1e9) > T + Hg + lineH;
    return res;
  }

  function best(body, innerSide, g, r, s) {
    const gHtml = join(g);
    const nR = r.length, nS = s.length;
    const mk = (k) => {
      const I = k > 0 ? '<span class="chead">רש״י</span>' + join(r.slice(0, k)) : '';
      let O = nS ? '<span class="chead">רא״ש</span>' + join(s) : '';
      if (k < nR) O += '<span class="chead">רש״י</span>' + join(r.slice(k));
      return [I, O];
    };
    let fallback = null;
    for (const sc of OPT.scales) {
      let bestL = null;
      for (const cf of OPT.cfs) {
        for (const ratio of OPT.ratios) {
          const tot = cf * W;
          const wI = tot * ratio, wO = tot - wI;
          const run = (k) => {
            const [I, O] = mk(k);
            const L = layout(body, sc, gHtml, I, O, I ? wI : 0, O ? wO : 0, innerSide);
            return { L, k, I, O, wI: I ? wI : 0, wO: O ? wO : 0, sc };
          };
          const cand = [];
          if (nR === 0) cand.push(run(0));
          else {
            let lo = 0, hi = nR;
            for (let it = 0; it < 10 && hi - lo > 1; it++) {
              const m = (lo + hi) >> 1;
              const t = run(m);
              cand.push(t);
              if (t.L.hi > t.L.ho) hi = m; else lo = m;
            }
            cand.push(run(lo)); cand.push(run(hi)); cand.push(run(nR));
          }
          for (const t of cand) {
            if (t.k > 0 && t.k < nR && (t.k < 25 || nR - t.k < 25)) continue;
            if (t.L.h > P) continue;
            const diff = Math.abs(t.L.hi - t.L.ho);
            const both = t.I && t.O;
            const balanced = both ? diff <= 1.6 * t.L.lineH : (nR + nS < 50);
            const narrow = (t.I && t.wI < 22 * MM) || (t.O && t.wO < 22 * MM);
            const score = (t.L.closed ? 0 : 1000) + diff - t.L.h * 0.01 + Math.abs(t.wI - t.wO) * 0.35 + (narrow ? 400 : 0);
            if (balanced && t.L.closed) { if (!bestL || score < bestL.score) bestL = Object.assign(t, { score }); }
            const fs = score + (balanced ? 0 : 500) + (1.5 - sc) * 50;
            if (!fallback || fs < fallback.fs) fallback = Object.assign({}, t, { fs });
          }
        }
      }
      if (bestL) return bestL;
    }
    return fallback;
  }

  window.paginate = function () {
    const log = [];
    let carryR = [], carryS = [];
    for (let i = 0; i < PAGES.length; i++) {
      const pg = PAGES[i];
      const p = newPage();
      const body = p.querySelector('.body');
      const amudA = pg.amud.endsWith('.');
      const innerSide = amudA ? 'right' : 'left';
      let r = carryR.concat(pg.r), s = carryS.concat(pg.s);
      carryR = []; carryS = [];
      let B = best(body, innerSide, pg.g, r, s);
      if (!B) {
        let lo = 0, hi = s.length;
        while (hi - lo > 1) {
          const m = (lo + hi) >> 1;
          if (best(body, innerSide, pg.g, r, s.slice(0, m))) lo = m; else hi = m;
        }
        carryS = s.slice(lo); s = s.slice(0, lo);
        B = best(body, innerSide, pg.g, r, s);
        if (!B) {
          let lo2 = 0, hi2 = r.length;
          while (hi2 - lo2 > 1) {
            const m = (lo2 + hi2) >> 1;
            if (best(body, innerSide, pg.g, r.slice(0, m), s)) lo2 = m; else hi2 = m;
          }
          carryR = r.slice(lo2); r = r.slice(0, lo2);
          B = best(body, innerSide, pg.g, r, s);
        }
      }
      if (!B) { log.push(pg.amud + ' FAILED'); continue; }
      const L = layout(body, B.sc, join(pg.g), B.I, B.O, B.wI, B.wO, innerSide);
      const mi = p.querySelector('.mi'), mo = p.querySelector('.mo');
      if (!amudA) { mi.parentNode.insertBefore(mo, mi); }
      mi.innerHTML = pg.torah.length ? '<div class="mhead">תורה אור</div>' + pg.torah.map(x => '<div class="mitem">' + x + '</div>').join('') : '';
      mo.innerHTML = pg.gilyon.length ? '<div class="mhead">גליון הש״ס</div>' + pg.gilyon.map(x => '<div class="mitem">' + x + '</div>').join('') : '';
      p.querySelector('.mid').textContent = OPT.perek[pg.perek - 1] + ' חולין';
      const d = p.querySelector('.daf');
      d.textContent = pg.amud;
      d.classList.add(amudA ? 'l' : 'r');
      log.push([pg.amud, B.sc, Math.round(B.wI / MM), Math.round(B.wO / MM), Math.round(L.h / MM), Math.round((L.hi - L.ho) / MM), L.closed ? 'closed' : 'OPEN', r.length, s.length, carryR.length, carryS.length].join(' '));
    }
    return log;
  };
})();
