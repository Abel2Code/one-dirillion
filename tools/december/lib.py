"""Helpers for the December levels (quizzes #4–#23). Run tools/make_december.py, not this file.

Answer lists are written as text, one answer per line:

    40 Kendall Jenner ~ kendall; kj | dated Harry, 2013

points, the answer, then optional "~ aliases; separated; by semicolons" and "| a credit line".
Blank lines and lines starting with # are skipped.
"""
import json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, '..', '..'))
LV = os.path.join(ROOT, 'levels')
LADDER = [10, 25, 40, 60, 80, 100]


def load(p):
    with open(os.path.join(LV, p), encoding='utf-8') as f:
        return json.load(f)


def rows(text):
    out = []
    for raw in text.strip().splitlines():
        line = raw.strip()
        if not line or line.startswith('#'):
            continue
        m = re.match(r'(\d+)\s+(.+)$', line)
        assert m, f'bad answer line: {raw!r}'
        pts, rest = int(m.group(1)), m.group(2)
        assert pts in LADDER, f'bad points: {raw!r}'
        credit = None
        if ' | ' in rest:
            rest, credit = rest.split(' | ', 1)
        aka = []
        if ' ~ ' in rest:
            rest, a = rest.split(' ~ ', 1)
            aka = [x.strip() for x in a.split(';') if x.strip()]
        d = {'a': rest.strip(), 'pts': pts}
        if aka:
            d['aka'] = aka
        if credit:
            d['credit'] = credit.strip()
        out.append(d)
    return out


def words(text):
    return [w.strip() for w in re.split(r'[;\n]', text) if w.strip()]


ORDER = ['host', 'prompt', 'pool', 'dict', 'why', 'dictLine', 'nope', 'answers', 'decoys']


def tidy(q):
    return {k: q[k] for k in ORDER if k in q and q[k] not in (None, [], {})}


def by_pts(ans):
    return sorted(ans, key=lambda a: a['pts'])


def own(host, prompt, why, answers, dict=None, decoys=(), nope=None, dictLine=None):
    """a question with its own answer list (people, places, things, other artists' songs)"""
    ans = rows(answers) if isinstance(answers, str) else list(answers)
    names = {a['a'].lower() for a in ans}
    dec = words(decoys) if isinstance(decoys, str) else list(decoys)
    for k in (nope or {}):
        if k.lower() not in names and k not in dec:
            dec.append(k)
    dec = [d for d in dec if d.lower() not in names]
    return tidy({'host': host, 'prompt': prompt, 'pool': 'own', 'dict': dict, 'why': why, 'dictLine': dictLine,
                 'nope': nope or {}, 'answers': by_pts(ans), 'decoys': dec})


# ---------- the song catalog ----------
CAT = None          # set by make_december.py once the solo list is extended
FAME = {}           # title (1D) or (title, artist) (solo) → default points when "name any song" is asked


def shift(p, n):
    """move points n rungs down the ladder (100 stays 100: bonus tracks are always legendary)"""
    i = LADDER.index(p)
    return 100 if i == 5 else LADDER[max(0, i - n)]


def song(t):
    for s in CAT['songs']:
        if s['title'] == t:
            return s
    raise KeyError(t)


def solo_song(t, artist=None):
    hits = [s for s in CAT['solo'] if s['title'] == t and (artist is None or s['artist'] == artist)]
    assert len(hits) == 1, f'solo song {t!r} ({artist}): {len(hits)} matches'
    return hits[0]


def songs_q(host, prompt, why, titles, top=None, down=0, nope=None, credit=None):
    """a question answered from the 1D catalog. Points: `top` overrides, else the song's fame moved `down` rungs"""
    top = top or {}
    ans = []
    for t in titles:
        song(t)
        a = {'a': t, 'pts': top.get(t) or shift(FAME[t], down)}
        if credit:
            c = credit(song(t))
            if c:
                a['credit'] = c
        ans.append(a)
    for t in top:
        assert t in titles, f'{prompt}: {t!r} in top but not an answer'
    return tidy({'host': host, 'prompt': prompt, 'pool': 'songs', 'dict': 'songs', 'why': why, 'nope': nope or {},
                 'answers': by_pts(ans)})


def solo_credit(s):
    feat = f" · with {s['feat']}" if s.get('feat') else ''
    yr = s.get('released') or s['year']
    alb = 'single' if s['album'] == 'single' else s['album']
    return f"{s['artist']} · {alb} ({yr}){feat}"


def solo_q(host, prompt, why, songs, top=None, down=0, nope=None, pool='solo', extra_1d=(), top1d=None):
    """a question answered from the boys' solo songs (pool 'solo'), or solo and 1D songs both (pool 'all').
    `songs` is a list of catalog solo entries."""
    top = top or {}
    ans, seen = [], set()
    for s in songs:
        key = (s['title'], s['artist'])
        assert key not in seen, key
        seen.add(key)
        p = top.get(key) or top.get(s['title']) or shift(FAME[key], down)
        a = {'a': s['title'], 'pts': p, 'credit': solo_credit(s)}
        if pool == 'all':
            a['by'] = s['artist']
        ans.append(a)
    for t in extra_1d:
        s = song(t)
        ans.append({'a': t, 'pts': (top1d or {}).get(t) or shift(FAME[t], down), 'by': '1D',
                    'credit': f"One Direction · {s['album']} ({s['year']})"})
    return tidy({'host': host, 'prompt': prompt, 'pool': pool, 'dict': 'songs', 'why': why, 'nope': nope or {},
                 'answers': by_pts(ans)})


def solo_by(*artists):
    return [s for s in CAT['solo'] if s['artist'] in artists]


def nwords(t):
    return len([w for w in re.split(r'\s+', re.sub(r'[()]', ' ', t)) if re.search(r'[A-Za-z0-9]', w)])


def first_letter(t):
    return t[0].upper()


def _nested(d):
    return any(isinstance(v, dict) or (isinstance(v, list) and v and isinstance(v[0], dict)) for v in d.values())


def dump(obj, ind=0):
    """the catalog's layout: one song per line"""
    p = '  ' * ind
    if isinstance(obj, dict) and (ind == 0 or _nested(obj)):
        items = [f'{p}  {json.dumps(k)}: {dump(v, ind + 1).lstrip()}' for k, v in obj.items()]
        return p + '{\n' + ',\n'.join(items) + '\n' + p + '}'
    if isinstance(obj, list) and obj and isinstance(obj[0], dict):
        return p + '[\n' + ',\n'.join(dump(x, ind + 1) for x in obj) + '\n' + p + ']'
    return p + json.dumps(obj, ensure_ascii=False)
