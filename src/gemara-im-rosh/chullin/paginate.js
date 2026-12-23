// Tzuras-hadaf paginator: Gemara center, Rashi on the binding side, Rosh on the outer side.
(function () {
  const G = DATA.G, R = DATA.R, S = DATA.S;
  const MM = 96 / 25.4;
  const INNER_W = 186; // mm, 210 - 2*12
  const GAP = 4;
  const CONFIGS = OPT.configs; // [g, rashi, rosh] in % of usable width
  const book = document.getElementById('book');

  function html(stream, a, b) {
    let out = [];
    for (let i = a; i < b; i++) {
      const t = stream[i];
      out.push(t.h);
    }
    return out.join(' ');
  }
  function fits(col, stream, a, b) {
    col.innerHTML = html(stream, a, b);
    return col.scrollHeight <= col.clientHeight + 0.5;
  }
  function maxFit(col, stream, a, limit) {
    if (a >= limit) return a;
    if (fits(col, stream, a, limit)) return limit;
    let lo = a, hi = limit; // lo fits, hi doesn't
    while (hi - lo > 1) {
      const m = (lo + hi) >> 1;
      if (fits(col, stream, a, m)) lo = m; else hi = m;
    }
    return lo;
  }
  function maxFitPrefix(col, prefix, cls, stream, a, limit) {
    const test = (b) => { col.innerHTML = prefix + '<div class="spill ' + cls + '"><span class="cont">המשך רש״י:</span> ' + html(stream, a, b) + '</div>'; return col.scrollHeight <= col.clientHeight + 0.5; };
    if (a >= limit) return a;
    if (!test(a + 1)) return a;
    if (test(limit)) return limit;
    let lo = a + 1, hi = limit;
    while (hi - lo > 1) { const m = (lo + hi) >> 1; if (test(m)) lo = m; else hi = m; }
    return lo;
  }
  function limitIdx(stream, from, gEnd) {
    let k = from;
    while (k < stream.length && stream[k].a < gEnd) k++;
    return k;
  }

  function makePage(pno, first) {
    const p = document.createElement('div');
    p.className = 'page';
    const odd = pno % 2 === 1;
    p.innerHTML =
      '<div class="hdr"><div class="side r"></div><div class="mid"></div><div class="side l"></div></div>' +
      (first ? '<div class="title">מסכת חולין</div>' : '') +
      '<div class="cols"></div><div class="pno">' + pno + '</div>';
    const cols = p.querySelector('.cols');
    const bodyH = 297 - 11 - 10 - 9 - 2.5 - (first ? 19 : 0) - 6; // mm
    const mk = (cls) => { const d = document.createElement('div'); d.className = 'col ' + cls; d.style.height = bodyH + 'mm'; return d; };
    const rc = mk('rcol'), gc = mk('gcol'), sc = mk('scol');
    // RTL flex: first child is on the right.
    // odd page (recto, left-hand page): binding is on its right -> Rashi right.
    if (odd) { cols.append(rc, gc, sc); } else { cols.append(sc, gc, rc); }
    book.appendChild(p);
    return { p, rc, gc, sc };
  }
  function setWidths(pg, cfg) {
    const two = cfg[2] === 0;
    pg.sc.style.display = two ? 'none' : '';
    const usable = INNER_W - (two ? 1 : 2) * GAP;
    pg.gc.style.width = (usable * cfg[0] / 100) + 'mm';
    pg.rc.style.width = (usable * cfg[1] / 100) + 'mm';
    pg.sc.style.width = (usable * cfg[2] / 100) + 'mm';
  }

  function tryConfig(pg, cfg, gi, ri, si) {
    setWidths(pg, cfg);
    const three = cfg[2] !== 0;
    const gMax = maxFit(pg.gc, G, gi, G.length);
    // lay out everything for a given gEnd; returns placement
    function layout(gEnd) {
      const rLim = limitIdx(R, ri, gEnd), sLim = limitIdx(S, si, gEnd);
      const L = { gEnd, rLim, sLim };
      L.rCol = maxFit(pg.rc, R, ri, rLim);
      L.sCol = three ? maxFit(pg.sc, S, si, sLim) : si;
      L.sExtra = ''; L.gExtra = ''; L.spillN = 0;
      let r = L.rCol, s = L.sCol;
      // Rashi continues at the bottom of the Rosh column if the Rosh is done
      if (r < rLim && three && s === sLim) {
        const pre = html(S, si, s);
        const e = maxFitPrefix(pg.sc, pre, 'sp-r', R, r, rLim);
        if (e > r) { L.sExtra = '<div class="spill sp-r"><span class="cont">המשך רש״י:</span> ' + html(R, r, e) + '</div>'; L.spillN += e - r; r = e; }
      }
      const gHtml = html(G, gi, gEnd);
      if (gEnd < gMax) {
        let pre = gHtml;
        if (s < sLim && three) {
          const e = maxFitPrefix(pg.gc, pre, 'sp-s', S, s, sLim);
          if (e > s) { L.spillN += e - s; const h = '<div class="spill sp-s"><span class="cont">המשך הרא״ש:</span> ' + html(S, s, e) + '</div>'; L.gExtra += h; pre += h; s = e; }
        }
        if (r < rLim) {
          const e = maxFitPrefix(pg.gc, pre, 'sp-r', R, r, rLim);
          if (e > r) { L.spillN += e - r; const h = '<div class="spill sp-r"><span class="cont">המשך רש״י:</span> ' + html(R, r, e) + '</div>'; L.gExtra += h; pre += h; r = e; }
        }
      }
      L.rEnd = r; L.sEnd = s;
      L.ok = (r === rLim) || (R[r].a >= gEnd - OPT.tail && r > ri);
      L.tailN = rLim - r;
      return L;
    }
    let L = layout(gMax);
    if (!L.ok) {
      let lo = gi, hi = gMax, best = layout(gi);
      if (best.ok) {
        while (hi - lo > 1) {
          const m = (lo + hi) >> 1;
          const t = layout(m);
          if (t.ok) { lo = m; best = t; } else hi = m;
        }
      }
      L = best;
    }
    let lag = 0;
    for (let k = L.sEnd; k < S.length && S[k].a < gi; k++) lag++;
    let pend = 0;
    for (let k = L.sEnd; k < L.sLim; k++) pend++;
    let rlag = 0;
    for (let k = L.rEnd; k < R.length && R[k].a < gi; k++) rlag++;
    L.score = (L.gEnd - gi) * 1.0 + (L.rEnd - ri) * 0.55 + (L.sEnd - si) * 0.6 - lag * 2.5 - rlag * 2 - pend * 0.7 - L.spillN * 0.35 - L.tailN * 0.3;
    L.cfg = cfg;
    return L;
  }

  window.paginate = function () {
    let gi = 0, ri = 0, si = 0, pno = OPT.startPage || 1;
    let prevCfg = null;
    const log = [];
    let guard = 0;
    while ((gi < G.length || ri < R.length || si < S.length) && guard++ < 2000) {
      const first = pno === (OPT.startPage || 1) && OPT.title;
      const pg = makePage(pno, first);
      let best = null;
      for (const cfg of CONFIGS) {
        const r = tryConfig(pg, cfg, gi, ri, si);
        if (prevCfg && cfg === prevCfg) r.score += 6;
        if (!best || r.score > best.score) best = r;
      }
      // render best
      setWidths(pg, best.cfg);
      pg.gc.innerHTML = html(G, gi, best.gEnd) + best.gExtra;
      pg.rc.innerHTML = html(R, ri, best.rCol);
      pg.sc.innerHTML = html(S, si, best.sCol) + best.sExtra;
      if (best.gEnd === gi && best.rEnd === ri && best.sEnd === si) { log.push('stuck at ' + gi); break; }
      // header
      const a0 = G[Math.min(gi, G.length - 1)], a1 = G[Math.min(G.length - 1, Math.max(gi, best.gEnd - 1))];
      const amA = a0.amud, amB = a1.amud;
      const per = OPT.perek[a0.perek - 1];
      const odd = pno % 2 === 1;
      const dafTxt = 'דף ' + amA + (amB !== amA ? ' – ' + amB : '');
      pg.p.querySelector('.mid').textContent = per;
      pg.p.querySelector(odd ? '.side.l' : '.side.r').textContent = dafTxt;
      pg.p.querySelector(odd ? '.side.r' : '.side.l').textContent = 'חולין';
      log.push([pno, best.cfg.join('/'), gi, best.gEnd, ri, best.rEnd, si, best.sEnd].join(' '));
      gi = best.gEnd; ri = best.rEnd; si = best.sEnd; prevCfg = best.cfg;
      pno++;
    }
    return log;
  };
})();
