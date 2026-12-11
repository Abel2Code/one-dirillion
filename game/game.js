/* The Official Unofficial One Dirillion Super Fan Game: the game.
   Classic script. Needs lib/rig.js (the dancing figures) and game/match.js (answer matching).
   The level files are fetched, so serve the folder over http (any static host, or python3 -m http.server).

   URL options, for testing:  ?today=2026-12-10  pretend it's that day  ·  ?reset  forget saved progress */
(async function () {
  'use strict';
  const { MEMBERS, M } = Rig;

  /* ================= rules and copy ================= */
  const SECS = 30, STREAK_AT = 60, KEY = 'onedirillion.v1';
  const PLAY_AHEAD = false;   // false locks quizzes until their day (next » still shows them, with a countdown)
  const TIERS = [
    { pts: 10,  name: 'Heard It at a Wedding', say: ['ok ok,', ''],          emo: '🩶' },
    { pts: 25,  name: 'Radio Listener',        say: ['nice!', '!'],          emo: '💚' },
    { pts: 40,  name: 'Has the Poster',        say: ['ooh!', '!!'],          emo: '💙' },
    { pts: 60,  name: 'Real Directioner',      say: ['OMG!!', '!!'],         emo: '💜' },
    { pts: 80,  name: 'Day-One Directioner',   say: ['OMG OMG!!', '!!!'],    emo: '🩷' },
    { pts: 100, name: 'Was at Bootcamp',       say: ['LEGENDARY!!', '!!!'],  emo: '💛' },
  ];
  const tierOf = pts => TIERS.reduce((k, t, i) => pts >= t.pts ? i : k, 0);
  const resultLine = k => { const T = TIERS[k]; return `~*${T.say[0]} <span class="tn t${k}">${T.name}</span>${T.say[1]}*~ +${T.pts}`; };
  const MQ = {
    home: '~*~ WeLcOmE 2 tHe OfFiCiAl UnOfFiCiAl OnE DiRiLlIoN sUpEr FaN gAmE!!! ~*~ new quiz EVERY day ~*~ 1D 4EVA ~*~ follow us on myspace!! ~*~',
    tuning: '~*~ tuning in... ~*~ dont touch the remote!!! ~*~ tuning in... ~*~',
    game: n => `~*~ question ${n + 1} of 5 ~*~ the RARER ur answer the more pts ~*~ no googling!!! ~*~ avg 60+ = STREAK MODE ~*~`,
    streak: '~*~ OMG UR ON FIRE ~*~ STREAK MODE ~*~ keep it rare!! ~*~ ♥♥♥ ~*~ OMG UR ON FIRE ~*~',
    end: (p, past, nextN, ahead) => ahead ? `~*~ u scored ${p} pts!!! ~*~ u played ahead, sneaky!! ~*~ 1D 4EVA ~*~`
      : past ? `~*~ u scored ${p} pts!!! ~*~ now go play 2day's quiz!!! ~*~ 1D 4EVA ~*~`
      : nextN ? `~*~ u scored ${p} pts!!! ~*~ come back 2morrow 4 quiz #${nextN} ~*~ 1D 4EVA ~*~`
      : `~*~ u scored ${p} pts!!! ~*~ more quizzes coming soon ~*~ 1D 4EVA ~*~`,
  };
  const BOARD = [['Ao3FanficWriter', 490], ['FutureMrsStyles', 465], ['KevinThePigeon', 430], ['xXNandosNiallXx', 395], ['vas_happenin', 360], ['Louis T. (real??)', 150], ['Niall Horan ✓', 40]];
  const BADGES = [['b1', '♥', '1D<br>4EVA'], ['b2', '✓', 'vivian<br>approved<small>(i hope)</small>'], ['b3', '', 'i ♥<br>comic sans'], ['b5', '', '★ 100% ★<br>directioner']];
  /* figure slots: centre x, bottom y, scale (slot 2 = front centre = host) */
  const SLOTS = {
    desk: {
      home:   { c: [150, 315, 480, 645, 810], b: [34, 34, 34, 34, 34], s: [1, 1, 1, 1, 1] },
      game:   { c: [230, 355, 480, 605, 730], b: [250, 222, 194, 222, 250], s: [.78, .88, 1, .88, .78] },
      streak: { c: [220, 350, 480, 610, 740], b: [176, 176, 176, 176, 176], s: [.92, .92, 1.15, .92, .92] },
    },
    mob: {
      home:   { c: [47, 121, 195, 269, 343], b: [27, 27, 27, 27, 27], s: [.6, .6, .6, .6, .6] },
      game:   { c: [55, 125, 195, 265, 335], b: [500, 482, 464, 482, 500], s: [.5, .56, .62, .56, .5] },
      streak: { c: [47, 121, 195, 269, 343], b: [446, 446, 446, 446, 446], s: [.56, .56, .68, .56, .56] },
    },
  };

  /* ================= small helpers ================= */
  const wait = ms => new Promise(r => setTimeout(r, ms));
  const pad2 = n => String(n).padStart(2, '0'), pad7 = n => String(n).padStart(7, '0');
  const sum = a => a.reduce((x, y) => x + y, 0), avg = a => a.length ? sum(a) / a.length : 0;
  const esc = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
  const DOW = ['sun', 'mon', 'tue', 'wed', 'thu', 'fri', 'sat'], MON = ['jan', 'feb', 'mar', 'apr', 'may', 'jun', 'jul', 'aug', 'sep', 'oct', 'nov', 'dec'];
  const bits = ds => { const [y, m, d] = ds.split('-').map(Number); return { y, m, d, dow: DOW[new Date(y, m - 1, d).getDay()], mon: MON[m - 1] }; };
  const params = new URLSearchParams(location.search);
  const OVERRIDE = /^\d{4}-\d{2}-\d{2}$/.test(params.get('today') || '') ? params.get('today') : null;
  const today = () => { if (OVERRIDE) return OVERRIDE; const d = new Date(); return `${d.getFullYear()}-${pad2(d.getMonth() + 1)}-${pad2(d.getDate())}`; };
  async function getJSON(u) { const r = await fetch(u, { cache: 'no-cache' }); if (!r.ok) throw new Error(`${u}: ${r.status}`); return r.json(); }

  /* star polygon + TV-static noise */
  (() => {
    const n = 14, pts = [];
    for (let i = 0; i < n * 2; i++) { const a = Math.PI * i / n - Math.PI / 2, r = i % 2 ? 37 : 50; pts.push(`${(50 + r * Math.cos(a)).toFixed(1)}% ${(50 + r * Math.sin(a)).toFixed(1)}%`); }
    document.documentElement.style.setProperty('--star', `polygon(${pts.join(',')})`);
    const svg = `<svg xmlns='http://www.w3.org/2000/svg' width='220' height='220'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.95' numOctaves='2' stitchTiles='stitch'/><feColorMatrix values='1 0 0 0 0 1 0 0 0 0 1 0 0 0 0 0 0 0 0 1'/></filter><rect width='100%' height='100%' filter='url(#n)'/></svg>`;
    document.documentElement.style.setProperty('--noise', `url("data:image/svg+xml,${encodeURIComponent(svg)}")`);
  })();

  /* ================= saved progress ================= */
  if (params.has('reset')) try { localStorage.removeItem(KEY); } catch (e) { /* private mode */ }
  let SAVE;
  try { SAVE = JSON.parse(localStorage.getItem(KEY)) || {}; } catch (e) { SAVE = {}; }
  SAVE.days = SAVE.days || {};
  const save = () => { try { localStorage.setItem(KEY, JSON.stringify(SAVE)); } catch (e) { /* private mode: progress lasts until reload */ } };
  /* per day: q = next question to play, scores, picks, deadline = when the current question's clock runs out */
  const rec = d => (SAVE.days[d] = SAVE.days[d] || { q: 0, scores: [], picks: [], deadline: 0, done: false });
  const peek = d => SAVE.days[d];

  /* ================= the screen ================= */
  const stage = document.getElementById('stage');
  const MOBILE = Math.min(screen.width || innerWidth, innerWidth) < 600;
  const LAYOUT = MOBILE ? 'mob' : 'desk', BASE = MOBILE ? { w: 390, h: 844 } : { w: 960, h: 600 };
  const badges = () => BADGES.map(([c, i, t]) => `<span class="b88 ${c}">${i ? `<i>${i}</i>` : ''}<span>${t}</span></span>`).join('');
  const root = document.createElement('div');
  root.className = `scr ${LAYOUT} st-home`;
  root.innerHTML = `
  <div class="bg-stars"></div>
  <div class="bg-stage"><div class="beams"><i></i><i></i><i></i><i></i></div>
    <div class="wall"><span class="wa neon">The Daily${MOBILE ? ' ' : '<br>'}Countdown</span></div>
    <div class="risers-wrap"><div class="risers"></div></div></div>
  <div class="bg-sun"><i></i></div>
  <div class="floor-wrap"><div class="bg-floor"></div></div>
  <div class="glitter"></div>
  <div class="strip"></div>
  <div class="home">
    <div class="h-kicker">★ the official unofficial ★</div><div class="h-title"><span class="wa glow">One Dirillion</span></div><div class="h-ribbon">★ SUPER FAN GAME ★</div><em class="new">NEW!</em>
    <div class="h-sub">~ made 4 vivian ~</div>
    <div class="h-how box"><h4>♥ how 2 play ♥</h4>5 questions a day, 1 hosted by each boy<br>30 secs each ~ guess as many times as u want<br>the <b>RARER</b> ur answer the more pts!!<br>avg <b class="tn t3">Real Directioner</b> or better = <span class="rb"><b style="color:inherit">✨STREAK MODE✨</b></span></div>
    <div class="h-enter"><span class="enter-btn" role="button" tabindex="0"><span class="arr">»»</span> ENTER <span class="arr">««</span></span><small>loading...</small></div>
    <div class="h-side"><div class="uc"><span>under construction</span></div><div class="badges">${badges()}</div><div class="best">best viewed in 800×600<br>with Internet Explorer 6, haha jk</div></div>
    <div class="mbadges">${badges()}</div>
    <div class="h-ranks"><h4>♥ leaderboard ♥</h4><ul></ul></div>
    <div class="h-links"><a class="prev" role="button">« prev</a><span class="sep s1"> | </span><span class="day"></span><span class="sep s2"> | </span><a class="next" role="button">next »</a></div>
  </div>
  <div class="counter"><small>ur score</small><b>0000000</b></div>
  <div class="osd"><span class="play">PLAY ▶</span><span class="date"></span></div>
  <div class="panel box"><div class="tab"></div><div class="ptime"><small>time</small><b>0:${SECS}</b></div><div class="prompt"></div>
    <div class="arow"><input class="inp" type="text" autocomplete="off" autocorrect="off" autocapitalize="off" spellcheck="false" enterkeyhint="go" maxlength="60" aria-label="ur answer"><button class="btn98" type="button">Submit!!</button></div>
    <div class="result">&nbsp;</div>
    <div class="meter"><span>rare-o-meter</span><span class="bar"><i class="fill"></i><i class="mark"></i></span><span>${MOBILE ? '60+ ★' : '60+ = streak!'}</span></div></div>
  <div class="chart"><small></small><b></b><span></span></div>
  <div class="hint" aria-live="polite"><div><span class="hf"></span> <i>→</i> <b class="ht"></b></div><small>${MOBILE ? 'tap Submit again 2 confirm' : 'hit enter again 2 confirm'} ~ or keep typing</small></div>
  <div class="streak-title"><span class="wa">~*streak mode*~</span></div>
  <div class="streak-badge"><div class="sb-in"><b>ON FIRE!!</b><span>avg 0</span></div></div>
  <div class="lost box">~*streak lost :(*~</div>
  <div class="timesup box">⏰ TIME'S UP!! ⏰</div>
  <div class="vivian"><small>~*that's what makes you*~</small><b><span class="wa">VIVIAN</span></b></div>
  <div class="marquee"><span></span></div>
  <div class="static"></div><div class="scan"></div><div class="track"></div>
  <div class="bigplay">PLAY ▶</div><div class="flash"></div>
  <div class="tape"><div class="label">♥ ONE DIRILLION ♥<small></small></div><div class="win"><i></i><i></i></div></div>
  <div class="recap-dim"></div>
  <div class="recap box"><h4></h4><ol></ol><div class="tot"></div>
    <div class="ans"><div class="ans-head"><button class="btn98 ans-back" type="button">« back</button><span class="ans-q"></span></div>
      <div class="ans-you"></div><div class="ans-chips"></div>
      <input class="ans-find" type="search" placeholder="search all answers..." autocomplete="off" autocorrect="off" autocapitalize="off" spellcheck="false" enterkeyhint="search" aria-label="search all answers">
      <ul class="ans-list"></ul></div>
    <div class="rc-btns"><button class="btn98 go copy" type="button">copy my score ♥</button><button class="btn98 back" type="button">back 2 the shrine »</button></div></div>`;
  stage.appendChild(root);
  /* belt and braces for browsers without overflow:clip: the screen never scrolls */
  [root, stage].forEach(el => el.addEventListener('scroll', () => { if (el.scrollTop || el.scrollLeft) el.scrollTop = el.scrollLeft = 0; }));
  const $ = q => root.querySelector(q);
  const figs = MEMBERS.map(m => { const f = document.createElement('div'); root.appendChild(f); return Rig.buildFig(f, m.id); });
  const inp = $('input.inp'), btn = $('.panel .btn98'), panel = $('.panel');

  /* ---- fit the fixed-size screen into the window ---- */
  let scaleNow = 1;
  function layout() {
    const vv = window.visualViewport;
    const W = vv ? vv.width : innerWidth, H = vv ? vv.height : innerHeight;
    Object.assign(stage.style, { top: (vv ? vv.offsetTop : 0) + 'px', left: (vv ? vv.offsetLeft : 0) + 'px', width: W + 'px', height: H + 'px' });
    /* on a phone, the shrine uses the whole screen; the game only the part above the keyboard */
    let r0 = 0, r1 = BASE.h;
    if (MOBILE) { r0 = 47; if (state !== 'home' || root.classList.contains('tuning')) r1 = Math.max(560, 402 + panel.offsetHeight + 8); if (root.classList.contains('kb-search')) r1 = 556; }
    const s = Math.min(W / BASE.w, H / (r1 - r0));
    const y = MOBILE ? -r0 * s : (H - (r1 - r0) * s) / 2;   // phone: pinned to the top, so the answer box sits on the keyboard
    root.style.transform = `translate(${(W - BASE.w * s) / 2}px, ${y}px) scale(${s})`;
    scaleNow = s;
  }
  addEventListener('resize', layout);
  if (window.visualViewport) { visualViewport.addEventListener('resize', layout); visualViewport.addEventListener('scroll', layout); }
  inp.addEventListener('focus', () => setTimeout(() => { scrollTo(0, 0); layout(); }, 60));

  /* ---- sparkles ---- */
  function posOf(el) { const a = root.getBoundingClientRect(), b = el.getBoundingClientRect(); return { x: (b.left - a.left + b.width / 2) / scaleNow, y: (b.top - a.top + b.height / 2) / scaleNow }; }
  function sparkle(x, y, n = 6, sx = 50, sy = 36) {
    const cols = ['#fff200', '#ff6ad5', '#38d9ff', '#fff', '#3bff6e'];
    for (let i = 0; i < n; i++) {
      const d = document.createElement('div'); d.className = 'spark'; d.textContent = Rig.pick(['✦', '✧', '★', '♥']);
      d.style.left = (x + (Math.random() - .5) * sx) + 'px'; d.style.top = (y + (Math.random() - .5) * sy) + 'px';
      d.style.color = Rig.pick(cols); d.style.animationDelay = (i * 40) + 'ms';
      root.appendChild(d); setTimeout(() => d.remove(), 1000 + i * 40);
    }
  }
  const sparkleAt = (el, n) => { const p = posOf(el); sparkle(p.x, p.y, n); };
  if (!MOBILE) stage.addEventListener('mousemove', ev => {
    const now = performance.now(); if (now - (stage._lt || 0) < 45) return; stage._lt = now;
    const r = root.getBoundingClientRect(); sparkle((ev.clientX - r.left) / scaleNow, (ev.clientY - r.top) / scaleNow, 1);
  });

  /* ---- shrink text until it fits its box ---- */
  function fit(el, maxH) {
    el.style.fontSize = '';
    let f = parseFloat(getComputedStyle(el).fontSize);
    const limit = () => maxH || el.clientHeight;
    while (f > 11 && (el.scrollHeight > limit() + 1 || el.scrollWidth > el.clientWidth + 1)) { f -= 1; el.style.fontSize = f + 'px'; }
  }
  const fitResult = () => fit($('.result'), MOBILE ? 36 : 24);

  /* ================= state ================= */
  let state = 'home';     // home | game | streak
  let phase = 'loading';  // loading | idle | tuning | ask | judging | reveal | final
  let DAYS = [], DAY = null, level = null, catalog = null, qi = 0, streak = false, shown = 0, recapFromGame = false;
  const levels = {};
  const loadLevel = d => levels[d] || (levels[d] = getJSON(`levels/${d}.json`));
  const avail = () => DAYS.filter(d => d <= today());
  const Q = () => level.questions[qi];
  const hostFig = () => figs.find(f => f.dataset.m === Q().host);

  function setMarquee(t) { const sp = $('.marquee span'); if (sp.textContent === t) return; sp.textContent = t; sp.style.animation = 'none'; void sp.offsetWidth; sp.style.animation = ''; }
  function setCounter(label, n) { $('.counter small').textContent = label; $('.counter b').textContent = pad7(n); shown = n; }
  function countTo(n) {
    const from = shown, t0 = performance.now(), b = $('.counter b');
    const step = t => { const k = Math.min(1, (t - t0) / 600); b.textContent = pad7(Math.round(from + (n - from) * k)); if (k < 1) requestAnimationFrame(step); };
    requestAnimationFrame(step); shown = n;
  }
  const scores = () => (DAY && peek(DAY) ? peek(DAY).scores : []);
  function hearts() { const s = scores(); return [0, 1, 2, 3, 4].map(j => j >= s.length ? '<i class="todo">♡</i>' : s[j] > 0 ? `<i class="t${tierOf(s[j])}">♥</i>` : '<i class="miss">✕</i>').join(''); }
  function setMeter() { const a = avg(scores()); $('.meter .fill').style.width = Math.min(100, a) + '%'; $('.meter').className = `meter t${tierOf(a)}` + (a >= STREAK_AT ? ' hot' : ''); $('.sb-in span').textContent = 'avg ' + Math.round(a); }
  function setBtn(label, go) { btn.textContent = label; btn.classList.toggle('go', !!go); }

  function setState(st, o = {}) {
    if (o.instant) root.classList.add('instant');
    root.classList.remove('st-home', 'st-game', 'st-streak'); root.classList.add('st-' + st); state = st;
    applyMoves(); placeFigs(!o.instant);
    setMarquee(st === 'home' ? MQ.home : st === 'game' ? MQ.game(qi) : MQ.streak);
    if (o.instant) { void root.offsetWidth; root.classList.remove('instant'); }
    layout();
  }
  function applyMoves() {
    const host = level && state !== 'home' ? Q().host : null;
    figs.forEach((f, i) => {
      f.classList.remove('mv-mac', 'mv-sync', 'mv-roof', 'mv-disco');
      f.classList.add('mv-' + (state === 'home' ? 'mac' : state === 'game' ? 'sync' : f.dataset.m === host ? 'disco' : 'roof'));
      f.style.setProperty('--delay', state === 'home' ? (-.12 * i) + 's' : state === 'game' ? '0s' : (-.08 * i) + 's');
    });
  }
  function placeFigs(hop) {
    const L = SLOTS[LAYOUT][state];
    let order = MEMBERS.map(m => m.id);
    if (state !== 'home' && level) { const h = Q().host, rest = order.filter(id => id !== h); order = [rest[0], rest[1], h, rest[2], rest[3]]; }
    order.forEach((id, slot) => {
      const f = figs.find(x => x.dataset.m === id), left = (L.c[slot] - 30) + 'px', bottom = L.b[slot] + 'px';
      const moved = f.style.left !== left || f.style.bottom !== bottom;
      f.style.left = left; f.style.bottom = bottom; f.style.setProperty('--sc', L.s[slot]);
      if (hop && moved) { f.classList.add('hopping'); clearTimeout(f._hop); f._hop = setTimeout(() => f.classList.remove('hopping'), 900); }
    });
  }

  /* ================= the shrine ================= */
  function boardHTML(total) {
    const rows = BOARD.map(([n, p]) => ({ n, p }));
    if (total != null) rows.push({ n: 'vivian (u!!)', p: total, you: true });
    rows.sort((a, b) => (b.p - a.p) || ((b.you ? 1 : 0) - (a.you ? 1 : 0)));
    const html = rows.map((r, i) => `<li${r.you ? ' class="you"' : ''}><span><i>${i + 1}.</i>${esc(r.n)}</span><b>${r.p}</b></li>`);
    if (total == null) html.push(`<li class="you"><span><i>${rows.length + 1}.</i>vivian (u!!)</span><b>???</b></li>`);
    return html.join('');
  }
  /* a quiz day that hasn't come yet: next » shows it, but it can't be played */
  const locked = d => !PLAY_AHEAD && d > today();
  function untilText(d) {
    if (OVERRIDE) return null;
    const [y, m, dd] = d.split('-').map(Number), ms = new Date(y, m - 1, dd) - Date.now();
    if (ms <= 0) return null;
    const h = Math.floor(ms / 3600000), mi = Math.floor(ms / 60000) % 60;
    return h >= 24 ? `${Math.ceil(ms / 86400000)} days` : h ? `${h}h ${mi}m` : `${Math.max(1, mi)}m`;
  }
  function renderHome() {
    const small = $('.h-enter small'), b = bits(DAY), i = DAYS.indexOf(DAY), n = i + 1, r = peek(DAY), past = DAY < today(), lock = locked(DAY);
    $('.enter-btn').classList.toggle('wait', lock);
    $('.h-sub').textContent = `~ made 4 vivian ~ daily quiz #${n} ~ ${b.dow} ${b.mon} ${b.d} ~`;
    const u = lock && untilText(DAY);
    small.textContent = lock ? (u ? `quiz #${n} drops in ${u}!! no peeking ♥` : `quiz #${n} drops ${b.dow} ${b.mon} ${b.d}!! no peeking ♥`)
      : r && (r.done || r.scores.length >= 5) ? `u got ${sum(r.scores)} pts!! click 2 see ur answers`
      : r && (r.scores.length || r.deadline) ? `click 2 keep going!! (question ${Math.min(r.q, 4) + 1} of 5)`
      : past ? `click 2 play the ${b.mon} ${b.d} quiz!!`
      : DAY > today() ? `sneak peek!! click 2 play the ${b.mon} ${b.d} quiz early` : "click 2 start 2day's quiz!!";
    $('.h-links .day').textContent = `${b.m}/${b.d}`;
    ['.prev', '.s1'].forEach(q => $('.h-links ' + q).classList.toggle('off', i <= 0));
    ['.next', '.s2'].forEach(q => $('.h-links ' + q).classList.toggle('off', i >= DAYS.length - 1));
    $('.osd .date').textContent = `${b.mon.toUpperCase()}. ${b.d} ${b.y}`;
    $('.tape .label small').innerHTML = `super fan game · ${b.mon} ${b.d}<br>DONT tape over!!`;
    $('.h-ranks ul').innerHTML = boardHTML(!lock && r && (r.done || r.scores.length >= 5) ? sum(r.scores) : null);
  }
  async function goDay(d) {
    if (phase !== 'idle' || !d) return;
    DAY = d; level = null; renderHome();
    const p = posOf($('.h-sub')); sparkle(p.x, p.y, 10, 260, 20);
    level = await loadLevel(d);
  }
  $('.h-links .prev').addEventListener('click', () => goDay(DAYS[DAYS.indexOf(DAY) - 1]));
  $('.h-links .next').addEventListener('click', () => goDay(DAYS[DAYS.indexOf(DAY) + 1]));

  /* ================= playing ================= */
  async function onEnter() {
    if (phase !== 'idle' || state !== 'home') return;
    const enter = $('.enter-btn');
    if (locked(DAY)) { Rig.retrigger(enter, 'wiggle', 600); sparkleAt(enter, 6); return; }
    const r = rec(DAY);
    if (r.scores.length >= 5 && !r.done) { r.done = true; r.q = 5; r.deadline = 0; save(); }
    if (r.done) { level = await loadLevel(DAY); showRecap(false); return; }
    if (MOBILE) inp.focus({ preventScroll: true });   // inside the tap, so the phone keyboard comes up
    phase = 'tuning';
    level = await loadLevel(DAY);
    await tuneIn(r);
    startQuestion(Math.min(r.q, 4), true);
  }
  $('.enter-btn').addEventListener('click', onEnter);
  $('.enter-btn').addEventListener('keydown', e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); onEnter(); } });
  document.addEventListener('keydown', e => {
    if (e.target === inp) return;
    if (e.target.classList && e.target.classList.contains('ans-find')) { if (e.key === 'Escape') hideAnswers(); if (e.key === 'Enter') e.target.blur(); return; }
    if (e.key === 'Enter' && phase === 'idle' && !root.classList.contains('recap-on')) onEnter();
    if (e.key === 'Enter' && (phase === 'ask' || phase === 'reveal')) { e.preventDefault(); inp.focus({ preventScroll: true }); onSubmit(); }
    if (phase === 'ask' && e.key.length === 1 && !e.metaKey && !e.ctrlKey && !e.altKey) inp.focus({ preventScroll: true });   // just start typing
    if (e.key === 'Escape' && root.classList.contains('recap-on')) { if (ansView) hideAnswers(); else closeRecap(); }
  });

  async function tuneIn(r) {
    const enter = $('.enter-btn');
    enter.classList.add('pressed'); sparkleAt(enter, 12);
    await wait(260); enter.classList.remove('pressed');
    root.classList.add('tuning'); setMarquee(MQ.tuning); layout();
    const tape = $('.tape'); tape.className = 'tape drop';
    await wait(950); tape.className = 'tape insert';
    await wait(320);
    $('.static').classList.add('on'); $('.bigplay').textContent = 'PLAY ▶'; $('.bigplay').classList.add('on');
    streak = r.scores.length >= 2 && avg(r.scores) >= STREAK_AT;
    setCounter('ur score', sum(r.scores)); setMeter();
    setQuestion(Math.min(r.q, 4), { instant: true });
    setState(streak ? 'streak' : 'game');
    await wait(1000);
    $('.static').classList.remove('on'); $('.bigplay').classList.remove('on'); tape.className = 'tape';
    root.classList.remove('tuning'); layout();
  }
  async function tuneOut() {
    $('.static').classList.add('on'); $('.bigplay').textContent = '⏏ EJECT'; $('.bigplay').classList.add('on');
    await wait(450);
    streak = false; $('.chart').className = 'chart'; $('.vivian').className = 'vivian'; root.classList.remove('viv-on');
    setState('home');
    await wait(700);
    $('.static').classList.remove('on'); $('.bigplay').classList.remove('on');
    setCounter('ur score', 0);
  }

  function setPrompt(text, credit) { const p = $('.prompt'); p.classList.toggle('credit', credit); p.textContent = text; fit(p); }
  function setQuestion(i, o = {}) {
    qi = i;
    $('.tab').innerHTML = `<span class="hearts">${hearts()}</span> Q${i + 1}/5 · <span class="hb">hosted by </span>${M[Q().host].name}`;
    setPrompt(Q().prompt, false);
    $('.result').innerHTML = '&nbsp;'; $('.result').classList.remove('on', 'bad'); $('.result').style.fontSize = '';
    $('.chart').className = 'chart';
    inp.value = ''; inp.className = 'inp'; inp.placeholder = MOBILE ? 'tap here 2 type!!' : 'type ur answer!!';
    hideHint(); setBtn('Submit!!'); $('.ptime b').textContent = '0:' + pad2(SECS); $('.ptime').classList.remove('low', 'idle');
    if (state !== 'home') { applyMoves(); placeFigs(!o.instant); setMarquee(state === 'game' ? MQ.game(i) : MQ.streak); }
  }

  let clock = 0;
  function startClock() {
    clearInterval(clock);
    const el = $('.ptime'), num = $('.ptime b');
    const tick = () => {
      const left = Math.max(0, (rec(DAY).deadline - Date.now()) / 1000);
      num.textContent = '0:' + pad2(Math.ceil(left)); el.classList.toggle('low', left <= 5);
      if (left <= 0) { clearInterval(clock); onTimeout(); }
    };
    tick(); clock = setInterval(tick, 200);
  }
  function stopClock() { clearInterval(clock); $('.ptime').classList.remove('low'); }

  function startQuestion(i, resume) {
    const r = rec(DAY);
    if (qi !== i) setQuestion(i);
    if (!(resume && r.deadline && r.q === i)) r.deadline = Date.now() + SECS * 1000;   // a refresh doesn't reset the clock
    r.q = i; save();
    phase = 'ask';
    startClock();
    if (!MOBILE || document.activeElement === inp) inp.focus({ preventScroll: true });
  }

  /* typing is only allowed while a question is open */
  inp.addEventListener('beforeinput', e => { if (phase !== 'ask') e.preventDefault(); });
  inp.addEventListener('input', () => { inp.classList.remove('nope', 'fix'); if (pending && inp.value !== pending) hideHint(); });
  inp.addEventListener('keydown', e => { if (e.key === 'Enter') { e.preventDefault(); onSubmit(); } });

  /* ---- Krillion-style: a guess that isn't a title gets ONE reasonable match, put in the box to confirm or edit.
     Proposals come from everything the question knows, right and wrong (see levels/dictionary.json),
     so a proposal is a nudge, not a giveaway. ---- */
  let pending = null;
  const hintEl = $('.hint');
  function showHint(from, title) {
    pending = title;
    hintEl.querySelector('.hf').textContent = `“${from.trim()}”`;
    hintEl.querySelector('.ht').textContent = `“${title}”`;
    const a = root.getBoundingClientRect(), b = inp.getBoundingClientRect();
    hintEl.style.left = (b.left - a.left + b.width / 2) / scaleNow + 'px';
    hintEl.style.bottom = (BASE.h - (b.top - a.top) / scaleNow + 8) + 'px';
    hintEl.classList.remove('on'); void hintEl.offsetWidth; hintEl.classList.add('on');   // pop again for each new proposal
  }
  function hideHint() { pending = null; hintEl.classList.remove('on'); }
  btn.addEventListener('pointerdown', e => { if (document.activeElement === inp) e.preventDefault(); });   // keep the keyboard up
  btn.addEventListener('click', onSubmit);
  function onSubmit() { if (phase === 'ask') guess(); else if (phase === 'reveal') next(); }

  function commit(pts, title) {
    const r = rec(DAY);
    r.scores.push(pts); r.picks.push({ a: title, pts, typed: inp.value }); r.q = qi + 1; r.deadline = 0; save();
  }
  async function guess() {
    const typed = inp.value, res = Match.judge(Q(), catalog, typed);
    if (res.kind === 'empty') { Rig.retrigger(panel, 'shake', 500); inp.focus({ preventScroll: true }); return; }
    if (res.kind === 'propose') {
      showHint(typed, res.title);
      $('.result').innerHTML = '&nbsp;'; $('.result').classList.remove('on', 'bad'); $('.chart').className = 'chart';   // clear the last "nope"
      inp.value = res.title; inp.classList.remove('nope'); inp.classList.add('fix');
      inp.focus({ preventScroll: true }); inp.setSelectionRange(res.title.length, res.title.length);
      sparkleAt(inp, 5);
      return;
    }
    hideHint();
    if (res.kind === 'right') {
      phase = 'judging'; stopClock(); commit(res.pts, res.title);
      if (inp.value !== res.title) await morph(res.title);
      return reveal(res);
    }
    reject(res.line);
  }
  /* a wrong guess costs nothing but time */
  function reject(line) {
    inp.classList.add('nope'); inp.focus({ preventScroll: true }); inp.setSelectionRange(0, inp.value.length);
    Rig.retrigger(panel, 'shake', 500);
    const out = $('.result');
    out.innerHTML = `~*${esc(line)}*~`; out.classList.add('bad'); fitResult(); Rig.retrigger(out, 'on', 2100);
    Rig.retrigger(hostFig(), 'flop', 1550);
    const ch = $('.chart'); ch.className = 'chart bad retry';
    ch.querySelector('small').textContent = 'nope!'; ch.querySelector('b').textContent = '✕'; ch.querySelector('span').innerHTML = 'keep<br>guessing!!';
    void ch.offsetWidth; ch.classList.add('show');
  }
  /* the clock hit zero: whatever is in the box is submitted, and a close typo still counts */
  async function onTimeout() {
    if (phase !== 'ask') return;
    phase = 'judging';
    $('.ptime b').textContent = '0:00';
    hideHint();
    Rig.retrigger($('.timesup'), 'show', 1700);
    const res = Match.judge(Q(), catalog, inp.value, { timeout: true });
    if (res.kind === 'right') { commit(res.pts, res.title); await wait(650); if (inp.value !== res.title) await morph(res.title); return reveal(res); }
    commit(0, null); await wait(650); reveal(null);
  }
  async function morph(to) {
    inp.classList.remove('nope'); inp.classList.add('fix');
    const abc = 'abcdefghijklmnopqrstuvwxyz', step = Math.max(18, Math.min(45, 420 / to.length));
    for (let i = 0; i <= to.length; i++) { inp.value = to.slice(0, i) + [...to.slice(i)].map(c => c === ' ' ? ' ' : abc[Math.random() * 26 | 0]).join(''); await wait(step); }
    inp.value = to; sparkleAt(inp, 8);
    await wait(200);
  }
  function reveal(res) {
    phase = 'reveal'; stopClock();
    const r = rec(DAY), ok = !!res, pts = ok ? res.pts : 0, k = tierOf(pts);
    const out = $('.result');
    out.innerHTML = ok ? resultLine(k) : "~*time's up!!*~ :(";
    out.classList.toggle('bad', !ok); fitResult(); Rig.retrigger(out, 'on', 2100);
    if (ok) setPrompt(res.credit, true);
    else { const common = Q().answers.reduce((a, b) => (b.pts < a.pts ? b : a)); setPrompt(`✕ could've said: ${common.a}`, true); }
    const ch = $('.chart');
    ch.className = 'chart ' + (ok ? 'c' + k : 'bad');
    ch.querySelector('small').textContent = ok ? 'debuts at' : 'did not chart';
    ch.querySelector('b').textContent = ok ? '#' + (6 - k) : '✕';
    ch.querySelector('span').textContent = '+' + pts;
    void ch.offsetWidth; ch.classList.add('show');
    $('.tab .hearts').innerHTML = hearts();
    countTo(sum(r.scores)); setMeter();
    if (ok) { figs.forEach((f, i) => setTimeout(() => Rig.retrigger(f, 'jump', 700), i * 60)); sparkleAt(out, 10); }
    else Rig.retrigger(hostFig(), 'flop', 1550);
    setBtn(qi < 4 ? 'next »' : 'results »', true);
    setTimeout(() => { if (r.scores.length >= 2) setStreak(avg(r.scores) >= STREAK_AT); }, 1150);
    if (qi >= 4) { clearTimeout(autoFinish); autoFinish = setTimeout(finish, 2300); }   // last question: on to the results by itself
  }
  let autoFinish = 0;
  function next() {
    if (phase !== 'reveal') return;
    if (qi >= 4) return finish();
    startQuestion(qi + 1, false);
  }
  function setStreak(on) {
    if (on === streak || state === 'home') return; streak = on;
    if (on) {
      Rig.retrigger($('.flash'), 'go', 500); setState('streak'); vivian();
      setTimeout(() => figs.forEach((f, i) => setTimeout(() => Rig.retrigger(f, 'jump', 700), i * 70)), 500);
    } else { setState('game'); Rig.retrigger($('.lost'), 'show', 2000); }
  }
  let vivAt = 0;
  function vivian() {
    vivAt = Date.now();
    root.classList.add('viv-on');
    Rig.retrigger($('.vivian'), 'show', 2600);
    const wide = MOBILE ? [300, 170] : [520, 220];
    [150, 400, 700, 1000].forEach(d => setTimeout(() => sparkle(BASE.w / 2, 250, 10, ...wide), d));
    clearTimeout(root._viv); root._viv = setTimeout(() => root.classList.remove('viv-on'), 2300);
  }

  /* straight to the results; a great day gets one more VIVIAN first (unless streak mode just played it) */
  async function finish() {
    if (phase !== 'reveal') return;
    phase = 'final'; clearTimeout(autoFinish);
    const r = rec(DAY); r.done = true; r.q = 5; r.deadline = 0; save();
    const i = DAYS.indexOf(DAY), nextN = i + 1 < DAYS.length ? i + 2 : 0;
    setMarquee(MQ.end(sum(r.scores), DAY < today(), nextN, DAY > today()));
    inp.blur(); setBtn('results »', true);
    if (avg(r.scores) >= STREAK_AT) {
      const since = Date.now() - vivAt;
      if (since > 3000) { vivian(); await wait(2500); } else await wait(2500 - since);
    }
    showRecap(true);
  }

  /* ================= the recap ================= */
  function showRecap(fromGame) {
    const r = rec(DAY), b = bits(DAY), n = DAYS.indexOf(DAY) + 1;
    $('.recap h4').textContent = `♥ quiz #${n} ~ ${b.dow} ${b.mon} ${b.d} ♥`;
    $('.recap ol').innerHTML = level.questions.map((q, i) => {
      const p = r.picks[i] || { a: null, pts: 0 }, k = tierOf(p.pts), rr = Match.rarest(q), pick = rr.titles[(n * 7 + i * 3) % rr.titles.length];
      return `<li data-i="${i}" class="${p.a ? 't' + k : ''}"><i>${p.a ? '♥' : '✕'}</i><span class="rq">Q${i + 1} · ${esc(q.prompt)}</span>`
        + `<span class="ra">${p.a ? '“' + esc(p.a) + '”' : 'time ran out'}</span><span class="rp">${p.a ? `${TIERS[k].name} +${p.pts}` : '+0'}</span>`
        + `<span class="rr">${p.a && p.pts === rr.pts ? 'u got the rarest tier!!' : `a rarest answer: ${esc(pick)} (+${rr.pts})`} · <u>see all ${q.answers.length} answers »</u></span></li>`;
    }).join('');
    const tot = sum(r.scores), a = Math.round(avg(r.scores));
    $('.recap .tot').innerHTML = avg(r.scores) >= STREAK_AT ? `${tot} pts ~ avg ${a} ~ that's what makes you <span class="rb">vivian</span>` : `${tot} pts ~ avg ${a}`;
    $('.recap .copy').textContent = navigator.share && MOBILE ? 'send my score ♥' : 'copy my score ♥';
    $('.recap .back').textContent = fromGame ? 'back 2 the shrine »' : 'close ✕';
    recapFromGame = fromGame;
    $('.recap').classList.remove('all');
    root.classList.add('recap-on');
  }

  /* ---- every answer to one question, colour-coded by tier (opened from the results) ---- */
  let ansView = null;
  function showAnswers(i) {
    const q = level.questions[i], p = rec(DAY).picks[i] || { a: null, pts: 0 }, k = tierOf(p.pts);
    const list = Match.answerList(q, catalog).sort((a, b) => (b.pts - a.pts) || a.title.localeCompare(b.title));
    ansView = { list, k: 'all', you: p.a };
    $('.ans-q').textContent = `Q${i + 1} · ${q.prompt}`;
    $('.ans-you').innerHTML = p.a ? `u said <b class="tn t${k}">“${esc(p.a)}”</b> · ${TIERS[k].name} +${p.pts}` : 'time ran out on this one :(';
    const count = t => list.filter(a => tierOf(a.pts) === t).length;
    $('.ans-chips').innerHTML = `<button type="button" class="chip on" data-k="all">All <b>${list.length}</b></button>`
      + [5, 4, 3, 2, 1, 0].filter(count).map(t => `<button type="button" class="chip t${t}" data-k="${t}"><i>♥</i> ${TIERS[t].name} <b>${count(t)}</b></button>`).join('');
    $('.ans-find').value = '';
    $('.recap').classList.add('all');
    renderAnswers();   // after the list is visible, so it starts at the top
  }
  function renderAnswers() {
    const { list, k, you } = ansView, f = Match.norm($('.ans-find').value);
    const rows = list.filter(a => (k === 'all' || tierOf(a.pts) === k) && (!f || Match.norm(a.title + ' ' + a.note).includes(f)));
    $('.ans-list').innerHTML = rows.length ? rows.map(a => {
      const t = tierOf(a.pts), me = a.title === you;
      return `<li class="t${t}${me ? ' you' : ''}"><i>♥</i><span class="at">${esc(a.title)}${me ? ' <em>← u!!</em>' : ''}${a.note ? `<small>${esc(a.note)}</small>` : ''}</span><b>+${a.pts}</b></li>`;
    }).join('') : '<li class="none">no answers like that :(</li>';
    $('.ans-list').scrollTop = 0;
    root.querySelectorAll('.chip').forEach(c => c.classList.toggle('on', c.dataset.k === String(k)));
  }
  function hideAnswers() { $('.ans-find').blur(); $('.recap').classList.remove('all'); ansView = null; }
  $('.recap ol').addEventListener('click', e => { const li = e.target.closest('li[data-i]'); if (li) showAnswers(+li.dataset.i); });
  $('.ans-chips').addEventListener('click', e => { const c = e.target.closest('.chip'); if (!c) return; ansView.k = c.dataset.k === 'all' ? 'all' : +c.dataset.k; renderAnswers(); });
  $('.ans-find').addEventListener('input', renderAnswers);
  $('.ans-back').addEventListener('click', hideAnswers);
  /* phone: while searching, the keyboard covers the bottom, so the list shrinks to fit above it */
  $('.ans-find').addEventListener('focus', () => { if (MOBILE) { root.classList.add('kb-search'); setTimeout(() => { scrollTo(0, 0); layout(); }, 60); } });
  $('.ans-find').addEventListener('blur', () => { root.classList.remove('kb-search'); layout(); });
  async function closeRecap() {
    if (!root.classList.contains('recap-on')) return;
    hideAnswers();
    root.classList.remove('recap-on');
    if (recapFromGame) { phase = 'tuning'; await tuneOut(); }
    phase = 'idle'; renderHome();
  }
  $('.recap .back').addEventListener('click', closeRecap);
  $('.recap-dim').addEventListener('click', () => { if (!recapFromGame) closeRecap(); });
  $('.recap .copy').addEventListener('click', async () => {
    const r = rec(DAY), n = DAYS.indexOf(DAY) + 1, b = $('.recap .copy');
    const row = r.picks.map(p => (p.a ? TIERS[tierOf(p.pts)].emo : '✖️')).join('');
    const text = `♥ One Dirillion #${n} ♥\n${row}\n${sum(r.scores)} pts` + (avg(r.scores) >= STREAK_AT ? " ✨ that's what makes me vivian ✨" : '');
    const done = msg => { b.textContent = msg; setTimeout(() => { b.textContent = navigator.share && MOBILE ? 'send my score ♥' : 'copy my score ♥'; }, 1800); };
    if (navigator.share && MOBILE) { try { await navigator.share({ text }); return done('sent!! ♥'); } catch (e) { if (e.name === 'AbortError') return; } }
    try { await navigator.clipboard.writeText(text); return done('copied!! ♥'); } catch (e) { /* fall back below */ }
    const ta = document.createElement('textarea'); ta.value = text; ta.style.position = 'fixed'; ta.style.opacity = '0'; document.body.appendChild(ta); ta.select();
    try { document.execCommand('copy'); done('copied!! ♥'); } catch (e) { done('couldnt copy :('); }
    ta.remove();
  });

  /* ================= head gags, now and then ================= */
  setInterval(() => {
    if (document.hidden || phase === 'tuning' || root.classList.contains('recap-on')) return;
    if (Math.random() < .55) Rig.gags[Rig.pick(['spin', 'spin', 'spin', 'big', 'cutout', 'swap'])](root);
  }, 3200);

  /* keep the countdown ticking, and unlock a day that arrives while the tab is open */
  const refreshHome = () => { if (!document.hidden && phase === 'idle' && state === 'home' && DAY) renderHome(); };
  document.addEventListener('visibilitychange', refreshHome);
  setInterval(refreshHome, 30000);

  /* ================= start ================= */
  setCounter('ur score', 0);
  setState('home', { instant: true });
  layout();
  Rig.loadPhotos('public/heads/');
  try {
    const [index, cat, dict] = await Promise.all([getJSON('levels/index.json'), getJSON('levels/catalog.json'), getJSON('levels/dictionary.json').catch(() => null)]);
    catalog = cat; catalog.dict = dict; DAYS = index.days.slice().sort();
    const av = avail(); DAY = av.length ? av[av.length - 1] : DAYS[0];   // newest quiz that's out, or quiz #1 before launch
    level = await loadLevel(DAY);
    phase = 'idle'; renderHome();
  } catch (e) {
    console.error(e);
    $('.h-enter small').textContent = location.protocol === 'file:' ? "open me thru a web server!! (see the README)" : "uh oh!! the quiz didn't load :( try refreshing";
    $('.enter-btn').classList.add('wait');
  }
  window.ODG = { get phase() { return phase; }, get state() { return state; }, get day() { return DAY; }, get q() { return qi; }, save: () => SAVE };   // for tests
})();
