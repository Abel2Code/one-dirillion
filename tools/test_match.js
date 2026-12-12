/* Tests the answer matcher against the real level files.   node tools/test_match.js */
const fs = require('fs'), path = require('path');
const Match = require('../game/match.js');
const L = p => JSON.parse(fs.readFileSync(path.join(__dirname, '..', 'levels', p), 'utf8'));
const catalog = L('catalog.json'), days = L('index.json').days.map(d => L(d + '.json'));
catalog.dict = L('dictionary.json');

let pass = 0, fail = 0;
const ok = (cond, msg) => { if (cond) pass++; else { fail++; console.log('FAIL', msg); } };
const J1 = (q, text, opts) => Match.judge(q, catalog, text, opts);
/* what she ends up with: a proposed match ("tay" → Taylor Swift) is confirmed by submitting it */
const J = (q, text, opts) => { const r = J1(q, text, opts); return r.kind === 'propose' ? { ...J1(q, r.title, opts), proposed: true } : r; };
const Q = (day, n) => days[day].questions[n];

/* 1. every right answer, and every alias, scores its points */
for (const d of days) for (const q of d.questions) {
  for (const a of q.answers) {
    const r = J(q, a.a);
    ok(r.kind === 'right' && r.title === a.a && (r.pts === a.pts || q.pool === 'solo' || q.pool === 'all'), `${d.date} "${q.prompt}": "${a.a}" → ${JSON.stringify(r)}`);
    for (const k of a.aka || []) { const r2 = J(q, k); ok(r2.kind === 'right' && r2.title === a.a, `alias "${k}" → ${JSON.stringify(r2)}`); }
  }
  for (const dcy of q.decoys || []) { const r = J(q, dcy); ok(r.kind === 'wrong', `${d.date} decoy "${dcy}" → ${r.kind}`); }
}

/* 2. typos: drop or swap a letter in the middle of every answer of 6+ letters; it should still find it */
let typoTried = 0, typoMissed = [];
for (const d of days) for (const q of d.questions) for (const a of q.answers) {
  const t = Match.norm(a.a).replace(/ /g, '');
  if (t.length < 6) continue;
  const i = Math.floor(a.a.length / 2);
  for (const typo of [a.a.slice(0, i) + a.a.slice(i + 1), a.a.slice(0, i) + a.a[i + 1] + a.a[i] + a.a.slice(i + 2)]) {
    typoTried++;
    const r = J(q, typo);
    if (!(r.kind === 'right' && r.title === a.a)) typoMissed.push(`${typo} → ${r.title || r.kind}`);
  }
}
ok(typoMissed.length <= typoTried * 0.02, `typos missed ${typoMissed.length}/${typoTried}: ${typoMissed.slice(0, 12).join(' | ')}`);

/* 3. junk never scores */
const junk = ['asdf', 'pizza', 'banana', 'hello', 'love', 'one', 'the', 'song', 'a', 'x', 'idk', 'one direction', 'harry', 'qwerty', 'zzzzzz', 'lol', 'yes', 'music', 'baby', 'girl'];
/* a junk word never scores straight away, unless it really is an answer (banana is a fruit!). Real words like "one" or
   "music" may be proposed (probing is allowed), but gibberish never scores in the first three days, at time-out or
   after confirming either; later days have long answer lists of everyday words. */
const gibberish = new Set(['asdf', 'pizza', 'banana', 'x', 'a', 'idk', 'qwerty', 'zzzzzz', 'lol', 'yes']);
const isKey = (q, j) => Match.prepare(q, catalog).entries.some(e => e.right && e.keys.includes(Match.norm(j)));
days.forEach((d, di) => d.questions.forEach(q => junk.forEach(j => {
  if (isKey(q, j)) return;
  for (const [how, r] of [['typed', J1(q, j)], ...(di < 3 && gibberish.has(j) ? [['time-out', J1(q, j, { timeout: true })], ['confirmed', J(q, j)]] : [])])
    ok(r.kind !== 'right', `${d.date} "${q.prompt}": junk "${j}" scored as ${r.title} (${how})`);
})));

