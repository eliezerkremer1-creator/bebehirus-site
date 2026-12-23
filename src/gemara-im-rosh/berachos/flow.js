// Continuous Vilna-style typesetting: fixed letter sizes, every page full.
// Gemara in the middle; Rashi on the binding side, Rosh on the outer side.
// Both commentaries start 4 lines above the Gemara. A commentary longer than the Gemara wraps
// under it (half width); a commentary that runs out lets the Gemara widen beneath it.
(function () {
  const MM = 96 / 25.4;
  const W = OPT.W * MM, P = OPT.P * MM, GAP = 2.4 * MM, VGAP = 0.8 * MM;
  const LC = OPT.comPt * OPT.comLH * 96 / 72;   // commentary line height (px)
  const CWH = 6.6 * 1.05 * 96 / 72;   // catchword line height (px)
  const LG = OPT.gemPt * OPT.gemLH * 96 / 72;   // gemara line height (px)
  const T = OPT.topLines * LC + 0.35 * LC;
  let WR = OPT.comW * W, WS = OPT.comW * W;   // narrow commentary widths (Rashi / Rosh)
  const HALF = (W - GAP) / 2;
  const { G, R, S } = DATA;
  // a lone ':' token belongs to the word before it (no line may hold only the colon)
  for (const st of [R, S]) for (let i = st.length - 1; i > 0; i--) if (st[i].h.replace(/<[^>]*>/g, '').trim() === ':' ) { st[i - 1].h += ':'; st.splice(i, 1); }
  const book = document.getElementById('book');
  const HAD = []; G.forEach((t, i) => { if (t.h.indexOf('class="hadran"') >= 0) HAD.push(i); });
  const MINC = 70;
  const plain = (st, i) => { for (; i < st.length; i++) { const t = st[i].h.replace(/<sup[^>]*>.*?<\/sup>/g, '').replace(/<span class="(amk|tref|pfill|dref)"[^>]*>.*?<\/span>/g, '').replace(/<[^>]*>/g, '').trim(); if (t) return t.split(' ')[0]; } return ''; };
  const H = (st, a, b) => { const o = []; for (let i = a; i < b; i++) o.push(st[i].h); return o.join(' '); };
  const lim = (st, from, gEnd) => { let k = from; while (k < st.length && st[k].a < gEnd) k++; return k; };

  let body;
  function el(cls, css, html) {
    const d = document.createElement('div');
    d.className = cls; Object.assign(d.style, css); d.innerHTML = html; body.appendChild(d); return d;
  }
  // sides: innerSide 'right'|'left'
  // cfg: {gi,gEnd, rHtml, sHtml, mR, mS}  modes: 'wrap' | 'short' | 'none'
  function lastRatio(blk) {
    const ls = [], tw = document.createTreeWalker(blk, NodeFilter.SHOW_TEXT);
    for (let nd = tw.nextNode(); nd; nd = tw.nextNode()) { if (!nd.textContent.trim()) continue; const rg = document.createRange(); rg.selectNodeContents(nd);
      for (const r of rg.getClientRects()) { if (r.width < 1) continue; const y = Math.round(r.top); let o = ls.find(q => Math.abs(q.y - y) < 4); if (!o) { o = { y, a: r.left, b: r.right }; ls.push(o); } else { o.a = Math.min(o.a, r.left); o.b = Math.max(o.b, r.right); } } }
    ls.sort((p, q) => p.y - q.y);
    if (ls.length < 2) return 1;
    const la = ls[ls.length - 1], pr = ls[ls.length - 2];
    return (la.b - la.a) / Math.max(1, pr.b - pr.a);
  }
  function layout(cfg, innerSide) {
    body.innerHTML = '';
    const outerSide = innerSide === 'right' ? 'left' : 'right';
    const anyCom = cfg.mR !== 'none' || cfg.mS !== 'none';
    const top = anyCom ? T : 0;
    const res = { top };
    const WCk = { R: WR, S: WS };
    const bx = body.getBoundingClientRect();
    const endOf = (d) => { const r = d.querySelector('.endm').getBoundingClientRect(); return { x: r.left - bx.left, y: r.top - bx.top + 2, b: r.bottom - bx.top + 1 }; };
    const items = [[cfg.mR, innerSide, cfg.rHtml, 'R', cfg.mS], [cfg.mS, outerSide, cfg.sHtml, 'S', cfg.mR]];
    const wrapLast = (html) => {
      let i = html.length;
      while (true) {
        i = html.lastIndexOf(' ', i - 1);
        if (i < 0) break;
        const tail = html.slice(i + 1), gt = tail.indexOf('>'), lt = tail.indexOf('<');
        if (gt >= 0 && (lt < 0 || gt < lt)) continue;
        if (tail.replace(/<[^>]*>/g, '') === '') continue;
        break;
      }
      return html.slice(0, i + 1) + '<span class="endm">' + html.slice(i + 1) + '</span>';
    };
    // commentaries that end beside the gemara ("short": top lines reach the middle; "mid": a plain column below the top lines)
    const shortH = {};
    for (const [m, side, html, key, other] of items) {
      if (m !== 'short' && m !== 'mid') continue;
      const fl = side === 'right' ? 'left' : 'right';
      let d, zone;
      if (m === 'mid') {
        d = el('blk com', { [side]: '0px', width: WCk[key] + 'px', top: top + 'px' }, wrapLast(html));
        zone = () => WCk[key];
      } else {
        const bw = (other === 'none' || other === 'mid') ? W : HALF;
        d = el('blk com', { [side]: '0px', width: bw + 'px' },
          '<div style="float:' + fl + ';width:0;height:' + top + 'px"></div>' +
          '<div style="float:' + fl + ';clear:' + fl + ';width:' + (bw - WCk[key]) + 'px;height:' + P + 'px"></div>' + wrapLast(html));
        zone = (y) => y < top ? bw : WCk[key];
        d.style.height = '0px';
      }
      const e = endOf(d);
      shortH[key] = e.b; res['h' + key] = e.b;
      const avail = zone(e.y);
      res['x' + key] = side === 'right' ? W - avail : 0;
      res['f' + key] = (side === 'right' ? W - e.x : avail - e.x) / avail;
    }
    // gemara
    let sp = ''; const inset = {};
    for (const [m, side, html, key] of items) {
      if (m === 'none') continue;
      const hh = (m === 'short' || m === 'mid') ? Math.max(0, shortH[key] - top + VGAP + (cfg['c' + key] ? CWH : 0)) : (cfg.capH && cfg.capH[key] ? cfg.capH[key] : 100000);
      inset[side] = [WCk[key] + GAP, top + hh];
      sp += '<div class="sp" style="float:' + side + ';width:' + (WCk[key] + GAP) + 'px;height:' + hh + 'px"></div>';
    }
    const g = el('blk gem', { left: '0px', width: W + 'px', top: top + 'px' }, sp + wrapLast(cfg.gHtml));
    {
      const e = endOf(g);
      res.gBottom = e.b; const Hg0 = e.b - top;
      const ir = inset.right && e.y < inset.right[1] ? inset.right[0] : 0, il = inset.left && e.y < inset.left[1] ? inset.left[0] : 0;
      res.fG = (W - ir - e.x) / (W - ir - il);
      { // also compare the last line with the line above it (catches a short line under a widened gemara)
        const ls = [], rects = [];
        const tw = document.createTreeWalker(g, NodeFilter.SHOW_TEXT);
        for (let nd = tw.nextNode(); nd; nd = tw.nextNode()) { if (!nd.textContent.trim()) continue; const rg = document.createRange(); rg.selectNodeContents(nd); for (const r of rg.getClientRects()) rects.push(r); }
        for (const r of rects) { if (r.width < 1) continue; const y = Math.round(r.top); let L0 = ls.find(o => Math.abs(o.y - y) < LG * 0.4); if (!L0) { L0 = { y, a: r.left, b: r.right }; ls.push(L0); } else { L0.a = Math.min(L0.a, r.left); L0.b = Math.max(L0.b, r.right); } }
        ls.sort((p, q) => p.y - q.y);
        if (ls.length >= 2) { const la = ls[ls.length - 1], pr = ls[ls.length - 2]; const rt = (la.b - la.a) / Math.max(1, pr.b - pr.a); if (rt < res.fG) res.fG = rt; }
      }
      res.xG = il; res.inset = inset;
    }
    const Hg = res.gBottom - top;
    // commentaries that go on under the gemara
    const bothWrap = cfg.mR === 'wrap' && cfg.mS === 'wrap';
    const wd = {};
    for (const [m, side, html, key, other] of items) {
      if (m !== 'wrap') continue;
      const fl = side === 'right' ? 'left' : 'right';
      const bw = bothWrap ? HALF : W;
      const topW = (other === 'short' || bothWrap) ? bw - HALF : 0;
      const d = el('blk com', { [side]: '0px', width: bw + 'px' },
        '<div style="float:' + fl + ';width:' + topW + 'px;height:' + top + 'px"></div>' +
        '<div style="float:' + fl + ';clear:' + fl + ';width:' + (bw - WCk[key]) + 'px;height:' + (Hg + VGAP) + 'px"></div>' + wrapLast(html));
      wd[key] = d;
      const e = endOf(d);
      res['h' + key] = e.b;
      const avail = e.y < top ? bw - topW : (e.y < top + Hg + VGAP ? WCk[key] : bw);
      res['x' + key] = side === 'right' ? W - avail : 0;
      res['f' + key] = (side === 'right' ? W - e.x : avail - e.x) / avail;
      res['f' + key] = Math.min(res['f' + key], lastRatio(d));
    }
    if (bothWrap && Math.abs((res.hR || 0) - (res.hS || 0)) > LG * 0.5) {
      // the longer commentary goes on under the shorter one, across the whole width
      const Lk = res.hR > res.hS ? 'R' : 'S', Sk = Lk === 'R' ? 'S' : 'R';
      const it = items.find(x => x[3] === Lk), side = it[1], html = it[2], fl = side === 'right' ? 'left' : 'right';
      const hShort = res['h' + Sk] + VGAP + 2;
      if (hShort > top + Hg + VGAP) {
        const old = wd[Lk]; old.style.display = 'none';
        const d = el('blk com', { [side]: '0px', width: W + 'px' },
          '<div style="float:' + fl + ';width:' + (W - HALF) + 'px;height:' + top + 'px"></div>' +
          '<div style="float:' + fl + ';clear:' + fl + ';width:' + (W - WCk[Lk]) + 'px;height:' + (Hg + VGAP) + 'px"></div>' +
          '<div style="float:' + fl + ';clear:' + fl + ';width:' + (W - HALF) + 'px;height:' + (hShort - top - Hg - VGAP) + 'px"></div>' + wrapLast(html));
        const e = endOf(d);
        if (e.b > P) { d.remove(); old.style.display = ''; } else {
        old.remove();
        res['h' + Lk] = e.b;
        const avail = e.y < top ? HALF : (e.y < top + Hg + VGAP ? WCk[Lk] : (e.y < hShort ? HALF : W));
        res['x' + Lk] = side === 'right' ? W - avail : 0;
        res['f' + Lk] = Math.min((side === 'right' ? W - e.x : avail - e.x) / avail, lastRatio(d));
        }
      }
    }
    // a column meant to go under the gemara that stops beside it: let the gemara widen under it
    for (const k of ['R', 'S']) {
      if (cfg['m' + k] === 'wrap' && !(cfg.capH && cfg.capH[k]) && (res['h' + k] || 0) < res.gBottom - LG * 0.5 && (res['h' + k] || 0) > top) {
        const c2 = Object.assign({}, cfg, { capH: Object.assign({}, cfg.capH || {}, { [k]: res['h' + k] - top + VGAP + (cfg['c' + k] ? CWH : 0) }) });
        return layout(c2, innerSide);
      }
    }
    res.h = Math.max(res.gBottom, res.hR || 0, res.hS || 0);
    return res;
  }

  function tryModes(st, mR, mS, innerSide) {
    const { gi, ri, si } = st;
    let rCut = -1;
    const mk = (gEnd, sEnd) => {
      const rEnd = rCut >= 0 ? rCut : lim(R, ri, gEnd);
      return {
        gHtml: H(G, gi, gEnd),
        rHtml: H(R, ri, rEnd),
        sHtml: H(S, si, sEnd),
        mR: rEnd > ri ? mR : 'none',
        mS: sEnd > si ? mS : 'none',
        cR: rEnd > ri && rEnd < R.length,
        cS: sEnd > si && sEnd < S.length,
      };
    };
    // Rosh: in wrap mode, as much as fits in its block; in short mode, everything available
    const evalAt = (gEnd) => {
      rCut = -1;
      const rAll = lim(R, ri, gEnd);
      const sAll = lim(S, si, gEnd);
      let sAll2 = sAll; if (sAll - si > 0 && sAll - si < 14 && sAll < S.length) sAll2 = Math.max(sAll, lim(S, si, gEnd + 160));
      // keep enough Rosh in reserve so that every coming page until the next Rosh still has its 4 lines on top
      let reserve = 0;
      if (sAll < S.length) {
        const drought = Math.max(0, S[sAll].a - gEnd);
        reserve = Math.ceil(drought / OPT.gemPerPage) * OPT.minRosh;
        // from perek 6 on: no Rosh is held back for pages of the next perek
        if (G[gi] && HAD.some(h => h >= gi && h < S[sAll].a)) reserve = 0;
      }
      let sLim = Math.min(sAll, Math.max(si + Math.min(OPT.minRosh, sAll - si), sAll - reserve));
      if (sLim > si && sLim - si < 14) sLim = Math.min(Math.max(sAll2, sAll), si + 14);
      let cfg = mk(gEnd, sLim), L = layout(cfg, innerSide), sEnd = sLim;
      if (mS === 'wrap' && cfg.mS === 'wrap' && L.hS > P) {
        let lo = si, hi = sLim;
        while (hi - lo > 1) {
          const m = (lo + hi) >> 1;
          cfg = mk(gEnd, m); const t = layout(cfg, innerSide);
          if (t.hS <= P) lo = m; else hi = m;
        }
        sEnd = lo; cfg = mk(gEnd, sEnd); L = layout(cfg, innerSide);
      }
      if ((mS === 'short' || mS === 'mid') && cfg.mS === mS && L.hS > L.gBottom - LG * 0.8) {
        let lo = si, hi = sLim;
        while (hi - lo > 1) {
          const m = (lo + hi) >> 1;
          const c2 = mk(gEnd, m); const t = layout(c2, innerSide);
          if (t.hS <= t.gBottom - LG * 0.8) lo = m; else hi = m;
        }
        sEnd = lo; cfg = mk(gEnd, sEnd); L = layout(cfg, innerSide);
      }
      // Rashi that ends beside the gemara: what belongs to the last lines may wait for the top of the next page
      let rEnd = rAll;
      if (mR === 'short' && cfg.mR === 'short' && L.hR > L.gBottom - LG * 0.8) {
        let lo = Math.max(ri, rAll - OPT.maxRLag), hi = rAll;
        rCut = lo; let t0 = layout(mk(gEnd, sEnd), innerSide);
        if (lo > ri && t0.hR <= t0.gBottom - LG * 0.8) {
          while (hi - lo > 1) {
            const m = (lo + hi) >> 1;
            rCut = m; const t = layout(mk(gEnd, sEnd), innerSide);
            if (t.hR <= t.gBottom - LG * 0.8) lo = m; else hi = m;
          }
          rEnd = lo; rCut = lo;
        } else { rCut = -1; }
        cfg = mk(gEnd, sEnd); L = layout(cfg, innerSide);
      }
      const ok =
        L.gBottom <= P &&
        (cfg.mR !== 'wrap' || L.hR <= P) &&
        !(cfg.mR === "wrap" && gEnd >= G.length && rEnd >= R.length) &&   // last page: Rashi stays in its column
        (cfg.mR !== 'short' || L.hR <= L.gBottom - LG * 0.8) &&
        ((cfg.mS !== 'short' && cfg.mS !== 'mid') || L.hS <= L.gBottom - LG * 0.8) &&
        (cfg.mS !== 'wrap' || L.hS <= P);
      if (OPT.debug && !ok && mR === 'short' && mS === 'short' && gEnd - gi < 60) (window.__why = window.__why || []).push([gEnd - gi, cfg.mR, cfg.mS, Math.round(L.gBottom), Math.round(L.hR || 0), Math.round(L.hS || 0), rEnd - ri, sEnd - si, rAll - ri, sAll - si, WR, WS].join(' '));
      return { ok, L, cfg, gEnd, sEnd, rEnd };
    };
    // from perek 6 on: the Gemara does not pass the end of its perek while that perek's Rosh is still waiting
    const run = (GL) => {
    let lo = gi, hi = GL, best = null;
    // exponential / binary search for the largest gEnd that still fits
    let step = 40, x = gi + 1;
    while (x <= GL) { const t = evalAt(x); if (!t.ok) { if (x - gi > 280) { hi = x; break; } } else { best = t; lo = x; } x += step; step *= 2; }
    if (x > GL) { const t = evalAt(GL); if (t.ok && (GL < G.length || (t.sEnd >= S.length && t.rEnd >= R.length))) return t; hi = t.ok ? Math.max(gi + 1, GL - 120) : GL; if (t.ok && lo >= hi) lo = gi; }
    while (hi - lo > 1) {
      const m = (lo + hi) >> 1;
      const t = evalAt(m);
      if (t.ok) { lo = m; best = t; } else hi = m;
    }
    if (best) {
      const hd = HAD.find(i => i >= best.gEnd);
      if (hd !== undefined && hd - best.gEnd > 0 && hd - best.gEnd < MINC && hd - MINC > gi + 30) {
        const t = evalAt(hd - MINC);
        if (t.ok) best = t;
      }
    }
      return best;
    };
    let GLc = G.length, hdc;
    if (G[gi]) { const hd = HAD.find(i => i >= gi); if (hd !== undefined && hd > gi && si < S.length && S[si].a < hd) { GLc = Math.max(gi + 1, hd + 1); hdc = hd; } }
    if (hdc !== undefined && hdc - gi < 700) {
      // the perek's Rosh ends on this page: the next perek may begin on it
      const u = run(G.length);
      if (u && u.gEnd > hdc + 1 && (u.sEnd >= S.length || S[u.sEnd].a >= hdc)) return u;
    }
    return run(GLc);
  }

  function fullness(t) {
    const L = t.L, c = t.cfg;
    let worst = 0;
    const gap = (h) => Math.max(0, P - h);
    if (c.mR === 'wrap') worst = Math.max(worst, gap(L.hR));
    if (c.mS === 'wrap') worst = Math.max(worst, gap(L.hS));
    if (c.mR !== 'wrap' && c.mS !== 'wrap') worst = Math.max(worst, gap(L.gBottom));
    if ((c.mR === 'short' || c.mS === 'short') && !(c.mR === 'wrap' || c.mS === 'wrap')) worst = Math.max(worst, gap(L.gBottom));
    return worst;
  }

  const HEB = (n) => {
    const ones = ['', 'א', 'ב', 'ג', 'ד', 'ה', 'ו', 'ז', 'ח', 'ט'], tens = ['', 'י', 'כ', 'ל', 'מ', 'נ', 'ס', 'ע', 'פ', 'צ'], hund = ['', 'ק', 'ר', 'ש', 'ת'];
    let s = hund[Math.floor(n / 100)] || ''; n %= 100;
    if (n === 15) return s + 'טו'; if (n === 16) return s + 'טז';
    return s + tens[Math.floor(n / 10)] + ones[n % 10];
  };

  window.__dbg = { layout, H, lim, setW: (a, b) => { WR = a; WS = b; }, setBody: (b) => { body = b; }, get W() { return [WR, WS]; } };
  window.fillK = function (K) {
    document.querySelectorAll('.mo').forEach(mo => {
      const items = JSON.parse(mo.dataset.sm || '[]').filter(k => K[k]).map(k => '<div class="mitem"><b>' + k.split(':')[1] + '</b> ' + K[k] + '</div>');
      mo.innerHTML = items.length ? '<div class="mhead">קיצור פסקי הרא״ש</div>' + items.join('') : '';
    });
  };
  window.paginate = function () {
    const log = [];
    let st = OPT.start ? { gi: OPT.start[0], ri: OPT.start[1], si: OPT.start[2] } : { gi: 0, ri: 0, si: 0 };
    let pno = OPT.start ? OPT.start[3] : 0;
    const pEnd = OPT.maxPages ? pno + OPT.maxPages : 1e9;
    while (st.gi < G.length || st.ri < R.length || st.si < S.length) {
      if (pno > 500 || pno >= pEnd) break;
      const p = document.createElement('div');
      p.className = 'page';
      p.innerHTML = '<div class="hdr"><div class="lab li"></div><div class="mid"></div><div class="lab lo"></div><div class="daf"></div></div>' +
        '<div class="row"><div class="marg mi"></div><div class="body"></div><div class="marg mo"></div></div>';
      book.appendChild(p);
      body = p.querySelector('.body');
      const dafN = 2 + Math.floor(pno / 2), amudA = pno % 2 === 0;
      const innerSide = amudA ? 'right' : 'left';
      if (OPT.padI) { p.style.paddingRight = (innerSide === 'right' ? OPT.padI : OPT.padO) + 'mm'; p.style.paddingLeft = (innerSide === 'right' ? OPT.padO : OPT.padI) + 'mm'; }
      let best = null, bestF = 1e9;
      const tryWidths = (list) => {
      for (const [fr, fs] of list)
      for (const [mR, mS] of [['wrap', 'wrap'], ['wrap', 'short'], ['short', 'wrap'], ['short', 'short'], ['wrap', 'mid'], ['short', 'mid']]) {
        if (fr < fs) continue;
        WR = fr * W; WS = fs * W;
        const t = tryModes(st, mR, mS, innerSide);
        if (t) { t.WR = WR; t.WS = WS; }
        if (OPT.debug && (!t || t.gEnd <= st.gi)) log.push(['null', mR, mS, fr, fs, t ? t.gEnd : 'x'].join(' '));
        if (!t || t.gEnd <= st.gi && st.gi < G.length) continue;
        const f = fullness(t);
        // Rosh lag: Rosh anchored before this page's gemara that still is not placed
        let lag = 0; for (let k = t.sEnd; k < S.length && S[k].a < st.gi; k++) lag++;
        const gN = t.gEnd - st.gi;
        const nS = t.sEnd - st.si;
        if (t.cfg.mS === 'mid' && nS > OPT.midMax) continue;
        if (OPT.debug) log.push(['pre', mR, mS, fr, fs, t.gEnd, t.cfg.mR, t.cfg.mS, Math.round(t.L.hS||0), nS].join(' '));
        if (t.cfg.mS === 'short' && t.L.hS < T + 3 * LC) continue;
        const open_ = (t.cfg.mR === 'wrap' && t.L.hR < t.L.gBottom + LC * 0.5) || (t.cfg.mS === 'wrap' && t.L.hS < t.L.gBottom + LC * 0.5);
        const rLag = lim(R, st.ri, t.gEnd) - t.rEnd;
        const score = (open_ ? 600 : 0) + rLag * 0.25 + f + lag * 0.15 + (st.gi < G.length ? Math.max(0, 230 - gN) * 0.12 : 0) + (t.cfg.mS === 'none' && st.si < S.length ? 300 : 0) + (t.cfg.mR === 'none' ? 300 : 0) + Math.abs(t.WR - t.WS) / MM * 0.3 + (Math.abs(t.WR + t.WS - 2 * OPT.comW * W) / MM) * 0.3;
        // a commentary that still continues must not stop just a few lines above the foot of the gemara
        { const nearS = (t.cfg.mS === 'short' || t.cfg.mS === 'mid') && t.sEnd < S.length && t.L.gBottom - (t.L.hS || 0) < LG * 7;
          const nearR = (t.cfg.mR === 'short' || t.cfg.mR === 'mid') && t.rEnd < R.length && t.L.gBottom - (t.L.hR || 0) < LG * 7;
          if (nearS || nearR) t.pen = 500; }
        // no commentary piece of only a few words on a page (put them on the page before, or carry a full line)
        for (const k of ['R', 'S']) { const n = k === 'R' ? t.rEnd - st.ri : t.sEnd - st.si, tot = k === 'R' ? R.length : S.length, e0 = k === 'R' ? t.rEnd : t.sEnd;
          if (t.cfg['m' + k] !== 'none' && n > 0 && n < 14 && e0 < tot) t.pen = (t.pen || 0) + 100; }
        // a commentary set to go under the gemara must not stop beside it (that leaves a blank instead of widening the gemara)
        for (const k of ['R', 'S']) if (t.cfg['m' + k] === 'wrap' && (t.L['h' + k] || 0) < t.L.gBottom - LG * 0.8) t.pen = (t.pen || 0) + 800;
        // like a regular daf: Rashi does not spread under the gemara across the Rosh side
        if (OPT.noRashiFull && t.cfg.mR === 'wrap' && t.cfg.mS !== 'wrap') t.pen = (t.pen || 0) + OPT.noRashiFull;
        if (OPT.debug) log.push(['cand', mR, mS, fr, fs, 'score', Math.round(score), 'f', Math.round(f), 'open', open_, 'rLag', rLag, 'gN', gN, 'g/r/s', Math.round(t.L.gBottom), Math.round(t.L.hR||0), Math.round(t.L.hS||0), t.cfg.mR, t.cfg.mS].join(' '));
        if (score + (t.pen || 0) < bestF - 0.5) { bestF = score + (t.pen || 0); best = t; }
      }
      };
      tryWidths(OPT.widths);
      if (!best) tryWidths(OPT.widths2);
      if (!best) { log.push('STUCK ' + JSON.stringify(st)); break; }
      WR = best.WR; WS = best.WS;
      // every column must end on a full line: a short last line moves on to the next page
      const trimEnd = (get, a, b, maxN, lh) => {
        if (b - a < 12 || b >= maxN) return b;
        const [hb, fb] = get(b);
        if (fb >= 0.82) return b;
        let lo = a, hi = b;
        while (hi - lo > 1) { const m = (lo + hi) >> 1; if (get(m)[0] < hb - lh / 2) lo = m; else hi = m; }
        if (get(lo)[1] < 0.82 && !HAD.some(h => h <= b + 1 && h > b - 15)) { for (let n = b - 1; n > Math.max(a + 6, b - 60); n--) { const r = get(n); if (r[1] >= 0.82) return n; } }
        return lo;
      };
      let cfg = best.cfg, gEnd = best.gEnd, rEnd = best.rEnd, sEnd = best.sEnd;
      const dbg0 = [gEnd, rEnd, sEnd, Math.round(best.L.gBottom), Math.round(best.L.hR || 0), Math.round(best.L.hS || 0)].join('/');
      const mkc = () => ({ gHtml: H(G, st.gi, gEnd), rHtml: H(R, st.ri, rEnd), sHtml: H(S, st.si, sEnd), mR: cfg.mR, mS: cfg.mS, cR: rEnd > st.ri && rEnd < R.length, cS: sEnd > st.si && sEnd < S.length });
      const trimR = () => { if (cfg.mR !== 'none' && rEnd < R.length) rEnd = trimEnd((n) => { const c = mkc(); c.rHtml = H(R, st.ri, n); const l = layout(c, innerSide); return [l.hR, l.fR]; }, st.ri, rEnd, R.length, LC); };
      const trimS = () => { if (cfg.mS !== 'none' && sEnd < S.length) sEnd = trimEnd((n) => { const c = mkc(); c.sHtml = H(S, st.si, n); const l = layout(c, innerSide); return [l.hS, l.fS]; }, st.si, sEnd, S.length, LC); };
      const trimG = () => {
        if (gEnd < G.length && HAD.indexOf(gEnd) < 0) {
          gEnd = trimEnd((n) => { const c = mkc(); c.gHtml = H(G, st.gi, n); const l = layout(c, innerSide); return [l.gBottom, l.fG]; }, st.gi, gEnd, G.length, LG);
          rEnd = Math.min(rEnd, lim(R, st.ri, gEnd)); sEnd = Math.min(sEnd, lim(S, st.si, gEnd + 30));
        }
        if (gEnd > st.gi && gEnd < best.gEnd && HAD.indexOf(gEnd) >= 0) gEnd++;   // the hadran closes its perek on this page
      };
      // order of dependence: columns that stand beside the gemara first, then the gemara, then what wraps under it
      for (let round = 0; round < 20; round++) {
        const before = gEnd + ',' + rEnd + ',' + sEnd;
        if (cfg.mS === 'short' || cfg.mS === 'mid') trimS();
        if (cfg.mR === 'short') trimR();
        trimG();
        if (cfg.mR === 'wrap') trimR();
        if (cfg.mS === 'wrap') trimS();
        if (before === gEnd + ',' + rEnd + ',' + sEnd) break;
      }
      // top up: whatever reaches the foot of the page takes as many more words as still fit with a full last line
      {
        const topUp = (cur, maxN, get, lim_) => {
          let keep = cur;
          for (let n = cur + 1; n <= maxN; n++) { const [h, f] = get(n); if (h > lim_) break; if (f >= 0.82) keep = n; }
          return keep;
        };
        const noWrap = cfg.mR !== 'wrap' && cfg.mS !== 'wrap';
        const hd = HAD.find(i => i >= gEnd);
        if (noWrap && gEnd < G.length && HAD.indexOf(gEnd) < 0) {
          const l0 = layout(mkc(), innerSide);
          if (P - l0.gBottom > LG * 0.8) {
            let mx = Math.min(G.length, gEnd + 90); if (hd !== undefined) mx = Math.min(mx, hd - MINC > gEnd ? hd - MINC : gEnd);
            { const rw = lim(R, st.ri, gEnd); if (rw < R.length && rw - rEnd <= 14) mx = Math.min(mx, Math.max(gEnd, R[rw].a)); }   // no gemara whose Rashi is not on the page
            gEnd = topUp(gEnd, mx, (n) => { const c = mkc(); c.gHtml = H(G, st.gi, n); const l = layout(c, innerSide); return [l.gBottom, l.fG]; }, P);
          }
        }
        if (cfg.mR === 'wrap' && rEnd < R.length) {
          const l0 = layout(mkc(), innerSide);
          if (false && P - l0.hR > LC * 0.8) rEnd = topUp(rEnd, Math.min(lim(R, st.ri, gEnd + 110), rEnd + 160), (n) => { const c = mkc(); c.rHtml = H(R, st.ri, n); const l = layout(c, innerSide); return [l.hR, l.fR]; }, P);
        }
        if (cfg.mS === 'wrap' && sEnd < S.length) {
          const l0 = layout(mkc(), innerSide);
          if (P - l0.hS > LC * 0.8) sEnd = topUp(sEnd, Math.min(lim(S, st.si, gEnd + 110), sEnd + 160), (n) => { const c = mkc(); c.sHtml = H(S, st.si, n); const l = layout(c, innerSide); return [l.hS, l.fS]; }, P);
        }
      }
      // a few Rosh words left over before the next Rosh: keep them on this page rather than alone on the next one
      if (cfg.mS !== 'none') {
        const sCap = lim(S, st.si, gEnd + 30);
        if (sCap > sEnd && sCap - sEnd < 14) {
          const keepS = sEnd; sEnd = sCap;
          const l = layout(mkc(), innerSide);
          const okS = (cfg.mS === 'wrap') ? l.hS <= P : l.hS <= l.gBottom - LG * 0.8;
          if (OPT.debug) log.push('tailS ' + keepS + '->' + sCap + ' hS ' + Math.round(l.hS) + ' gB ' + Math.round(l.gBottom) + ' ok ' + okS);
          if (!okS || l.gBottom > P) sEnd = keepS;
        }
      }
      // a commentary column that ends beside the gemara comes down as far as it can without moving the gemara
      if ((cfg.mS === 'short' || cfg.mS === 'mid') && sEnd < S.length) {
        const base = layout(mkc(), innerSide);
        const sMax = Math.min(lim(S, st.si, gEnd), sEnd + 45);
        let keep = sEnd;
        for (let n = sEnd + 1; n <= sMax; n++) {
          const c = mkc(); c.sHtml = H(S, st.si, n);
          const l = layout(c, innerSide);
          if (Math.abs(l.gBottom - base.gBottom) > 1 || Math.abs(l.fG - base.fG) > 0.01 || Math.abs((l.hR || 0) - (base.hR || 0)) > 1 || l.hS > l.gBottom - LG * 0.8) break;
          if (l.fS >= 0.82) keep = n;
        }
        sEnd = keep;
      }
      // last check: the gemara's last line on the page must be full; otherwise its last words go on to the next page
      if (gEnd < G.length && HAD.indexOf(gEnd) < 0 && !HAD.some(h => h <= gEnd + 1 && h > gEnd - 15)) {
        let l = layout(mkc(), innerSide);
        if (l.fG < 0.82) {
          const g0 = gEnd;
          for (let n = gEnd - 1; n > Math.max(st.gi + 20, g0 - 40); n--) {
            gEnd = n; rEnd = Math.min(rEnd, lim(R, st.ri, gEnd)); 
            l = layout(mkc(), innerSide);
            if (l.fG >= 0.82) break;
          }
          if (l.fG < 0.82) gEnd = g0;
          if (OPT.debug) log.push('final full-line fix ' + g0 + '->' + gEnd);
        }
      }
      let fitR = false, fitS = false;
      for (let k = 0; k < 400; k++) {
        const l = layout(mkc(), innerSide);
        if ((l.hR || 0) > P && rEnd > st.ri + 1) { rEnd--; fitR = true; continue; }
        if ((l.hS || 0) > P && sEnd > st.si + 1) { sEnd--; fitS = true; continue; }
        if (l.gBottom > P && gEnd > st.gi + 20) { gEnd--; rEnd = Math.min(rEnd, lim(R, st.ri, gEnd)); continue; }
        if (k && OPT.debug) log.push('fit trim ' + k);
        break;
      }
      if (fitR) trimR(); if (fitS) trimS();
      best.cfg = cfg = mkc(); best.gEnd = gEnd; best.sEnd = sEnd; best.rEnd = rEnd;
      const L = layout(best.cfg, innerSide);
      {
        const bx = body.getBoundingClientRect();
        body.querySelectorAll('.gem .pfill').forEach(pf => {
          const r = pf.getBoundingClientRect(), y = r.top - bx.top;
          const le = (L.inset.left && y < L.inset.left[1]) ? L.inset.left[0] : 0;
          const w = (r.left - bx.left) - le - 1.5;
          if (w > 0) pf.style.width = w + 'px';
        });
      }
      (window.__pg = window.__pg || []).push({ cfg: best.cfg, WR, WS, innerSide, st: Object.assign({}, st), gEnd: best.gEnd, rEnd: best.rEnd, sEnd: best.sEnd });
      {
        const gemEl0 = body.querySelector('.gem'), coms = [...body.querySelectorAll('.com')];
        if (gemEl0 && best.gEnd < G.length && HAD.indexOf(best.gEnd) < 0 && (L.fG === undefined || L.fG >= 0.7)) gemEl0.classList.add('jl');
        // the commentary blocks were created in the order: short/mid ones (Rashi, Rosh), gemara, wrapping ones (Rashi, Rosh)
        const order = [];
        if (best.cfg.mR === 'short') order.push('R');
        if (best.cfg.mS === 'short' || best.cfg.mS === 'mid') order.push('S');
        if (best.cfg.mR === 'wrap') order.push('R');
        if (best.cfg.mS === 'wrap') order.push('S');
        coms.forEach((c, i) => { const k = order[i]; const endsPar = (st0, e) => e > 0 && /:\s*$/.test(st0[e - 1].h.replace(/<[^>]*>/g, '')); if ((k === 'R' && best.rEnd < R.length && !endsPar(R, best.rEnd)) || (k === 'S' && best.sEnd < S.length && !endsPar(S, best.sEnd))) c.classList.add('jl'); });
      }
      // header & margins
      const mi = p.querySelector('.mi'), mo = p.querySelector('.mo');
      if (!amudA) { const row = mi.parentNode; row.insertBefore(mo, row.firstChild); row.appendChild(mi); }
      const li = p.querySelector('.li'), lo = p.querySelector('.lo');
      li.style[innerSide] = (OPT.margW + 2.6) + 'mm'; lo.style[innerSide === 'right' ? 'left' : 'right'] = (OPT.margW + 2.6) + 'mm';
      {
        const c = best.cfg, both = c.mR === 'wrap' && c.mS === 'wrap';
        const outerSide = innerSide === 'right' ? 'left' : 'right';
        const spanW = (m, own, other, otherW) => (other === 'none' || other === 'mid') ? W : HALF;
        if (c.mR === 'wrap' || c.mR === 'short') el('clab', { [innerSide]: '0px', width: WR + 'px' }, 'רש״י');
        if (c.mS !== 'none') el('clab', { [outerSide]: '0px', width: WS + 'px' }, 'רא״ש');
      }
      {
        // catchwords: the first word of the next page under each column that reaches the foot of the page
        const c = best.cfg;
        const add = (txt, x, y, cls) => { if (txt) el('cw ' + cls, { left: x + 'px', top: (y + 0.5) + 'px' }, txt); };
        if (best.gEnd < G.length && L.gBottom > P - LG * 1.3) add(plain(G, best.gEnd), L.xG, L.gBottom, 'cwg');
        if (c.mR !== 'none' && best.rEnd < R.length) add(plain(R, best.rEnd), L.xR, L.hR, 'cwc');
        if (c.mS !== 'none' && best.sEnd < S.length && S[best.sEnd].a <= best.gEnd + 200) add(plain(S, best.sEnd), L.xS, L.hS, 'cwc');
      }
      const letters = 'אבגדהוזחטיכלמנסעפצקרשת';
      let n = 0; const tor = [], gil = [];
      for (let i = st.gi; i < best.gEnd; i++) {
        if (G[i].to) tor.push('<b>' + letters[n % 22] + ')</b> ' + G[i].to), n++;
      }
      // letter the markers in the gemara on this page
      let k = 0;
      const gemEl = body.querySelector('.gem');
      gemEl.querySelectorAll('sup.tom').forEach(s => { s.textContent = '(' + letters[k++ % 22] + ')'; });
      mi.innerHTML = tor.length ? '<div class="mhead">תורה אור</div>' + tor.map(x => '<div class="mitem">' + x + '</div>').join('') : '';
      { const sms = []; for (let i = st.si; i < best.sEnd; i++) if (S[i].sm) sms.push(S[i].sm); mo.dataset.sm = JSON.stringify(sms); { let tx = ''; for (let i = st.si; i < best.sEnd; i++) tx += S[i].h.replace(/<[^>]*>/g, '') + ' '; mo.dataset.st = tx.replace(/[^א-ת]/g, ''); } mo.classList.add('mo'); mi.classList.add('mi');
        const refs = []; for (let i = st.gi; i < best.gEnd; i++) if (G[i].to) refs.push((G[i].to.match(/\[(.*?)\]/) || [])[1]); mi.dataset.refs = JSON.stringify(refs); }
      const a0 = G[Math.min(st.gi, G.length - 1)];
      p.querySelector('.mid').textContent = OPT.perek[a0.perek - 1] + ' ברכות';
      const d = p.querySelector('.daf');
      d.textContent = HEB(dafN) + (amudA ? '.' : ':');
      d.classList.add(amudA ? 'l' : 'r');
      log.push([HEB(dafN) + (amudA ? '.' : ':'), best.cfg.mR, best.cfg.mS, Math.round(WR/MM), Math.round(WS/MM), Math.round(bestF / MM), st.gi, best.gEnd, G[st.gi] ? G[st.gi].amud : '', best.sEnd - st.si, best.rEnd - st.ri, '| st', st.gi, st.ri, st.si, pno, '| sel', dbg0, '| fin', [best.gEnd, best.rEnd, best.sEnd, Math.round(L.gBottom), Math.round(L.hR || 0), Math.round(L.hS || 0)].join('/'), 'P', Math.round(P)].join(' '));
      st = { gi: best.gEnd, ri: best.rEnd, si: best.sEnd };
      pno++;
    }
    return log;
  };
})();
