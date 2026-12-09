/* Stick-figure rig: shared by the design prototypes (and later the game).
   Classic script (no modules) so pages also work when opened straight from disk. */
(function () {
  const MEMBERS = [
    { id: 'harry', name: 'Harry', hair: '#4a2f1d', style: 'curls' },
    { id: 'niall', name: 'Niall', hair: '#e9c35b', style: 'quiff' },
    { id: 'louis', name: 'Louis', hair: '#7b5434', style: 'fringe' },
    { id: 'liam',  name: 'Liam',  hair: '#5e4128', style: 'short' },
    { id: 'zayn',  name: 'Zayn',  hair: '#1c1717', style: 'tall' },
  ];
  const M = Object.fromEntries(MEMBERS.map(m => [m.id, { ...m, photos: [] }]));

  /* placeholder heads: paper cut-outs */
  const HAIR = {
    curls: c => `<g fill="${c}">${[[24,40,12],[36,27,13],[50,22,14],[64,27,13],[76,40,12],[19,54,9],[81,54,9],[30,36,10],[70,36,10]].map(([x,y,r]) => `<circle cx="${x}" cy="${y}" r="${r}"/>`).join('')}</g>`,
    quiff: c => `<path fill="${c}" d="M17 56 Q14 26 38 20 Q56 2 80 18 Q88 32 83 56 Q74 36 52 38 Q30 36 17 56Z"/>`,
    fringe: c => `<path fill="${c}" d="M16 58 Q12 22 50 18 Q88 20 84 56 Q82 42 74 38 Q52 52 24 50 Q18 52 16 58Z"/>`,
    short: c => `<path fill="${c}" d="M18 52 Q18 22 50 20 Q82 22 82 52 Q78 36 50 34 Q22 36 18 52Z"/>`,
    tall: c => `<path fill="${c}" d="M19 52 Q16 28 30 20 Q36 0 60 2 Q84 8 80 30 Q84 42 81 52 Q72 34 50 34 Q28 34 19 52Z"/>`,
  };
  const STROKE = 'fill="none" stroke="#1d1b18" stroke-width="3.5" stroke-linecap="round"';
  const EXPR = {
    smile: `<circle cx="39" cy="64" r="4"/><circle cx="61" cy="64" r="4"/><path d="M38 80 Q50 91 62 80" ${STROKE}/>`,
    grin:  `<path d="M34 66 Q39 59 44 66 M56 66 Q61 59 66 66" ${STROKE}/><path d="M35 77 H65 Q63 93 50 93 Q37 93 35 77Z"/><ellipse cx="50" cy="89" rx="7" ry="4" fill="#ff7aa8"/>`,
    wink:  `<path d="M34 64 Q39 59 44 64" ${STROKE}/><circle cx="61" cy="64" r="4"/><path d="M39 81 Q53 89 63 77" ${STROKE}/>`,
    shock: `<circle cx="39" cy="63" r="5.5"/><circle cx="61" cy="63" r="5.5"/><circle cx="41" cy="61" r="1.6" fill="#fff"/><circle cx="63" cy="61" r="1.6" fill="#fff"/><ellipse cx="50" cy="84" rx="6.5" ry="8.5"/>`,
  };
  const EXPRS = Object.keys(EXPR);
  function headSVG(m, expr) {
    return `<svg viewBox="0 0 100 106" aria-hidden="true">
      <ellipse cx="50" cy="62" rx="36" ry="42" fill="none" stroke="#9b958a" stroke-width="1.6" stroke-dasharray="4 4"/>
      <ellipse cx="50" cy="62" rx="32" ry="38" fill="#fffaf0" stroke="#1d1b18" stroke-width="3"/>
      <ellipse cx="32" cy="77" rx="6" ry="3.5" fill="#ff9db5" opacity=".55"/><ellipse cx="68" cy="77" rx="6" ry="3.5" fill="#ff9db5" opacity=".55"/>
      ${HAIR[m.style](m.hair)}
      <g fill="#1d1b18">${EXPR[expr]}</g></svg>`;
  }
  function renderFace(h) {
    const m = M[h.dataset.face], v = +h.dataset.v || 0, el = h.querySelector('.face');
    if (!m || !el) return;
    el.innerHTML = m.photos.length
      ? `<img alt="${m.name}" src="${m.photos[v % m.photos.length]}">`
      : headSVG(m, EXPRS[v % EXPRS.length]);
  }

  const HEAD = `<div class="head-wrap"><div class="head"><div class="face"></div></div></div>`;
  const RIG = `<div class="hop"><div class="rig">${HEAD}<div class="torso"><div class="limb arm l"><div class="limb fore"></div></div><div class="limb arm r"><div class="limb fore"></div></div><div class="limb leg l"><div class="limb shin"></div></div><div class="limb leg r"><div class="limb shin"></div></div></div></div></div>`;

  function buildFig(el, id, opts = {}) {
    el.classList.add('fig', 'holder');
    el.dataset.m = id; el.dataset.face = id; el.dataset.v = 0;
    el.innerHTML = RIG + (opts.tag ? `<div class="tag">${M[id].name}</div>` : '');
    el.addEventListener('click', () => retrigger(el.querySelector('.head'), 'spin', 1300));
    renderFace(el);
    return el;
  }
  function buildHead(el, id) {
    el.classList.add('holder'); el.dataset.face = id; el.dataset.v = 0; el.innerHTML = HEAD; renderFace(el); return el;
  }

  function retrigger(el, cls, ms) {
    el.classList.remove(cls); void el.offsetWidth; el.classList.add(cls);
    clearTimeout(el['_t' + cls]); el['_t' + cls] = setTimeout(() => el.classList.remove(cls), ms);
  }
  function flip(h, change) {
    const head = h.querySelector('.head'); head.classList.add('flip');
    setTimeout(() => { change(); renderFace(h); head.classList.remove('flip'); }, 170);
  }
  const pick = a => a[Math.floor(Math.random() * a.length)];
  function derange(a) { let b; do { b = a.slice().sort(() => Math.random() - .5); } while (b.some((x, i) => x === a[i])); return b; }
  const figsIn = c => [...c.querySelectorAll('.fig')];

  const gags = {
    spin(c) { const f = pick(figsIn(c)); retrigger(f.querySelector('.head'), 'spin', 1300); return f; },
    big(c) { const f = pick(figsIn(c)); retrigger(f.querySelector('.head'), 'big', 1900); return f; },
    cutout(c) { c.querySelectorAll('.holder').forEach((h, i) => setTimeout(() => flip(h, () => h.dataset.v = +h.dataset.v + 1), i * 70)); },
    swap(c) {
      if (c._swapped) return; c._swapped = true;
      const fs = figsIn(c), order = derange(fs.map(f => f.dataset.face));
      fs.forEach((f, i) => flip(f, () => f.dataset.face = order[i]));
      setTimeout(() => { fs.forEach(f => flip(f, () => f.dataset.face = f.dataset.m)); c._swapped = false; }, 2600);
    },
  };

  /* look for real photo cut-outs: <id>.png or <id>-1.png … <id>-6.png */
  const probe = src => new Promise(r => { const i = new Image(); i.onload = () => r(src); i.onerror = () => r(null); i.src = src; });
  async function loadPhotos(base) {
    for (const m of MEMBERS) {
      const files = [`${m.id}.png`, ...[1, 2, 3, 4, 5, 6].map(n => `${m.id}-${n}.png`)];
      M[m.id].photos = (await Promise.all(files.map(f => probe(base + f)))).filter(Boolean);
    }
    document.querySelectorAll('.holder').forEach(renderFace);
    return MEMBERS.map(m => ({ id: m.id, photos: M[m.id].photos.length }));
  }

  window.Rig = { MEMBERS, M, buildFig, buildHead, renderFace, retrigger, flip, pick, gags, loadPhotos };
})();