/* 4. spot checks */
const eq = (r, kind, title, line) => r.kind === kind && (!title || r.title === title) && (!line || (r.line || '').includes(line));
const spot = [
  [Q(0, 0), 'as it was', 'wrong', 'As It Was', 'Harry solo song'],
  [Q(0, 0), 'what makes u beautiful', 'right', 'What Makes You Beautiful'],
  [Q(0, 0), 'wmyb', 'right', 'What Makes You Beautiful'],
  [Q(0, 0), 'you and i', 'right', 'You & I'],
  [Q(0, 0), 'One way or another', 'right', 'One Way or Another (Teenage Kicks)'],
  [Q(0, 0), 'drag down me', 'right', 'Drag Me Down'],
  [Q(0, 0), 'a.m.', 'right', 'A.M.'],
  [Q(0, 1), 'nyc', 'right', 'New York City'],
  [Q(0, 1), 'LA', 'right', 'Los Angeles'],
  [Q(0, 1), 'boston', 'right', 'Boston'],
  [Q(0, 1), 'sao paulo', 'right', 'São Paulo'],
  [Q(0, 1), 'zurich', 'right', 'Zürich'],
  [Q(0, 1), 'baerum', 'right', 'Bærum'],
  [Q(0, 1), 'Wolverhampton', 'right', 'Wolverhampton'],
  [Q(0, 1), 'doncaster', 'wrong', 'Doncaster', "Louis's hometown"],
  [Q(0, 1), 'asuncion', 'wrong', 'Asunción', 'cancelled'],
  [Q(0, 1), 'atlantis', 'unknown', null, 'no 1D concert'],
  [Q(0, 2), 'jimi hendrix', 'right', 'Jimi Hendrix'],
  [Q(0, 2), 'blackpink', 'wrong', 'Blackpink', 'Jisoo'],
  [Q(0, 2), 'ed sheeran', 'wrong', 'Ed Sheeran', 'WROTE'],
  [Q(0, 3), 'ed', 'right', 'Ed Sheeran'],
  [Q(0, 3), 'liam payne', 'wrong', 'Liam Payne', 'NOT in the band'],
  [Q(0, 3), 'kelly clarkson', 'right', 'Kelly Clarkson'],
  [Q(0, 4), 'steal my girl', 'wrong', 'Steal My Girl', "S isn't in VIVIAN"],
  [Q(0, 4), 'night changes', 'right', 'Night Changes'],
  [Q(1, 0), 'holland', 'right', 'Netherlands'],
  [Q(1, 0), 'usa', 'right', 'United States'],
  [Q(1, 0), 'paraguay', 'wrong', 'Paraguay', 'cancelled'],
  [Q(1, 1), 'olly murs', 'wrong', 'Olly Murs', 'year BEFORE'],
  [Q(1, 1), 'cheryl', 'right', 'Cheryl Cole'],
  [Q(1, 2), 'taylor', 'right', 'Taylor Swift'],
  [Q(1, 2), 'eleanor calder', 'wrong', 'Eleanor Calder', 'famous'],
  [Q(1, 3), 'little things', 'wrong', 'Little Things', 'Take Me Home'],
  [Q(1, 4), 'golden', 'right', 'Golden'],
  [Q(1, 4), 'pillowtalk', 'wrong', 'Pillowtalk', "that's Zayn, not Harry"],
  [Q(1, 4), 'night changes', 'wrong', 'Night Changes', 'One Direction song'],
  [Q(1, 4), 'tpwk', 'right', 'Treat People with Kindness'],
  [Q(1, 4), 'sunflower', 'right', 'Sunflower, Vol. 6'],
  [Q(2, 0), 'brits', 'right', 'Brit Awards'],
  [Q(2, 0), 'the brits', 'right', 'Brit Awards'],
  [Q(2, 0), 'grammys', 'wrong', null, 'Grammy'],
  [Q(2, 1), '5sos', 'right', '5 Seconds of Summer'],
  [Q(2, 1), 'cher lloyd', 'wrong', 'Cher Lloyd', 'openers only'],
  [Q(2, 2), 'kansas', 'wrong', 'Kansas', 'MISSOURI'],
  [Q(2, 2), 'washington dc', 'wrong', 'Washington, D.C.', 'state'],
  [Q(2, 3), 'moments', 'wrong', 'Moments', 'Ed Sheeran'],
  [Q(2, 3), 'i want to write you a song', 'wrong', 'I Want to Write You a Song', 'Ammar Malik'],
  [Q(2, 4), 'golden', 'right', 'Golden'],
  [Q(2, 4), 'watermelon sugar', 'wrong', 'Watermelon Sugar', 'first solo album'],
];
for (const [q, text, kind, title, line] of spot) { const r = J(q, text); ok(eq(r, kind, title, line), `"${text}" (${q.prompt}) → ${JSON.stringify(r)}`); }

/* 5. a half-typed answer only counts when the clock runs out, and only if it can be just one thing */
ok(J1(Q(1, 3), 'midnight mem').kind === 'propose', 'half-typed before time-out is only proposed, never scored straight away');
ok(eq(J(Q(1, 3), 'midnight mem', { timeout: true }), 'right', 'Midnight Memories'), 'half-typed at time-out should count');
ok(J(Q(0, 0), 'little', { timeout: true }).kind !== 'right', '"little" is ambiguous (Little Things, Little Black Dress...)');
ok(J(Q(0, 0), 'st', { timeout: true }).kind !== 'right', 'two letters never count');
ok(J(Q(0, 0), '   ').kind === 'empty', 'blank is empty');

/* 6. the answers list on the results screen shows every accepted answer exactly once */
days.forEach((d, di) => d.questions.forEach((q, qi) => {
  const list = Match.answerList(q, catalog), titles = list.map(a => a.title).sort().join('|'), want = q.answers.map(a => a.a).sort().join('|');
  ok(list.length === q.answers.length && titles === want, `answer list for day ${di + 1} Q${qi + 1}: ${list.length} vs ${q.answers.length}`);
}));

