/* Answer matching for the One Dirillion game. Pure functions, no DOM: the game loads it as a classic
   script (window.Match) and the tests load it in Node (module.exports).

   Strict on purpose: a guess only ever snaps to something in the question's pool (right answers and
   known wrong ones alike), and only when it is close, so a random word can't turn into 100 points. */
(function (root) {
  'use strict';

  const FOLD = { 'æ': 'ae', 'ø': 'o', 'ß': 'ss', 'œ': 'oe', 'ł': 'l', 'đ': 'd', 'þ': 'th' };

  /* lower case, no accents, & → and, apostrophes and dots dropped (A.M. → am), other punctuation → space,
     a leading "the" dropped */
  function norm(s) {
    return String(s).toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '')
      .replace(/[æøßœłđþ]/g, c => FOLD[c])
      .replace(/&/g, ' and ').replace(/['’‘`´.]/g, '').replace(/[^a-z0-9]+/g, ' ').trim()
      .replace(/^the /, '');
  }
  const compact = s => s.replace(/ /g, '');
  const sortedWords = s => s.split(' ').sort().join(' ');

  /* optimal-string-alignment distance (a swap of two letters counts as one), giving up past max */
  function distance(a, b, max) {
    if (Math.abs(a.length - b.length) > max) return max + 1;
    let prev2 = null, prev = Array.from({ length: b.length + 1 }, (_, j) => j);
    for (let i = 1; i <= a.length; i++) {
      const cur = [i]; let rowMin = i;
      for (let j = 1; j <= b.length; j++) {
        let v = Math.min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (a[i - 1] === b[j - 1] ? 0 : 1));
        if (i > 1 && j > 1 && a[i - 1] === b[j - 2] && a[i - 2] === b[j - 1]) v = Math.min(v, prev2[j - 2] + 1);
        cur[j] = v; if (v < rowMin) rowMin = v;
      }
      if (rowMin > max) return max + 1;
      prev2 = prev; prev = cur;
    }
    return prev[b.length];
  }
  /* typos allowed, by the length of the thing being matched: short names must be exact */
  const allowed = n => n <= 3 ? 0 : n <= 7 ? 1 : n <= 12 ? 2 : 3;

  const firstName = artist => artist.split(' ')[0];
  const words = t => t.replace(/\(([^)]*)\)/g, '$1').split(/\s+/).filter(w => /[a-z0-9]/i.test(w)).length;

  /* ---- build a question's pool: every entry it can recognise, right or wrong ---- */
  function entry(title, extra) {
    const keys = new Set([norm(title), norm(title.replace(/\s*\([^)]*\)/g, '')), ...(extra.aka || []).map(norm)]);
    keys.delete('');
    return { title, ...extra, keys: [...keys] };
  }
  function prepare(q, catalog) {
    if (q._pool) return q._pool;
    const entries = [];
    if (q.pool === 'own') {
      for (const a of q.answers) entries.push(entry(a.a, { aka: a.aka, right: true, pts: a.pts, credit: a.credit }));
      for (const d of q.decoys || []) entries.push(entry(d, { right: false }));
    } else {
      const ans = q.answers;
      /* an answer names its song by title, plus `by` ('1D' or the solo artist) when the title isn't unique */
      const isAnswer = (s, artist) => ans.find(a => a.a === s.title &&
        (a.by ? a.by === artist : artist === '1D' || !a.credit || a.credit.startsWith(artist + ' ·')));
      const both = q.pool === 'all';   // 1D and solo songs alike
      for (const s of catalog.songs) {
        const a = (q.pool === 'songs' || both) && isAnswer(s, '1D');
        entries.push(entry(s.title, { aka: s.aka, kind: '1d', album: s.album, year: s.year, single: s.single, right: !!a, pts: a ? a.pts : 0, credit: a && a.credit }));
      }
      for (const s of catalog.solo) {
        const a = (q.pool === 'solo' || both) && isAnswer(s, s.artist);
        entries.push(entry(s.title, { aka: s.aka, kind: 'solo', artist: s.artist, album: s.album, year: s.year, released: s.released, single: s.single, right: !!a, pts: a ? a.pts : 0, credit: a && a.credit }));
      }
    }
    /* the question's suggestion dictionary (cities, people, other songs...): wrong, but suggestable and recognisable,
       so a name in the suggestions doesn't give away that it's right. Anything that is (or spells) an answer is skipped. */
    const dict = q.dict && catalog.dict && catalog.dict[q.dict];
    if (dict) {
      const base = { q, entries: entries.slice() }, seen = new Set(entries.flatMap(e => e.keys));
      for (const item of dict) {
        const title = typeof item === 'string' ? item : item.t, e = entry(title, { right: false, kind: 'dict', by: item.by });
        if (e.keys.some(k => seen.has(k))) continue;
        const hit = lookup(base, title, false);
        if (hit && hit.e.right) continue;
        e.keys.forEach(k => seen.add(k)); entries.push(e);
      }
    }
    return (q._pool = { q, entries });
  }

  /* ---- find what she meant ---- */
  function lookup(pool, text, timeout) {
    const t = norm(text);
    if (!t) return null;
    const tc = compact(t), ts = sortedWords(t);
    let best = [], bestScore = Infinity;
    const offer = (e, score) => {
      if (score < bestScore) { bestScore = score; best = [e]; }
      else if (score === bestScore && !best.includes(e)) best.push(e);
    };
    for (const e of pool.entries) {
      for (const k of e.keys) {
        if (k === t) { offer(e, 0); continue; }
        if (k.includes(' ') && sortedWords(k) === ts) { offer(e, 0.5); continue; }
        const kc = compact(k), max = allowed(kc.length);
        if (!max || tc.length < 4 || (kc.length < 8 && kc[0] !== tc[0])) continue;   // short names: a typo can't be in the first letter (banana ≠ Na Na Na), and a 3-letter guess must be exact (lol ≠ Loml)
        const d = distance(tc, kc, max);
        if (d <= max) offer(e, d);
      }
    }
    if (best.length) {
      /* a tie between a right answer and a wrong one (Harry's "Golden" vs Zayn's) goes to the right one */
      const rights = best.filter(e => e.right);
      const pickFrom = rights.length ? rights : best;
      pickFrom.sort((a, b) => Math.abs(a.title.length - text.length) - Math.abs(b.title.length - text.length) || b.pts - a.pts);
      return { e: pickFrom[0], how: bestScore === 0 ? 'exact' : 'typo' };
    }
    /* the whole title inside a longer guess: "thats what makes you beautiful", "the song little things".
       Only titles of 2+ words and 8+ letters, with at most 2 extra words, longest title wins */
    const tw = t.split(' ').length;
    let within = null;
    for (const e of pool.entries) for (const k of e.keys) {
      const kw = k.split(' ').length;
      if (kw >= 2 && compact(k).length >= 8 && tw - kw <= 2 && tw > kw && (' ' + t + ' ').includes(' ' + k + ' ')
        && (!within || k.length > within.k.length || (k.length === within.k.length && e.right && !within.e.right))) within = { e, k };
    }
    if (within) return { e: within.e, how: 'within' };
    /* when the clock runs out, a half-typed answer counts if it can only be one thing */
    if (timeout && tc.length >= 4) {
      const hits = new Set();
      for (const e of pool.entries) for (const k of e.keys) if (k.startsWith(t) && t.length * 2 >= k.length) hits.add(e);
      if (hits.size === 1) return { e: [...hits][0], how: 'prefix' };
    }
    return null;
  }

  function fill(tpl, e) {
    return tpl.replace(/\{(\w+)\}/g, (m, k) =>
      k === 'album' ? e.album : k === 'year' ? (e.released || e.year) : k === 'single' ? (e.single || '') : k === 'words' ? words(e.title)
        : k === 'first' ? e.title[0].toUpperCase() : k === 'artist' ? (e.artist || 'One Direction') : m);
  }
  const DICT_LINE = 'hmm... not on our list :(';
  function wrongLine(q, e) {
    const nk = q.nope && Object.keys(q.nope).find(k => k === e.title || e.keys.includes(norm(k)));
    if (nk) return q.nope[nk];
    if (e.kind === 'dict') {
      if (q.dictLine) return q.dictLine.replace('{by}', e.by || '').replace('{title}', e.title);   // e.g. "that's {by}, not Taylor!!"
      return e.by ? `that's ${e.by}, not ${q.pool === 'solo' ? 'one of the boys' : q.pool === 'all' ? '1D or the boys' : '1D'}!!` : DICT_LINE;
    }
    if (q.pool === 'songs' && e.kind === 'solo') return `that's a ${firstName(e.artist)} solo song!! we need 1D`;
    if (q.pool === 'solo' && e.kind === '1d') return "that's a One Direction song!! we need a solo one";
    return /\{\w+\}/.test(q.why) && q.pool === 'own' ? q.why.replace(/\{\w+\}/g, '') : fill(q.why, e);
  }
  const UNKNOWN_SONG = 'hmm... never heard of that one!! check ur spelling?';

  /* the credit line shown after a right answer */
  function credit(q, e) {
    if (q.pool === 'own') return e.credit ? `★ ${e.title} · ${e.credit}` : `★ ${e.title}`;
    if (e.credit) return `♪ “${e.title}” · ${e.credit}`;
    return `♪ “${e.title}” · ${e.album} (${e.year})`;
  }

  /* judge a guess:
     { kind:'right', title, pts, credit } · { kind:'wrong', title, line } · { kind:'propose', title } · { kind:'unknown', line } · { kind:'empty' }
     A guess only counts as typed when it IS a title or alias (case, accents, punctuation and word order aside).
     Otherwise it may get one right answer to confirm ("tay" → Taylor Swift); a proposal is never wrong.
     When the clock runs out there's no time to confirm, so typos, half-typed answers and anything that would have
     been proposed count. */
  function judge(q, catalog, text, opts = {}) {
    if (!norm(text)) return { kind: 'empty' };
    const pool = prepare(q, catalog);
    let hit = opts.timeout ? lookup(pool, text, true) : exact(pool, text);
    /* at time-out, anything that would have been proposed counts: no time to confirm it */
    if (!hit && opts.timeout) { const p = propose(pool, text); if (p) hit = { e: p.e, how: 'proposed' }; }
    if (!hit) {
      if (q.nope) for (const k in q.nope) if (norm(k) === norm(text)) return { kind: 'wrong', title: k, line: q.nope[k] };
      if (!opts.timeout) { const p = propose(pool, text); if (p) return { kind: 'propose', title: p.title, how: p.how }; }
      return { kind: 'unknown', line: q.pool === 'own' ? q.why : UNKNOWN_SONG };
    }
    const e = hit.e;
    if (e.right) return { kind: 'right', title: e.title, pts: e.pts, credit: credit(q, e), how: hit.how };
    return { kind: 'wrong', title: e.title, line: wrongLine(q, e), how: hit.how };
  }
  /* the guess is a title or alias: same letters, maybe a different word order */
  function exact(pool, text) {
    const t = norm(text), ts = sortedWords(t), best = [];
    for (const e of pool.entries) if (e.keys.some(k => k === t || (k.includes(' ') && sortedWords(k) === ts))) best.push(e);
    if (!best.length) return null;
    return { e: best.find(e => e.right) || best[0], how: 'exact' };   // the same title on a right and a wrong entry (Harry's "Golden" vs Zayn's) counts as right
  }

  /* the rarest answers to a question, for the recap */
  function rarest(q) {
    const top = Math.max(...q.answers.map(a => a.pts));
    return { pts: top, titles: q.answers.filter(a => a.pts === top).map(a => a.a) };
  }

  /* the one right answer a guess that isn't a title might mean, or null. It's generous on purpose, so probing works
     ("irr" → Irresistible, "music" → an award show, "hadid" → Gigi Hadid), but it only ever proposes a right answer.
     Matches, best first:
     - the start of a title, at least 3 letters ("irr", "lond", "taylor")
     - the whole title inside a longer guess ("thats what makes you beautiful")
     - extra words in front of the start of a title ("thats what makes you beau")
     - a whole later word of 5+ letters ("swift" → Taylor Swift, "hadid", "music")
     - every word started, 6+ letters in all ("makes beauti")
     - a close typo, or a typo in the start of a long title ("irresistab")
     Wrong entries (other songs, decoys, the dictionary) only get in the way when the guess is nearly their whole
     title ("shake it of", "reykjav", "bela hadid"): then nothing is proposed rather than steering her somewhere else.
     When several right answers fit equally, the most common one (fewest points) is proposed, so probing finds the
     obvious answer, not the rarest. */
  function propose(pool, text) {
    const t = norm(text);
    if (!t) return null;
    const tc = compact(t), tw = t.split(' ');
    let best = null, block = Infinity;
    const offer = (e, sc, how, strong) => {
      if (!e.right) { if (strong) block = Math.min(block, sc); return; }
      const d = Math.abs(e.title.length - text.trim().length);
      if (!best || sc < best.sc || (sc === best.sc && (e.pts < best.e.pts || (e.pts === best.e.pts &&
        (d < best.d || (d === best.d && e.title.localeCompare(best.e.title) < 0)))))) best = { e, sc, d, how };
    };
    for (const e of pool.entries) for (const k of e.keys) {
      const kc = compact(k), kw = k.split(' ');
      if (k.startsWith(t) && tc.length >= 3) { offer(e, 1, 'start', tc.length * 3 >= kc.length * 2); continue; }
      if (kw.length >= 2 && kc.length >= 8 && tw.length > kw.length && tw.length - kw.length <= 2 && (' ' + t + ' ').includes(' ' + k + ' ')) { offer(e, 1.5, 'within', true); continue; }
      if (tw.length > 2 && [1, 2].some(j => { const r = tw.slice(j); return r.length >= 2 && compact(r.join(' ')).length * 3 >= kc.length && k.startsWith(r.join(' ')) && k !== r.join(' '); })) { offer(e, 1.6, 'within', false); continue; }
      if (tc.length >= 5 && tw.length === 1 && kw.length > 1 && kw.slice(1).includes(t)) { offer(e, 2, 'word', false); continue; }
      if (tw.length > 1 && tc.length >= 6 && tw.every(w => kw.some(x => x.startsWith(w))) && compact(tw.join('')).length * 2 >= kc.length) { offer(e, 3, 'words', false); continue; }
      const max = allowed(kc.length);
      if (max && (kc.length >= 8 || kc[0] === tc[0])) { const d = distance(tc, kc, max); if (d <= max) { offer(e, 4 + d / 10, 'typo', true); continue; } }
      if (tc.length >= 7 && kc.length >= tc.length + 3 && kc[0] === tc[0]) {   // half-typed with a typo: "irresistab"
        const m = allowed(tc.length);
        for (const L of [tc.length - 1, tc.length, tc.length + 1]) if (distance(tc, kc.slice(0, L), m) <= m) { offer(e, 4.5, 'typo', false); break; }
      }
    }
    if (!best || block < best.sc) return null;   // she was nearly typing something wrong: don't steer her onto a right answer
    return { e: best.e, title: best.e.title, how: best.how };
  }

  /* every accepted answer to a question with a short note (credit, or album and year), for the answers list */
  function answerList(q, catalog) {
    return prepare(q, catalog).entries.filter(e => e.right).map(e => ({
      title: e.title, pts: e.pts,
      note: e.credit || (e.album ? (e.kind === 'solo' ? e.artist + ' · ' : '') + `${e.album} (${e.year})` : ''),
    }));
  }

  const api = { norm, distance, allowed, prepare, lookup, judge, rarest, answerList, propose: (q, catalog, text) => { const p = propose(prepare(q, catalog), text); return p && { title: p.title, how: p.how }; } };
  if (typeof module !== 'undefined' && module.exports) module.exports = api; else root.Match = api;
})(typeof window !== 'undefined' ? window : globalThis);
