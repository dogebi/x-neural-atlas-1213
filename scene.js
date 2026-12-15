/* Section 03 — interactive reconstruction of the Neural Atlas Model view.
   A canvas-2D, schema-free, single-file scene: 40 decoder layer plates, a token
   pulse walking the stack, an orbit-able camera and a Token inspector whose
   vector / next-token probabilities follow the token on the timeline.
   Schematic reconstruction of the app screen — not a frame of the clip. */
(function () {
  'use strict';
  var canvas = document.getElementById('scene-canvas');
  if (!canvas) return;
  var DPR_ = function () { return Math.min(window.devicePixelRatio || 1, 2); };
  var str = window.SCENE_STR || {};
  var TOKENS = window.SCENE_TOKENS || ['The', 'quick', 'brown', 'fox', 'jumps', 'over', 'the'];
  var PROBS = window.SCENE_PROBS || {};
  var IDS = window.SCENE_IDS || {};
  var reduced = !!(window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches);

  /* ---------- scene geometry ---------- */
  var N = 40, SPAN = 1.2;
  var layerX = function (i) { return (i - 19.5) * SPAN; };
  var EMBED_X = -26.4, HEAD_X = 26.4, PLATE_H = 11.0, PLATE_W = 6.4;
  var STOPS = [
    [0.00, [84, 217, 194]],   /* cyan   */
    [0.18, [88, 224, 138]],   /* green  */
    [0.42, [63, 141, 255]],   /* blue   */
    [0.68, [138, 107, 255]],  /* violet */
    [0.88, [198, 107, 255]],  /* magenta*/
    [1.00, [233, 185, 105]]   /* gold   */
  ];
  function ramp(t) {
    t = Math.max(0, Math.min(1, t));
    for (var i = 1; i < STOPS.length; i++) {
      if (t <= STOPS[i][0]) {
        var a = STOPS[i - 1], b = STOPS[i];
        var k = (t - a[0]) / Math.max(1e-6, b[0] - a[0]);
        return [0, 1, 2].map(function (c) { return Math.round(a[1][c] + (b[1][c] - a[1][c]) * k); });
      }
    }
    return STOPS[STOPS.length - 1][1];
  }
  function rgba(c, a) { return 'rgba(' + c[0] + ',' + c[1] + ',' + c[2] + ',' + a + ')'; }
  function mixC(a, b, k) { return [0, 1, 2].map(function (c) { return Math.round(a[c] + (b[c] - a[c]) * k); }); }
  function blend(c, w, k) { return c.map(function (v, i) { return Math.round(v + (255 - v) * k); }); }
  function kindOf(i) { return i >= 30 ? 'sa' : 'gdn'; }
  function colorOfPlate(seq) {
    if (seq < 0) return [86, 217, 208];
    if (seq >= N) return [233, 185, 105];
    return ramp(seq / (N - 1));
  }

  /* deterministic per-layer value sheet texture (28 x 16 cells) */
  function rng(seed) {
    var s = seed >>> 0;
    return function () {
      s = (s * 1664525 + 1013904223) >>> 0;
      return s / 4294967296;
    };
  }
  var TEX_W = 28, TEX_H = 16;
  var TEX = [];
  for (var li = 0; li < N; li++) {
    var tcv = document.createElement('canvas');
    tcv.width = TEX_W; tcv.height = TEX_H;
    var tctx = tcv.getContext('2d');
    var R = rng(li * 7919 + 17);
    var base = colorOfPlate(li);
    for (var yy = 0; yy < TEX_H; yy++) {
      for (var xx = 0; xx < TEX_W; xx++) {
        var v = R();
        v = v * v * 0.75 + R() * 0.25;
        var c = blend(base, 255, v * 0.45);
        tctx.fillStyle = rgba(c, 0.16 + 0.84 * v);
        tctx.fillRect(xx, yy, 1, 1);
      }
    }
    TEX.push(tcv);
  }
  function solidTex(rgb) {
    var cv = document.createElement('canvas');
    cv.width = 8; cv.height = 8;
    var c = cv.getContext('2d');
    c.fillStyle = rgba(rgb, 0.9); c.fillRect(0, 0, 8, 8);
    c.fillStyle = rgba(blend(rgb, 255, 0.5), 0.5);
    for (var x = 0; x < 8; x += 2) c.fillRect(x, 0, 1, 8);
    return cv;
  }
  var EMBED_TEX = solidTex([86, 217, 208]), HEAD_TEX = solidTex([233, 185, 105]);

  /* ---------- state ---------- */
  var st = {
    playing: !reduced, orbit: !reduced, speed: 1,
    progress: reduced ? 39 : 0, token: TOKENS.length - 1, hold: 0,
    target: TOKENS.length - 1
  };
  var cam = { yaw: -0.30, pitch: 0.17, dist: 48, gyaw: -0.30, gpitch: 0.17, gdist: 48 };
  var clock = 0, W = 1, H = 1, dpr = DPR_(), vis = true, dragging = null;
  var ctx = canvas.getContext('2d');

  /* ---------- projection ---------- */
  var fov = 40 * Math.PI / 180, focal = 1;
  function project(p) {
    var cy = Math.cos(cam.yaw), sy = Math.sin(cam.yaw);
    var x = p[0] * cy - p[2] * sy;
    var z = p[0] * sy + p[2] * cy;
    var y = p[1];
    var cp = Math.cos(cam.pitch), sp = Math.sin(cam.pitch);
    var y2 = y * cp - z * sp;
    var z2 = y * sp + z * cp + cam.dist;
    if (z2 < 0.5) return null;
    return { x: W / 2 + focal * x / z2, y: H / 2 - focal * y2 / z2, s: focal / z2, z: z2 };
  }

  /* ---------- sizing ---------- */
  function fitDist() {
    var halfTan = Math.tan(fov / 2);
    var aspect = W / Math.max(1, H);
    return Math.max(40, Math.min(130, 28.5 / (halfTan * aspect) + 1));
  }
  var userZoomed = false;
  function resize() {
    var r = canvas.parentElement.getBoundingClientRect();
    if (r.width < 2 || r.height < 2) return;
    W = r.width; H = r.height; dpr = DPR_();
    canvas.width = Math.round(W * dpr); canvas.height = Math.round(H * dpr);
    focal = (H * 0.5) / Math.tan(fov / 2);
    var fd = fitDist();
    cam.dist = fd; cam.gdist = fd;
    draw();
  }
  if (window.ResizeObserver) new ResizeObserver(resize).observe(canvas.parentElement);
  window.addEventListener('resize', resize);

  /* ---------- drawing ---------- */
  var FONT = '"JetBrains Mono", ui-monospace, SFMono-Regular, Menlo, monospace';
  var DISPLAY = '"Instrument Sans", -apple-system, "Helvetica Neue", Arial, sans-serif';

  function pill(x, y, text, col, dot, align) {
    var fs = Math.max(9.5, Math.min(12, W / 78));
    ctx.font = '500 ' + fs + 'px ' + FONT;
    var tw = ctx.measureText(text).width;
    var padX = 8, h = fs + 11, dotW = dot ? 11 : 0;
    var w = tw + padX * 2 + dotW;
    if (align === 'center') x -= w / 2;
    if (align === 'right') x -= w;
    x = Math.max(6, Math.min(W - w - 6, x));
    y = Math.max(6, Math.min(H - h - 30, y));
    var r = 7;
    ctx.beginPath();
    ctx.moveTo(x + r, y);
    ctx.arcTo(x + w, y, x + w, y + h, r);
    ctx.arcTo(x + w, y + h, x, y + h, r);
    ctx.arcTo(x, y + h, x, y, r);
    ctx.arcTo(x, y, x + w, y, r);
    ctx.closePath();
    ctx.fillStyle = 'rgba(8,12,21,0.74)';
    ctx.fill();
    ctx.strokeStyle = rgba(col, 0.42);
    ctx.lineWidth = 1;
    ctx.stroke();
    if (dot) {
      ctx.beginPath();
      ctx.arc(x + padX + 3, y + h / 2, 2.6, 0, Math.PI * 2);
      ctx.fillStyle = rgba(col, 1);
      ctx.fill();
    }
    ctx.fillStyle = '#dfe6f2';
    ctx.textBaseline = 'middle';
    ctx.textAlign = 'left';
    ctx.fillText(text, x + padX + dotW, y + h / 2 + 0.5);
  }

  function drawPlate(tex, x, alpha, tint) {
    var tl = project([x, PLATE_H / 2, -PLATE_W / 2]);
    var tr = project([x, PLATE_H / 2, PLATE_W / 2]);
    var bl = project([x, -PLATE_H / 2, -PLATE_W / 2]);
    if (!tl || !tr || !bl) return;
    var a = tr.x - tl.x, b = tr.y - tl.y, c = bl.x - tl.x, d = bl.y - tl.y;
    ctx.save();
    ctx.globalAlpha = alpha;
    ctx.setTransform(dpr * a, dpr * b, dpr * c, dpr * d, dpr * tl.x, dpr * tl.y);
    ctx.drawImage(tex, 0, 0, 1, 1);
    ctx.restore();
    if (tint) {
      ctx.save();
      ctx.globalCompositeOperation = 'lighter';
      ctx.globalAlpha = tint;
      ctx.setTransform(dpr * a, dpr * b, dpr * c, dpr * d, dpr * tl.x, dpr * tl.y);
      ctx.fillStyle = 'rgba(150, 240, 230, 1)';
      ctx.fillRect(0, 0, 1, 1);
      ctx.restore();
    }
  }

  var seqKeys = [];
  (function () {
    seqKeys.push(-1);
    for (var i = 0; i < N; i++) seqKeys.push(i);
    seqKeys.push(N);
  })();
  function seqX(k) { return k < 0 ? EMBED_X : k >= N ? HEAD_X : layerX(k); }

  function draw() {
    if (W < 2 || H < 2) return;
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    /* backdrop */
    var bg = ctx.createRadialGradient(W * 0.5, H * 0.48, 0, W * 0.5, H * 0.48, Math.max(W, H) * 0.62);
    bg.addColorStop(0, '#0e1424');
    bg.addColorStop(0.55, '#0a0e1a');
    bg.addColorStop(1, '#06080f');
    ctx.fillStyle = bg;
    ctx.fillRect(0, 0, W, H);

    var p = st.progress;
    var pk = Math.round(p);          /* nearest layer index */
    var pulseX = p >= N - 1 ? HEAD_X : (p < 0 ? EMBED_X : layerX(p));

    /* connection curves (drawn behind plates) */
    var nCurves = seqKeys.length - 1;
    for (var ci = 0; ci < nCurves; ci++) {
      var ka = seqKeys[ci], kb = seqKeys[ci + 1];
      var xa = seqX(ka), xb = seqX(kb);
      var colA = colorOfPlate(ka), colB = colorOfPlate(kb);
      var cc = mixC(colA, colB, 0.5);
      var dir = ci % 2 ? 1 : -1;
      var mid = [xa + (xb - xa) * 0.5, dir * 3.2, 0];
      var prev = null, pts = [];
      for (var s = 0; s <= 12; s++) {
        var t = s / 12;
        var px = (1 - t) * (1 - t) * (xa + 0.55) + 2 * (1 - t) * t * mid[0] + t * t * (xb - 0.55);
        var py = (1 - t) * (1 - t) * 0 + 2 * (1 - t) * t * mid[1] + t * t * 0;
        var pr = project([px, py, 0]);
        pts.push(pr);
      }
      ctx.beginPath();
      var started = false;
      for (var j = 0; j < pts.length; j++) {
        if (!pts[j]) continue;
        if (!started) { ctx.moveTo(pts[j].x, pts[j].y); started = true; }
        else ctx.lineTo(pts[j].x, pts[j].y);
      }
      if (!started) continue;
      ctx.strokeStyle = rgba(cc, 0.15);
      ctx.lineWidth = 1;
      ctx.stroke();
      /* travelling dots */
      for (var d2 = 0; d2 < 2; d2++) {
        var tt = (clock * 0.22 + ci * 0.11 + d2 * 0.5) % 1;
        var idx = Math.min(pts.length - 1, Math.floor(tt * (pts.length - 1)));
        var pt = pts[idx];
        if (!pt) continue;
        ctx.beginPath();
        ctx.arc(pt.x, pt.y, 1.5 + 1.2 * Math.sin(tt * Math.PI), 0, Math.PI * 2);
        ctx.fillStyle = rgba(cc, 0.72);
        ctx.fill();
      }
    }

    /* plates: sort far -> near */
    var plates = seqKeys.map(function (k) {
      var c = project([seqX(k), 0, 0]);
      return { k: k, z: c ? c.z : 1e9 };
    }).sort(function (a, b) { return b.z - a.z; });

    for (var pi = 0; pi < plates.length; pi++) {
      var k = plates[pi].k;
      var x = seqX(k);
      var passed = k <= p;
      var alpha = k === pk ? 1 : passed ? 0.86 : 0.5;
      var tex = k < 0 ? EMBED_TEX : k >= N ? HEAD_TEX : TEX[k];
      var tint = k === pk ? 0.34 : (k < 0 || k >= N ? 0.16 : 0);
      drawPlate(tex, x, alpha, tint);
      /* current layer sweep line */
      if (k === pk) {
        var top = project([x, PLATE_H / 2 + 0.4, 0]);
        var bot = project([x, -PLATE_H / 2 - 0.4, 0]);
        if (top && bot) {
          var gLine = ctx.createLinearGradient(top.x, top.y, bot.x, bot.y);
          gLine.addColorStop(0, 'rgba(140,255,240,0)');
          gLine.addColorStop(0.5, 'rgba(140,255,240,0.55)');
          gLine.addColorStop(1, 'rgba(140,255,240,0)');
          ctx.strokeStyle = gLine;
          ctx.lineWidth = 2;
          ctx.beginPath(); ctx.moveTo(top.x, top.y); ctx.lineTo(bot.x, bot.y); ctx.stroke();
        }
      }
    }

    /* pulse head */
    var pp = project([pulseX, 0, 0]);
    if (pp) {
      var rr = Math.max(12, 2.4 * pp.s);
      var rg = ctx.createRadialGradient(pp.x, pp.y, 0, pp.x, pp.y, rr);
      rg.addColorStop(0, 'rgba(180,255,245,0.9)');
      rg.addColorStop(0.35, 'rgba(110,230,220,0.45)');
      rg.addColorStop(1, 'rgba(110,230,220,0)');
      ctx.save();
      ctx.globalCompositeOperation = 'lighter';
      ctx.fillStyle = rg;
      ctx.beginPath(); ctx.arc(pp.x, pp.y, rr, 0, Math.PI * 2); ctx.fill();
      ctx.beginPath();
      ctx.arc(pp.x, pp.y, Math.max(2.2, 0.16 * pp.s), 0, Math.PI * 2);
      ctx.fillStyle = 'rgba(235,255,252,0.95)';
      ctx.fill();
      ctx.restore();
    }

    /* ---- labels ---- */
    var embP = project([EMBED_X, PLATE_H / 2, 0]);
    if (embP) pill(embP.x - 30, embP.y - 34, str.emb || 'Embedding', [86, 217, 208], true, 'center');
    var headP = project([HEAD_X, PLATE_H / 2, 0]);
    if (headP) {
      pill(headP.x, headP.y - 34, str.head || 'LM head', [233, 185, 105], true, 'center');
      var tok = TOKENS[st.token];
      var nx = (PROBS[tok] && PROBS[tok][0] && PROBS[tok][0][0]) || '';
      if (nx) {
        var narrow = W < 480;
        var chipX = narrow ? Math.min(W - 44, headP.x) : headP.x + 44;
        var chipY = narrow ? headP.y + 26 : headP.y + 10;
        pill(chipX, chipY, nx, [233, 185, 105], false, 'center');
        if (!narrow) {
          ctx.font = '500 ' + Math.max(8.5, Math.min(10, W / 96)) + 'px ' + FONT;
          ctx.fillStyle = 'rgba(214,196,160,0.78)';
          ctx.textAlign = 'center'; ctx.textBaseline = 'top';
          ctx.fillText(str.nexttag || 'next token', Math.max(56, Math.min(W - 56, headP.x + 44)), headP.y + 38);
        }
      }
    }
    var curHud = document.getElementById('scene-hud-text');
    var curKind = str[kindOf(pk)] || (kindOf(pk) === 'sa' ? 'Sparse attention' : 'GatedDeltaNet');
    var curLabel = (str.lnum || 'Layer') + ' ' + (pk < 10 ? '0' + pk : pk) + ' · ' + curKind;
    if (curHud) curHud.textContent = curLabel;

    /* static legend, bottom-left */
    var legendY = H - 34;
    pill(10, legendY, (str.gdn || 'GatedDeltaNet') + ' ×30', [86, 217, 208], true, 'left');
    ctx.font = '500 ' + Math.max(9.5, Math.min(12, W / 78)) + 'px ' + FONT;
    var wG = ctx.measureText((str.gdn || 'GatedDeltaNet') + ' ×30').width + 27;
    pill(10 + wG + 6, legendY, (str.sa || 'Sparse attention') + ' ×10', [198, 107, 255], true, 'left');
  }

  /* ---------- inspector ---------- */
  var siToken = document.getElementById('si-token');
  var siId = document.getElementById('si-id');
  var siProbs = document.getElementById('si-probs');
  var vecCv = document.getElementById('si-vec');
  var tokenBtns = [], countEl = document.getElementById('scene-count');
  var timeline = document.getElementById('scene-tokens');

  function drawVector(tok) {
    if (!vecCv) return;
    var r = vecCv.getBoundingClientRect();
    var w = r.width, h = r.height;
    if (w < 2 || h < 2) return;
    var d = DPR_();
    vecCv.width = Math.round(w * d); vecCv.height = Math.round(h * d);
    var c = vecCv.getContext('2d');
    c.setTransform(d, 0, 0, d, 0, 0);
    c.clearRect(0, 0, w, h);
    var mid = h / 2;
    c.strokeStyle = 'rgba(255,255,255,0.12)';
    c.beginPath(); c.moveTo(0, mid); c.lineTo(w, mid); c.stroke();
    var R = rng(hashStr(tok + '#vec'));
    var n = 64, bw = w / n;
    for (var i = 0; i < n; i++) {
      var v = R() * 2 - 1;
      var env = 0.35 + 0.65 * R();
      v = v * env;
      var len = Math.abs(v) * (mid - 2);
      if (Math.abs(v) < 0.08) len = 1.5;
      c.fillStyle = v >= 0 ? 'rgba(84,217,194,0.92)' : 'rgba(168,151,243,0.92)';
      var x = i * bw + bw * 0.22, bwid = bw * 0.56;
      if (v >= 0) c.fillRect(x, mid - len, bwid, len);
      else c.fillRect(x, mid, bwid, len);
    }
  }
  function hashStr(s) {
    var h = 2166136261;
    for (var i = 0; i < s.length; i++) { h ^= s.charCodeAt(i); h = Math.imul(h, 16777619); }
    return h >>> 0;
  }

  function renderProbRows() {
    if (!siProbs) return;
    var tok = TOKENS[st.token];
    var rows = PROBS[tok] || [];
    siProbs.innerHTML = '';
    rows.forEach(function (r) {
      var row = document.createElement('div'); row.className = 'prob-row';
      var l = document.createElement('span'); l.className = 'pl'; l.textContent = r[0];
      var tr = document.createElement('span'); tr.className = 'pt';
      var fill = document.createElement('i');
      var pct = Math.max(0, Math.min(100, r[1]));
      fill.style.width = pct + '%';
      tr.appendChild(fill);
      var v = document.createElement('span'); v.className = 'pv'; v.textContent = r[1].toFixed(1) + '%';
      row.append(l, tr, v);
      siProbs.appendChild(row);
    });
  }
  function syncInspector() {
    var tok = TOKENS[st.token];
    if (siToken) siToken.textContent = tok;
    if (siId) siId.textContent = 'ID ' + (IDS[tok] != null ? IDS[tok] : '—');
    renderProbRows();
    drawVector(tok);
    tokenBtns.forEach(function (b, i) { b.classList.toggle('on', i === st.token); });
    if (countEl) countEl.textContent = (str.count || '{n} / 10 tokens').replace('{n}', String(st.token + 1));
  }

  if (timeline) {
    TOKENS.forEach(function (tok, i) {
      var b = document.createElement('button');
      b.type = 'button'; b.textContent = tok;
      b.setAttribute('aria-label', tok);
      b.addEventListener('click', function () {
        st.token = i; st.progress = 0; st.hold = 0;
        syncInspector();
        var rng = document.getElementById('scene-range'); if (rng) rng.value = 0;
        if (reduced) draw();
      });
      timeline.appendChild(b); tokenBtns.push(b);
    });
  }

  /* ---------- transport controls ---------- */
  var playBtn = document.getElementById('scene-play');
  var range = document.getElementById('scene-range');
  var speedSel = document.getElementById('scene-speed');
  var orbitBtn = document.getElementById('scene-orbit');
  var resetBtn = document.getElementById('scene-reset');

  function syncPlay() {
    if (!playBtn) return;
    playBtn.textContent = st.playing ? 'Ⅱ' : '▶';
    playBtn.setAttribute('aria-label', st.playing ? (str.pause || 'Pause') : (str.play || 'Play'));
  }
  if (playBtn) playBtn.addEventListener('click', function () { st.playing = !st.playing; st.hold = 0; syncPlay(); });
  if (range) range.addEventListener('input', function () {
    st.playing = false; st.progress = Number(range.value); st.hold = 0; syncPlay();
    if (reduced) draw();
  });
  if (speedSel) speedSel.addEventListener('change', function () { st.speed = Number(speedSel.value) || 1; });
  if (orbitBtn) {
    orbitBtn.setAttribute('aria-pressed', String(st.orbit));
    orbitBtn.addEventListener('click', function () {
      st.orbit = !st.orbit;
      orbitBtn.setAttribute('aria-pressed', String(st.orbit));
      orbitBtn.classList.toggle('on', st.orbit);
    });
  }
  function resetView() {
    cam.gyaw = -0.30; cam.gpitch = 0.17; cam.gdist = fitDist(); userZoomed = false;
  }
  if (resetBtn) resetBtn.addEventListener('click', function () {
    resetView(); st.progress = 0; st.token = 0; st.hold = 0;
    if (range) range.value = 0;
    syncInspector();
    if (reduced) draw();
  });

  /* ---------- camera interaction ---------- */
  canvas.addEventListener('pointerdown', function (e) {
    canvas.setPointerCapture(e.pointerId);
    dragging = { x: e.clientX, y: e.clientY };
    canvas.style.cursor = 'grabbing';
  });
  canvas.addEventListener('pointermove', function (e) {
    if (!dragging) return;
    var dx = e.clientX - dragging.x, dy = e.clientY - dragging.y;
    dragging.x = e.clientX; dragging.y = e.clientY;
    cam.gyaw -= dx * 0.006;
    cam.gpitch = Math.max(-0.85, Math.min(0.85, cam.gpitch + dy * 0.005));
  });
  function endDrag(e) {
    if (!dragging) return;
    dragging = null; canvas.style.cursor = 'grab';
    try { canvas.releasePointerCapture(e.pointerId); } catch (err) {}
  }
  canvas.addEventListener('pointerup', endDrag);
  canvas.addEventListener('pointercancel', endDrag);
  canvas.addEventListener('wheel', function (e) {
    e.preventDefault();
    var f = fitDist();
    cam.gdist = Math.max(f * 0.55, Math.min(f * 2.1, cam.gdist * Math.exp(Math.max(-200, Math.min(200, e.deltaY)) * 0.0012)));
    userZoomed = true;
  }, { passive: false });
  canvas.addEventListener('dblclick', resetView);
  canvas.style.cursor = 'grab';

  /* ---------- loop ---------- */
  var last = performance.now();
  function tick(now) {
    requestAnimationFrame(tick);
    if (!vis) { last = now; return; }
    var dt = Math.max(0, Math.min(0.05, (now - last) / 1000));
    last = now;
    if (st.playing) {
      clock += dt;
      if (st.hold > 0) {
        st.hold -= dt;
        if (st.hold <= 0) {
          st.token = (st.token + 1) % TOKENS.length;
          st.progress = 0;
          st.target = st.token;
          syncInspector();
        }
      } else {
        st.progress += dt * 5.6 * st.speed;
        if (st.progress >= N - 1) {
          st.progress = N - 1;
          st.hold = 0.55 / st.speed;
        }
        if (range) range.value = String(Math.round(st.progress));
      }
    } else {
      clock += dt * 0.25;
    }
    if (st.orbit && !dragging) cam.gyaw += dt * 0.12;
    var a = reduced ? 1 : 1 - Math.exp(-dt * 9);
    cam.yaw += (cam.gyaw - cam.yaw) * a;
    cam.pitch += (cam.gpitch - cam.pitch) * a;
    cam.dist += (cam.gdist - cam.dist) * a;
    draw();
  }

  /* ---------- reveal on scroll / visibility ---------- */
  if ('IntersectionObserver' in window) {
    new IntersectionObserver(function (es) {
      es.forEach(function (en) { vis = en.isIntersecting; });
    }, { rootMargin: '120px' }).observe(canvas);
    var reveals = document.querySelectorAll('.reveal');
    var ro = new IntersectionObserver(function (es) {
      es.forEach(function (en) { if (en.isIntersecting) { en.target.classList.add('in'); ro.unobserve(en.target); } });
    }, { rootMargin: '0px 0px -8% 0px' });
    document.documentElement.classList.add('motion-ready');
    reveals.forEach(function (el) { ro.observe(el); });
  }

  /* clip frames: click the frame or its corner button to pause the motion */
  document.querySelectorAll('.shot').forEach(function (fig) {
    var btn = fig.querySelector('.shot-toggle');
    function setPaused(p) {
      fig.classList.toggle('paused', p);
      if (!btn) return;
      btn.textContent = p ? '▶' : 'Ⅱ';
      btn.setAttribute('aria-pressed', String(!p));
      btn.setAttribute('aria-label', p ? (str.play || 'Play') : (str.pause || 'Pause'));
    }
    var toggle = function (ev) {
      if (ev) { ev.preventDefault(); ev.stopPropagation(); }
      setPaused(!fig.classList.contains('paused'));
    };
    if (btn) btn.addEventListener('click', toggle);
    var frame = fig.querySelector('.shot-frame');
    if (frame) frame.addEventListener('click', function (ev) {
      if (ev.target.closest && ev.target.closest('.shot-toggle')) return;
      setPaused(!fig.classList.contains('paused'));
    });
  });

  syncPlay();
  syncInspector();
  if (range) range.value = String(Math.round(st.progress));
  if (orbitBtn) orbitBtn.classList.toggle('on', st.orbit);
  requestAnimationFrame(tick);
  resize();
  /* fonts load late: redraw once so canvas labels use the webfont */
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(function () { resize(); draw(); });
  window.addEventListener('load', function () { resize(); });
})();