/* 7. one proposal on Enter: titles and aliases count as typed, anything else gets one reasonable match to confirm */
const P = (q, text) => { const r = J1(q, text); return r.kind === 'propose' ? r.title : null; };
ok(J1(Q(0, 0), 'irresistable').kind === 'propose', 'a typo is proposed, not scored straight away');
ok(J1(Q(0, 0), 'wmyb').kind === 'right', 'an alias counts as typed');
ok(J1(Q(0, 0), 'WHAT MAKES YOU BEAUTIFUL!!').kind === 'right', 'case and punctuation count as typed');
const props = [
  [Q(0, 0), 'thats what makes you beautiful', 'What Makes You Beautiful'],
  [Q(0, 0), 'thats what makes you beau', 'What Makes You Beautiful'],
  [Q(0, 0), 'what maks you beautiful', 'What Makes You Beautiful'],
  [Q(0, 0), 'irresistable', 'Irresistible'],
  [Q(0, 0), 'story of my', 'Story of My Life'],
  [Q(0, 2), 'taylor', 'Taylor Swift'],
  [Q(0, 2), 'swift', 'Taylor Swift'],
  [Q(1, 2), 'edwards', 'Perrie Edwards'],
  [Q(1, 2), 'hadid', 'Gigi Hadid'],
  [Q(0, 0), 'irr', 'Irresistible'],
  [Q(0, 0), 'one', 'One Thing'],
  [Q(0, 0), 'little', 'Little Things'],
  [Q(0, 1), 'lon', 'London'],
  [Q(1, 2), 'wilde', 'Olivia Wilde'],
  [Q(0, 1), 'lond', 'London'],
  [Q(0, 1), 'los ang', 'Los Angeles'],
  [Q(1, 1), 'cowell', 'Simon Cowell'],
  [Q(1, 1), 'matt car', 'Matt Cardle'],
  [Q(1, 1), 'dermot', "Dermot O'Leary"],
];
for (const [q, text, want] of props) ok(P(q, text) === want, `"${text}" (${q.prompt}) should propose ${want}, got ${JSON.stringify(J1(q, text))}`);
/* not a reasonable match: nothing proposed */
for (const [q, text] of [[Q(0, 0), 'i love'], [Q(0, 0), 'wh'], [Q(0, 1), 'atlantis'], [Q(0, 1), 'music'], [Q(0, 0), 'banana'], [Q(0, 4), 'i'], [Q(0, 1), 'xyz'], [Q(1, 0), 'asdf']])
  ok(P(q, text) === null, `"${text}" (${q.prompt}) should propose nothing, got ${P(q, text)}`);
/* only right answers are ever proposed: close to something wrong means nothing is proposed, just rejected */
ok(P(Q(0, 0), 'shake it of') === null && J(Q(0, 0), 'shake it of').kind === 'unknown', 'a typo of a non-1D song proposes nothing');
ok(P(Q(1, 2), 'bela hadid') === null, 'a typo of a wrong name (Bella Hadid) proposes nothing, not Gigi');
{ const aw = days[2].questions.find(q => /award show/.test(q.prompt)), p = P(aw, 'music');
  ok(p && J(aw, 'music').kind === 'right', `"music" on the award-show question proposes a right answer, got ${p}`); }
ok(J1(Q(0, 0), 'irr', { timeout: true }).kind === 'right', 'at time-out, what would have been proposed counts');
ok(P(Q(0, 1), 'reykjav') === null && J(Q(0, 1), 'reykjav').kind === 'unknown', 'the start of a city 1D never played proposes nothing');
/* every question, every entry it knows (right or wrong): starts and typos of it never propose a wrong answer */
{
  let tried = 0, bad = [];
  const typo = s => s.length > 5 ? s.slice(0, 2) + s[3] + s[2] + s.slice(4) : s;
  for (const day of days) for (const q of day.questions) {
    for (const e of Match.prepare(q, catalog).entries) {
      const t = e.title, n = t.length;
      for (const g of new Set([t.slice(0, 4), t.slice(0, Math.ceil(n / 2)), t.slice(0, n - 1), typo(t), 'the ' + t + ' song'])) {
        if (!g.trim()) continue;
        const r = J1(q, g); tried++;
        if (r.kind === 'propose' && J1(q, r.title).kind !== 'right') bad.push(`${day.date} "${q.prompt}": "${g}" → ${r.title}`);
      }
    }
  }
  ok(!bad.length, `${bad.length} wrong proposals, e.g. ${bad.slice(0, 5).join(' | ')}`);
  console.log(`proposal sweep: ${tried} guesses, ${bad.length} wrong proposals`);
}
ok(J(Q(0, 0), 'shake it off').kind === 'wrong' && /Taylor Swift/.test(J(Q(0, 0), 'shake it off').line), '"Shake It Off" is Taylor Swift, not 1D');
/* the time-out stays generous: no time to confirm */
ok(J1(Q(0, 0), 'irresistable', { timeout: true }).kind === 'right', 'a typo still counts when the clock runs out');

console.log(`\n${pass} passed, ${fail} failed · typos: ${typoTried - typoMissed.length}/${typoTried} found`);
process.exit(fail ? 1 : 0);
