"""Writes levels/catalog.json, levels/index.json and the first three days (levels/2026-12-09.json ... 2026-12-11.json).

One-off generator, kept as the record of where every answer and point value came from (English Wikipedia
album, discography, tour, X Factor series 7, member and awards pages, read 2026-12-08). The JSON files are
the source of truth from here on: edit them by hand. Re-running this overwrites hand edits to those files.

    python3 tools/make_levels.py
"""
import json, re, os
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'levels')

# ---------- song catalog (English Wikipedia album + discography pages, read 2026-12-08) ----------
ALB = {'UAN': ('Up All Night', 2011), 'TMH': ('Take Me Home', 2012), 'MM': ('Midnight Memories', 2013),
       'FOUR': ('Four', 2014), 'MITAM': ('Made in the A.M.', 2015)}
def S(t, alb, ed='standard', aka=()): return {'title': t, 'album': ALB[alb][0], 'year': ALB[alb][1], 'edition': ed, 'aka': list(aka)}
SONGS = [
  S('What Makes You Beautiful', 'UAN', aka=['wmyb']), S('Gotta Be You', 'UAN'), S('One Thing', 'UAN'), S('More Than This', 'UAN'),
  S('Up All Night', 'UAN'), S('I Wish', 'UAN'), S('Tell Me a Lie', 'UAN'), S('Taken', 'UAN'), S('I Want', 'UAN'),
  S('Everything About You', 'UAN'), S('Same Mistakes', 'UAN'), S('Save You Tonight', 'UAN'), S('Stole My Heart', 'UAN'),
  S('Stand Up', 'UAN', 'deluxe'), S('Moments', 'UAN', 'deluxe'),
  S('Na Na Na', 'UAN', 'Italian / German edition'), S('Another World', 'UAN', 'Italian / German edition'),
  S('I Should Have Kissed You', 'UAN', 'German edition', ['i shouldve kissed you']),

  S("Live While We're Young", 'TMH', aka=['lwwy']), S('Kiss You', 'TMH'), S('Little Things', 'TMH'), S("C'mon, C'mon", 'TMH', aka=['come on come on']),
  S('Last First Kiss', 'TMH'), S('Heart Attack', 'TMH'), S('Rock Me', 'TMH'), S('Change My Mind', 'TMH'), S('I Would', 'TMH'),
  S('Over Again', 'TMH'), S('Back for You', 'TMH'), S("They Don't Know About Us", 'TMH', aka=['tdkau']), S('Summer Love', 'TMH'),
  S("She's Not Afraid", 'TMH', 'yearbook'), S('Loved You First', 'TMH', 'yearbook'), S('Nobody Compares', 'TMH', 'yearbook'), S('Still the One', 'TMH', 'yearbook'),
  S('Truly Madly Deeply', 'TMH', 'Japanese / Target edition'), S('Magic', 'TMH', 'Japanese / Target edition'), S('Irresistible', 'TMH', 'Japanese / Target edition'),

  S('Best Song Ever', 'MM', aka=['bse']), S('Story of My Life', 'MM', aka=['soml']), S('Diana', 'MM'), S('Midnight Memories', 'MM'),
  S('You & I', 'MM', aka=['you and i']), S("Don't Forget Where You Belong", 'MM', aka=['dfwyb']), S('Strong', 'MM'), S('Happily', 'MM'),
  S('Right Now', 'MM'), S('Little Black Dress', 'MM'), S('Through the Dark', 'MM'), S('Something Great', 'MM'), S('Little White Lies', 'MM'),
  S('Better Than Words', 'MM'),
  S("Why Don't We Go There?", 'MM', 'ultimate'), S('Does He Know?', 'MM', 'ultimate'), S('Alive', 'MM', 'ultimate'), S('Half a Heart', 'MM', 'ultimate'),
  S('One Way or Another (Teenage Kicks)', 'MM', 'Japanese edition', ['one way or another', 'teenage kicks']),

  S('Steal My Girl', 'FOUR'), S('Ready to Run', 'FOUR'), S('Where Do Broken Hearts Go', 'FOUR', aka=['wdbhg']), S('18', 'FOUR', aka=['eighteen']),
  S('Girl Almighty', 'FOUR'), S("Fool's Gold", 'FOUR'), S('Night Changes', 'FOUR'), S('No Control', 'FOUR'), S('Fireproof', 'FOUR'),
  S('Spaces', 'FOUR'), S('Stockholm Syndrome', 'FOUR'), S('Clouds', 'FOUR'),
  S('Change Your Ticket', 'FOUR', 'ultimate'), S('Illusion', 'FOUR', 'ultimate'), S('Once in a Lifetime', 'FOUR', 'ultimate'), S('Act My Age', 'FOUR', 'ultimate'),

  S('Hey Angel', 'MITAM'), S('Drag Me Down', 'MITAM', aka=['dmd']), S('Perfect', 'MITAM'), S('Infinity', 'MITAM'), S('End of the Day', 'MITAM'),
  S('If I Could Fly', 'MITAM'), S('Long Way Down', 'MITAM'), S('Never Enough', 'MITAM'), S('Olivia', 'MITAM'), S('What a Feeling', 'MITAM'),
  S('Love You Goodbye', 'MITAM'), S('I Want to Write You a Song', 'MITAM', aka=['iwtwyas']), S('History', 'MITAM'),
  S('Temporary Fix', 'MITAM', 'deluxe'), S('Walking in the Wind', 'MITAM', 'deluxe'), S('Wolves', 'MITAM', 'deluxe'), S('A.M.', 'MITAM', 'deluxe', ['am']),
  S('Home', 'MITAM', 'Japanese edition'),
]
# the 17 official singles, as lead artist (discography page); One Way or Another (Teenage Kicks) was the 2013 charity single
SINGLES = {'What Makes You Beautiful': 2011, 'Gotta Be You': 2011, 'One Thing': 2012, 'More Than This': 2012, "Live While We're Young": 2012,
  'Little Things': 2012, 'Kiss You': 2013, 'One Way or Another (Teenage Kicks)': 2013, 'Best Song Ever': 2013, 'Story of My Life': 2013,
  'Midnight Memories': 2014, 'You & I': 2014, 'Steal My Girl': 2014, 'Night Changes': 2014, 'Drag Me Down': 2015, 'Perfect': 2015, 'History': 2015}
by = {s['title']: s for s in SONGS}
assert len(by) == len(SONGS)
for t, y in SINGLES.items(): by[t]['single'] = y
for s in SONGS: s.setdefault('single', None)

def ed_default(s):  # rarity for an album track nobody singled out
    return 60 if s['edition'] == 'standard' else 80 if s['edition'] in ('deluxe', 'yearbook', 'ultimate') else 100
def songs_q(titles_pts, **q):
    for t in titles_pts: assert t in by, t
    q['answers'] = [{'a': t, 'pts': p} for t, p in sorted(titles_pts.items(), key=lambda kv: (kv[1], kv[0].lower()))]
    return {'pool': 'songs', **q}
def album(code, picks):
    name = ALB[code][0]; out = {}
    for s in SONGS:
        if s['album'] == name: out[s['title']] = ed_default(s)
    for p, ts in picks.items():
        for t in ts: assert t in out, t; out[t] = p
    return out
def tiered(base, picks):
    for p, ts in picks.items():
        for t in ts: assert t in base, t; base[t] = p
    return base
def free_q(answers, decoys=(), nope=None, **q):
    return {'pool': 'own', 'answers': [dict(a=a, pts=p, **({'aka': k} if k else {}), credit=c) for a, p, k, c in answers],
            'decoys': list(decoys), **({'nope': nope} if nope else {}), **q}


#__NEW__
ORDER = ['host', 'prompt', 'pool', 'why', 'nope', 'answers', 'decoys']
def tidy(q): return {k: q[k] for k in ORDER if k in q}
def nested(d): return any(isinstance(v, dict) or (isinstance(v, list) and v and isinstance(v[0], dict)) for v in d.values())
def dump(obj, ind=0):
    p = '  ' * ind
    if isinstance(obj, dict) and (ind == 0 or nested(obj)):
        items = [f'{p}  {json.dumps(k)}: {dump(v, ind + 1).lstrip()}' for k, v in obj.items()]
        return p + '{\n' + ',\n'.join(items) + '\n' + p + '}'
    if isinstance(obj, list) and obj and isinstance(obj[0], dict):
        return p + '[\n' + ',\n'.join(dump(x, ind + 1) for x in obj) + '\n' + p + ']'
    return p + json.dumps(obj, ensure_ascii=False)

import unicodedata
def first_letter(t): return t[0].upper()
def nwords(t): return len([w for w in re.split(r'\s+', re.sub(r'\(.*?\)', lambda m: m.group(0)[1:-1], t)) if re.search(r'[A-Za-z0-9]', w)])

# ---------- solo songs (Wikipedia album pages + Harry Styles discography, read 2026-12-08) ----------
def SO(t, artist, album, year, ed='standard', single=False, aka=()):
    return {'title': t, 'artist': artist, 'album': album, 'year': year, 'edition': ed, 'single': single, 'aka': list(aka)}
H, N, Z, LP, LT = 'Harry Styles', 'Niall Horan', 'Zayn', 'Liam Payne', 'Louis Tomlinson'
SOLO = [SO(t, H, 'Harry Styles', 2017, single=s) for t, s in [('Meet Me in the Hallway', 0), ('Sign of the Times', 1), ('Carolina', 0), ('Two Ghosts', 1),
          ('Sweet Creature', 1), ('Only Angel', 0), ('Kiwi', 1), ('Ever Since New York', 0), ('Woman', 0), ('From the Dining Table', 0)]]
SOLO += [SO(t, H, 'Fine Line', 2019, single=s) for t, s in [('Golden', 1), ('Watermelon Sugar', 1), ('Adore You', 1), ('Lights Up', 1), ('Cherry', 0),
          ('Falling', 1), ('To Be So Lonely', 0), ('She', 0), ('Sunflower, Vol. 6', 0), ('Canyon Moon', 0), ('Treat People with Kindness', 1), ('Fine Line', 1)]]
SOLO += [SO(t, H, "Harry's House", 2022, single=s) for t, s in [('Music for a Sushi Restaurant', 1), ('Late Night Talking', 1), ('Grapejuice', 0),
          ('As It Was', 1), ('Daylight', 0), ('Little Freak', 0), ('Matilda', 0), ('Cinema', 0), ('Daydreaming', 0), ('Keep Driving', 0), ('Satellite', 1),
          ('Boyfriends', 0), ('Love of My Life', 0)]]
KATDO = 'Kiss All the Time. Disco, Occasionally.'
SOLO += [SO(t, H, KATDO, 2026, single=s) for t, s in [('Aperture', 1), ('American Girls', 1), ('Ready, Steady, Go!', 0), ('Are You Listening Yet?', 0),
          ('Taste Back', 0), ('The Waiting Game', 0), ('Season 2 Weight Loss', 0), ('Coming Up Roses', 1), ('Pop', 0), ('Dance No More', 1),
          ('Paint by Numbers', 0), ("Carla's Song", 0)]]
SOLO += [SO(t, N, 'Flicker', 2017, single=s) for t, s in [('On the Loose', 1), ('This Town', 1), ('Seeing Blind', 1), ('Slow Hands', 1), ('Too Much to Ask', 1),
          ('Paper Houses', 0), ("Since We're Alone", 0), ('Flicker', 0), ('Fire Away', 0), ('You and Me', 0)]]
SOLO += [SO(t, N, 'Flicker', 2017, 'deluxe') for t in ['On My Own', 'Mirrors', 'The Tide']]
SOLO += [SO(t, Z, 'Mind of Mine', 2016, single=s, aka=a) for t, s, a in [('Pillowtalk', 1, []), ("It's You", 1, []), ('Befour', 1, ['before']), ('She', 0, []),
          ('Drunk', 0, []), ('Rear View', 0, []), ('Wrong', 1, []), ('Fool for You', 0, []), ('Borderz', 0, ['bordersz', 'borders']), ('Truth', 0, []),
          ('Lucozade', 0, []), ('TiO', 0, [])]]
SOLO += [SO(t, Z, 'Mind of Mine', 2016, 'deluxe', single=s) for t, s in [('Blue', 0), ('Bright', 0), ('Like I Would', 1), ("She Don't Love Me", 0)]]
SOLO += [SO(t, Z, 'Mind of Mine', 2016, 'Target edition') for t in ['Do Something Good', 'Golden']]
SOLO += [SO(t, LP, 'LP1', 2019, single=s, aka=a) for t, s, a in [('Stack It Up', 1, []), ('Remember', 0, []), ('Heart Meet Break', 0, []), ("Hips Don't Lie", 0, []),
          ('Tell Your Friends', 0, []), ('Say It All', 0, []), ('Rude Hours', 0, []), ('Live Forever', 1, []), ('Weekend', 0, []), ('Both Ways', 0, []),
          ('Strip That Down', 1, []), ('For You', 0, ['for you fifty shades freed']), ('Familiar', 1, []), ('Polaroid', 0, []), ('Get Low', 1, []),
          ('Bedroom Floor', 1, []), ('All I Want (For Christmas)', 1, ['all i want', 'all i want for christmas'])]]
SOLO += [SO(t, LP, 'LP1', 2019, 'Target edition') for t in ['Hurting Me', 'Before It Ends']]
SOLO += [SO(t, LP, 'LP1', 2019, 'Japanese edition') for t in ['Down', 'Trouble', 'Nobody Else']]
SOLO += [SO(t, LT, 'Walls', 2020, single=s) for t, s in [('Kill My Mind', 1), ("Don't Let It Break Your Heart", 1), ('Two of Us', 1), ('We Made It', 1),
          ('Too Young', 0), ('Walls', 1), ('Habit', 0), ('Always You', 0), ('Fearless', 0), ('Perfect Now', 0), ('Defenceless', 0), ('Only the Brave', 0)]]
SOLO += [SO(t, LT, 'Walls', 2020, 'Japanese edition') for t in ['Just Hold On', 'Miss You']]
SOLO_AKA = {'Treat People with Kindness': ['tpwk'], 'Sunflower, Vol. 6': ['sunflower', 'sunflower vol 6'], 'Ready, Steady, Go!': ['ready steady go']}
for s in SOLO: s['aka'] += SOLO_AKA.get(s['title'], [])
DEBUTS = {'Harry Styles', 'Flicker', 'Mind of Mine', 'LP1', 'Walls'}
def solo_credit(s):
    ed = '' if s['edition'] == 'standard' else f", {s['edition']}"
    return f"{s['artist']} · {s['album']} ({s['year']}{ed})"
def solo_q(entries, picks, default, **q):
    pts = {}
    for s in entries: pts[(s['title'], s['artist'])] = default(s)
    for p, keys in picks.items():
        for k in keys:
            hits = [x for x in pts if x[0] == k]; assert hits, k
            for x in hits: pts[x] = p
    by_key = {(s['title'], s['artist']): s for s in entries}
    ans = [{'a': k[0], 'pts': p, 'credit': solo_credit(by_key[k])} for k, p in sorted(pts.items(), key=lambda kv: (kv[1], kv[0][0].lower()))]
    return {'pool': 'solo', 'answers': ans, **q}

# ---------- tour stops (the four headline tours' Wikipedia pages, read 2026-12-08) ----------
E, SC, W, NI, IE, US, CA = 'England', 'Scotland', 'Wales', 'Northern Ireland', 'Ireland', 'United States', 'Canada'
TOURS = {
 'Up All Night Tour 2011–12': [('Watford', E), ('Westcliff-on-Sea', E), ('Wolverhampton', E), ('Manchester', E, 2), ('Bournemouth', E), ('Birmingham', E),
   ('Plymouth', E), ('Nottingham', E), ('Brighton', E), ('London', E, 3), ('Glasgow', SC, 2), ('Liverpool', E), ('Newcastle', E), ('Blackpool', E),
   ('Sheffield', E), ('Cardiff', W), ('Dublin', IE), ('Belfast', NI, 2), ('Sydney', 'Australia'), ('Melbourne', 'Australia'), ('Brisbane', 'Australia'),
   ('Henderson', 'New Zealand'), ('Wellington', 'New Zealand'), ('Uncasville', US), ('Fairfax', US), ('East Rutherford', US), ('New York City', US),
   ('Camden', US), ('Toronto', CA, 2), ('Detroit', US), ('Rosemont', US), ('Mexico City', 'Mexico', 2), ('San Diego', US), ('Las Vegas', US), ('Phoenix', US),
   ('San Jose', US), ('Oakland', US), ('Los Angeles', US), ('Anaheim', US), ('Dallas', US), ('The Woodlands', US), ('Duluth', US), ('Charlotte', US),
   ('Tampa', US), ('Orlando', US), ('Sunrise', US)],
 'Take Me Home Tour 2013': [('London', E, 7), ('Glasgow', SC, 3), ('Cardiff', W, 3), ('Dublin', IE, 4), ('Belfast', NI, 4), ('Manchester', E, 4),
   ('Liverpool', E, 2), ('Sheffield', E, 3), ('Nottingham', E, 2), ('Birmingham', E, 3), ('Newcastle', E, 3), ('Paris', 'France'), ('Metz', 'France'),
   ('Antwerp', 'Belgium'), ('Amsterdam', 'Netherlands'), ('Oberhausen', 'Germany'), ('Herning', 'Denmark'), ('Bærum', 'Norway'), ('Stockholm', 'Sweden'),
   ('Copenhagen', 'Denmark'), ('Berlin', 'Germany'), ('Hamburg', 'Germany'), ('Zürich', 'Switzerland'), ('Munich', 'Germany'), ('Verona', 'Italy'),
   ('Milan', 'Italy'), ('Badalona', 'Spain'), ('Madrid', 'Spain'), ('Lisbon', 'Portugal', 2), ('Mexico City', 'Mexico', 2), ('Sunrise', US), ('Miami', US),
   ('Louisville', US), ('Columbus', US), ('Nashville', US), ('Atlanta', US), ('Raleigh', US), ('Washington, D.C.', US), ('Philadelphia', US),
   ('Mansfield', US), ('Wantagh', US), ('East Rutherford', US, 2), ('Montreal', CA), ('Hershey', US, 2), ('Pittsburgh', US), ('Toronto', CA),
   ('Auburn Hills', US, 2), ('Tinley Park', US, 2), ('Minneapolis', US), ('Kansas City', US), ('Houston', US), ('Dallas', US), ('Denver', US),
   ('West Valley City', US), ('Vancouver', CA), ('Seattle', US), ('San Jose', US), ('Oakland', US), ('Las Vegas', US, 2), ('Chula Vista', US),
   ('Los Angeles', US, 4), ('Adelaide', 'Australia', 3), ('Perth', 'Australia', 2), ('Melbourne', 'Australia', 7), ('Sydney', 'Australia', 6),
   ('Christchurch', 'New Zealand'), ('Auckland', 'New Zealand', 2), ('Brisbane', 'Australia', 3), ('Chiba', 'Japan', 2)],
 'Where We Are Tour 2014': [('Bogotá', 'Colombia'), ('Lima', 'Peru'), ('Santiago', 'Chile', 2), ('Buenos Aires', 'Argentina', 2), ('Montevideo', 'Uruguay'),
   ('Rio de Janeiro', 'Brazil'), ('São Paulo', 'Brazil', 2), ('Dublin', IE, 3), ('Sunderland', E), ('Manchester', E, 3), ('Edinburgh', SC), ('London', E, 3),
   ('Stockholm', 'Sweden', 2), ('Copenhagen', 'Denmark', 2), ('Saint-Denis', 'France', 2), ('Amsterdam', 'Netherlands', 2), ('Milan', 'Italy', 2),
   ('Düsseldorf', 'Germany'), ('Bern', 'Switzerland'), ('Turin', 'Italy'), ('Barcelona', 'Spain'), ('Madrid', 'Spain', 2), ('Porto', 'Portugal'),
   ('Toronto', CA, 2), ('East Rutherford', US, 2), ('Foxborough', US, 3), ('Washington, D.C.', US), ('Philadelphia', US, 2), ('Detroit', US, 2),
   ('Nashville', US), ('Houston', US), ('Arlington', US), ('St. Louis', US), ('Chicago', US, 2), ('Pasadena', US, 3), ('Glendale', US), ('El Paso', US),
   ('San Antonio', US), ('Tulsa', US), ('New Orleans', US), ('Charlotte', US, 2), ('Atlanta', US), ('Tampa', US), ('Miami Gardens', US)],
 'On the Road Again Tour 2015': [('Sydney', 'Australia', 2), ('Brisbane', 'Australia'), ('Melbourne', 'Australia', 2), ('Adelaide', 'Australia'),
   ('Perth', 'Australia'), ('Osaka', 'Japan', 2), ('Saitama', 'Japan', 4), ('Singapore', 'Singapore'), ('Bangkok', 'Thailand'), ('Hong Kong', 'Hong Kong'),
   ('Manila', 'Philippines', 2), ('Jakarta', 'Indonesia'), ('Johannesburg', 'South Africa', 2), ('Cape Town', 'South Africa'),
   ('Dubai', 'United Arab Emirates'), ('Cardiff', W, 2), ('Vienna', 'Austria'), ('Brussels', 'Belgium'), ('Horsens', 'Denmark'), ('Oslo', 'Norway'),
   ('Gothenburg', 'Sweden'), ('Helsinki', 'Finland'), ('London', E, 6), ('Manchester', E, 2), ('Glasgow', SC, 2), ('Birmingham', E, 3), ('Dublin', IE, 3),
   ('Belfast', NI, 3), ('Newcastle', E, 3), ('Sheffield', E, 3), ('San Diego', US), ('Santa Clara', US), ('Seattle', US), ('Vancouver', CA),
   ('Edmonton', CA), ('Winnipeg', CA), ('Minneapolis', US), ('Kansas City', US), ('Indianapolis', US), ('Pittsburgh', US), ('East Rutherford', US),
   ('Baltimore', US), ('Columbus', US), ('Toronto', CA), ('Chicago', US), ('Milwaukee', US), ('Cleveland', US), ('Detroit', US), ('Philadelphia', US),
   ('Orchard Park', US), ('Montreal', CA), ('Ottawa', CA, 2), ('Foxborough', US)],
}
STATE = {'Uncasville': 'Connecticut', 'Fairfax': 'Virginia', 'East Rutherford': 'New Jersey', 'New York City': 'New York', 'Camden': 'New Jersey',
  'Detroit': 'Michigan', 'Rosemont': 'Illinois', 'San Diego': 'California', 'Las Vegas': 'Nevada', 'Phoenix': 'Arizona', 'San Jose': 'California',
  'Oakland': 'California', 'Los Angeles': 'California', 'Anaheim': 'California', 'Dallas': 'Texas', 'The Woodlands': 'Texas', 'Duluth': 'Georgia',
  'Charlotte': 'North Carolina', 'Tampa': 'Florida', 'Orlando': 'Florida', 'Sunrise': 'Florida', 'Miami': 'Florida', 'Louisville': 'Kentucky',
  'Columbus': 'Ohio', 'Nashville': 'Tennessee', 'Atlanta': 'Georgia', 'Raleigh': 'North Carolina', 'Philadelphia': 'Pennsylvania', 'Mansfield': 'Massachusetts',
  'Wantagh': 'New York', 'Hershey': 'Pennsylvania', 'Pittsburgh': 'Pennsylvania', 'Auburn Hills': 'Michigan', 'Tinley Park': 'Illinois',
  'Minneapolis': 'Minnesota', 'Kansas City': 'Missouri', 'Houston': 'Texas', 'Denver': 'Colorado', 'West Valley City': 'Utah', 'Seattle': 'Washington',
  'Chula Vista': 'California', 'Foxborough': 'Massachusetts', 'Arlington': 'Texas', 'St. Louis': 'Missouri', 'Chicago': 'Illinois', 'Pasadena': 'California',
  'Glendale': 'Arizona', 'El Paso': 'Texas', 'San Antonio': 'Texas', 'Tulsa': 'Oklahoma', 'New Orleans': 'Louisiana', 'Miami Gardens': 'Florida',
  'Santa Clara': 'California', 'Indianapolis': 'Indiana', 'Baltimore': 'Maryland', 'Milwaukee': 'Wisconsin', 'Cleveland': 'Ohio', 'Orchard Park': 'New York'}
stops = {}  # city -> {country, shows, years}
for tour, rows in TOURS.items():
    yr = tour.split()[-1]
    for r in rows:
        city, country, n = r[0], r[1], (r[2] if len(r) > 2 else 1)
        st = stops.setdefault(city, {'country': country, 'shows': 0, 'years': []})
        assert st['country'] == country, city
        st['shows'] += n
        if yr not in st['years']: st['years'].append(yr)
for c, st in stops.items():
    if st['country'] == US: assert c in STATE or c == 'Washington, D.C.', c
def visits(st): return f"{', '.join(st['years'])} · {st['shows']} show{'s' if st['shows'] > 1 else ''}"

CITY_PTS = {10: ['London'], 25: ['New York City', 'Los Angeles', 'Dublin', 'Manchester'],
  40: ['Paris', 'Sydney', 'Toronto', 'Chicago', 'Melbourne', 'Glasgow', 'Birmingham', 'Belfast', 'Cardiff', 'Mexico City', 'Las Vegas', 'Miami',
       'Philadelphia', 'Washington, D.C.', 'Amsterdam', 'Madrid', 'Milan', 'Liverpool', 'Edinburgh', 'Berlin', 'Barcelona', 'Stockholm', 'Copenhagen',
       'Dallas', 'Houston', 'Atlanta', 'Detroit', 'Vancouver', 'Montreal', 'Rio de Janeiro', 'São Paulo', 'Seattle', 'Lisbon', 'Munich', 'Brisbane',
       'Auckland', 'Buenos Aires'],
  80: ['Bogotá', 'Lima', 'Santiago', 'Montevideo', 'Jakarta', 'Manila', 'Bangkok', 'Singapore', 'Hong Kong', 'Johannesburg', 'Cape Town', 'Dubai', 'Osaka',
       'Christchurch', 'Wellington', 'Helsinki', 'Vienna', 'Porto', 'Turin', 'Verona', 'Bern', 'Zürich', 'Düsseldorf', 'Antwerp', 'Gothenburg', 'Oslo',
       'Hamburg', 'Edmonton', 'Winnipeg', 'Ottawa', 'Perth', 'Adelaide', 'Sunderland', 'El Paso', 'Tulsa', 'Wolverhampton'],
  100: ['Watford', 'Westcliff-on-Sea', 'Uncasville', 'Fairfax', 'East Rutherford', 'Camden', 'Rosemont', 'The Woodlands', 'Duluth', 'Sunrise', 'Mansfield',
        'Wantagh', 'Hershey', 'Auburn Hills', 'Tinley Park', 'West Valley City', 'Chula Vista', 'Metz', 'Oberhausen', 'Herning', 'Horsens', 'Bærum',
        'Badalona', 'Saint-Denis', 'Henderson', 'Foxborough', 'Glendale', 'Arlington', 'Miami Gardens', 'Orchard Park', 'Santa Clara', 'Saitama', 'Chiba']}
CITY_AKA = {'New York City': ['new york', 'nyc', 'manhattan'], 'Los Angeles': ['la', 'l a'], 'Washington, D.C.': ['washington dc', 'dc'],
  'Saint-Denis': ['st denis'], 'St. Louis': ['saint louis'], 'Bærum': ['baerum'], 'Düsseldorf': ['duesseldorf'], 'Zürich': ['zuerich'],
  'Rio de Janeiro': ['rio'], 'Mexico City': ['cdmx', 'ciudad de mexico'], 'Las Vegas': ['vegas'], 'Philadelphia': ['philly'],
  'Westcliff-on-Sea': ['westcliff', 'southend'], 'The Woodlands': ['woodlands'], 'Newcastle': ['newcastle upon tyne'], 'Hong Kong': ['hk']}
CITY_EXTRA = [  # metro names they never played inside the limits of, but played right next to
  ('Boston', 40, ['boston'], 'Foxborough and Mansfield, just outside Boston · 2013, 2014, 2015'),
  ('Tokyo', 40, ['tokyo'], 'Chiba and Saitama, just outside Tokyo · 2013, 2015'),
  ('San Francisco', 60, ['sf', 'bay area'], 'Oakland, San Jose and Santa Clara, around the Bay · 2012, 2013, 2015'),
  ('Salt Lake City', 80, ['slc'], 'West Valley City, next to Salt Lake City · 2013'),
  ('Buffalo', 80, [], 'Orchard Park, just outside Buffalo · 2015'),
  ('Long Island', 100, [], 'Jones Beach in Wantagh · 2013')]
def city_pts(c):
    for p, cs in CITY_PTS.items():
        if c in cs: return p
    return 60
for p, cs in CITY_PTS.items():
    for c in cs: assert c in stops, c
cities = []
for c, st in sorted(stops.items()):
    credit = f"{st['country']} · {visits(st)}"
    if c == 'Wolverhampton': credit = "Liam's hometown!! · 2011 · 1 show"
    cities.append((c, city_pts(c), CITY_AKA.get(c), credit))
cities += [(a, p, k or None, cr) for a, p, k, cr in CITY_EXTRA]

COUNTRY_PTS = {10: ['United Kingdom', 'United States'], 25: ['England', 'Ireland', 'Canada', 'Australia'],
  40: ['Scotland', 'Mexico', 'France', 'Germany', 'Italy', 'Spain', 'Japan', 'Brazil', 'Netherlands', 'Sweden'],
  60: ['Wales', 'Northern Ireland', 'New Zealand', 'Denmark', 'Norway', 'Belgium', 'Portugal', 'Switzerland', 'Argentina', 'Chile', 'Austria'],
  80: ['Finland', 'South Africa', 'United Arab Emirates', 'Singapore', 'Hong Kong', 'Colombia', 'Peru'],
  100: ['Uruguay', 'Thailand', 'Philippines', 'Indonesia']}
COUNTRY_AKA = {'United Kingdom': ['uk', 'britain', 'great britain', 'gb'], 'United States': ['usa', 'us', 'america', 'united states of america'],
  'Ireland': ['republic of ireland', 'eire'], 'Netherlands': ['holland', 'the netherlands'], 'United Arab Emirates': ['uae', 'emirates'],
  'Philippines': ['the philippines']}
by_country = {}
for c, st in stops.items(): by_country.setdefault(st['country'], []).append(c)
uk = [c for k in (E, SC, W, NI) for c in by_country[k]]
def eg(cs): cs = sorted(cs, key=lambda c: -stops[c]['shows']); return ', '.join(cs[:3]) + (f' +{len(cs) - 3} more' if len(cs) > 3 else '')
countries = []
for p, cs in COUNTRY_PTS.items():
    for c in cs:
        where = uk if c == 'United Kingdom' else by_country[c]
        cr = eg(where) + (' (technically a territory!)' if c == 'Hong Kong' else '')
        countries.append((c, p, COUNTRY_AKA.get(c), cr))
assert {c for c, *_ in countries} >= set(by_country), set(by_country) - {c for c, *_ in countries}

STATE_PTS = {10: ['California', 'New York'], 25: ['Florida', 'Texas', 'New Jersey'],
  40: ['Illinois', 'Pennsylvania', 'Massachusetts', 'Georgia', 'Nevada', 'Michigan', 'Washington'],
  60: ['Ohio', 'Tennessee', 'North Carolina', 'Arizona', 'Minnesota', 'Missouri', 'Colorado', 'Virginia', 'Maryland'],
  80: ['Connecticut', 'Kentucky', 'Utah', 'Indiana', 'Wisconsin', 'Louisiana'], 100: ['Oklahoma']}
cities_in = {}
for c, s in STATE.items(): cities_in.setdefault(s, []).append(c)
assert {s for ss in STATE_PTS.values() for s in ss} == set(cities_in), set(cities_in) ^ {s for ss in STATE_PTS.values() for s in ss}
states = [(s, p, ['washington state'] if s == 'Washington' else None, eg(cities_in[s])) for p, ss in STATE_PTS.items() for s in ss]
ALL_STATES = ['Alabama', 'Alaska', 'Arizona', 'Arkansas', 'California', 'Colorado', 'Connecticut', 'Delaware', 'Florida', 'Georgia', 'Hawaii', 'Idaho',
  'Illinois', 'Indiana', 'Iowa', 'Kansas', 'Kentucky', 'Louisiana', 'Maine', 'Maryland', 'Massachusetts', 'Michigan', 'Minnesota', 'Mississippi', 'Missouri',
  'Montana', 'Nebraska', 'Nevada', 'New Hampshire', 'New Jersey', 'New Mexico', 'New York', 'North Carolina', 'North Dakota', 'Ohio', 'Oklahoma', 'Oregon',
  'Pennsylvania', 'Rhode Island', 'South Carolina', 'South Dakota', 'Tennessee', 'Texas', 'Utah', 'Vermont', 'Virginia', 'Washington', 'West Virginia',
  'Wisconsin', 'Wyoming']
assert set(cities_in) <= set(ALL_STATES)

# ---------- 1D songs the boys helped write (Writer(s) columns on the album pages) ----------
WROTE = {'Taken': 'all five', 'Everything About You': 'all five', 'Same Mistakes': 'all five',
  'Last First Kiss': 'Liam, Louis and Zayn', 'Back for You': 'Harry, Niall, Liam and Louis', 'Summer Love': 'all five', 'Still the One': 'Liam, Louis and Harry',
  'Irresistible': 'all five', 'Story of My Life': 'all five', 'Diana': 'Louis and Liam', 'Midnight Memories': 'Louis and Liam',
  "Don't Forget Where You Belong": 'Niall (with McFly)', 'Strong': 'Louis', 'Happily': 'Harry', 'Right Now': 'Louis, Liam and Harry',
  'Little Black Dress': 'Louis and Liam', 'Through the Dark': 'Louis and Liam', 'Something Great': 'Harry (with Gary Lightbody)',
  'Little White Lies': 'Louis and Liam', 'Better Than Words': 'Louis and Liam', "Why Don't We Go There?": 'Louis', 'Does He Know?': 'Louis and Liam',
  'Alive': 'Louis', 'Steal My Girl': 'Louis and Liam', 'Ready to Run': 'Louis and Liam', 'Where Do Broken Hearts Go': 'Harry',
  "Fool's Gold": 'all five', 'Night Changes': 'all five', 'No Control': 'Louis and Liam', 'Fireproof': 'Liam and Louis', 'Spaces': 'Louis and Liam',
  'Stockholm Syndrome': 'Harry', 'Clouds': 'Louis, Liam and Zayn', 'Change Your Ticket': 'all five', 'Illusion': 'Liam',
  'Perfect': 'Harry and Louis', 'End of the Day': 'Liam and Louis', 'If I Could Fly': 'Harry', 'Long Way Down': 'Liam and Louis', 'Never Enough': 'Niall',
  'Olivia': 'Harry', 'What a Feeling': 'Louis and Liam', 'Love You Goodbye': 'Louis', 'History': 'Liam and Louis', 'Temporary Fix': 'Niall',
  'Walking in the Wind': 'Harry', 'Wolves': 'Niall and Liam', 'A.M.': 'Harry, Niall, Liam and Louis', 'Home': 'Louis and Liam'}
for t in WROTE: assert t in by, t

# ---------- the two X Factor lists from last round ----------
XF = [("Torn", 10, None, "the five together, at judges' houses AND the final"), ('Viva la Vida', 25, None, 'live show, week 1'),
  ("Isn't She Lovely", 25, None, "Harry's solo audition (Stevie Wonder)"), ('Hey There Delilah', 40, None, "Louis's solo audition (Plain White T's)"),
  ("Summer of '69", 40, ['summer of 69'], 'quarter-final'), ('Chasing Cars', 40, None, 'semi-final'), ('So Sick', 40, None, "Niall's solo audition (Ne-Yo)"),
  ('Cry Me a River', 60, None, "Liam's solo audition (Michael Bublé's version)"), ('Let Me Love You', 60, None, "Zayn's solo audition (Mario)"),
  ('Your Song', 60, None, 'the final'), ('Only Girl (In the World)', 60, ['only girl'], 'semi-final'), ('Kids in America', 60, None, 'live show, week 5'),
  ('Total Eclipse of the Heart', 60, None, 'live show, week 4'), ('My Life Would Suck Without You', 80, None, 'live show, week 2'),
  ("She's the One", 80, None, 'the final, with Robbie Williams!!'), ('All You Need Is Love', 80, None, 'Beatles week'),
  ('Hey, Soul Sister', 80, None, "Harry's first try at his audition (Train)"), ('Nobody Knows', 100, None, 'live show, week 3'),
  ('You Are So Beautiful', 100, None, 'quarter-final'), ('Something About the Way You Look Tonight', 100, None, 'Elton John week'),
  ('Heroes', 100, None, "the finalists' charity single"), ("Elvis Ain't Dead", 100, None, "Louis's first try at his audition (Scouting for Girls)"),
  ('Fly Me to the Moon', 100, None, "Liam's FIRST audition, back in 2008 (Frank Sinatra)")]

def merge_albums(codes, picks):
    out = {}
    for c in codes: out.update(album(c, {}))
    return tiered(out, picks)

#__DAYS__
def lst(xs, n=3): xs = [f'“{x}”' for x in xs]; return ', '.join(xs[:n]) + (f' +{len(xs) - n} more' if len(xs) > n else '')
def ranked(table, aka={}, credit={}):
    out = []
    for p, names in table.items():
        for nm in names: out.append((nm, p, aka.get(nm), credit[nm]))
    names = [o[0] for o in out]; assert len(names) == len(set(names)), {x for x in names if names.count(x) > 1}
    assert set(credit) == set(names), set(credit) ^ set(names)
    return out
BAND = ['Harry Styles', 'Niall Horan', 'Louis Tomlinson', 'Liam Payne', 'Zayn Malik', 'Harry', 'Niall', 'Louis', 'Liam', 'Zayn']

# ---------- songwriters outside the band (Writer(s) columns of the five album pages) ----------
W = {}
def wr(song, *names):
    assert song in by, song
    for n in names: W.setdefault(n, []).append(song)
for t in ['What Makes You Beautiful', 'One Thing', 'I Wish', "Live While We're Young", 'Kiss You', 'Last First Kiss', 'Heart Attack', 'Change My Mind',
          'Back for You', 'Nobody Compares', 'Still the One', 'Magic']: wr(t, 'Rami Yacoub', 'Carl Falk', 'Savan Kotecha')
wr('Happily', 'Carl Falk', 'Savan Kotecha'); wr('Up All Night', 'Savan Kotecha', 'Matt Squire'); wr('Na Na Na', 'Savan Kotecha', 'Matt Squire', 'Iain James', 'James Murray', 'Mustapha Omer')
wr('Save You Tonight', 'Savan Kotecha', 'RedOne', 'BeatGeek', 'Jimmy Joker', 'Teddy Sky', 'Achraf Jannusi', 'Alaina Beaton')
wr('Another World', 'RedOne', 'Teddy Sky', 'Achraf Jannusi', 'Bilal Hajji', 'Eric Sanicola', 'Geo Slam')
wr('Gotta Be You', 'Steve Mac', 'August Rigo'); wr('Tell Me a Lie', 'Kelly Clarkson', 'Tom Meredith', 'Shep Solomon')
wr('Taken', 'Toby Gad', 'Lindy Robbins'); wr('Truly Madly Deeply', 'Toby Gad', 'Lindy Robbins', 'Trevor Dahl')
for t in ['I Want', 'I Would', "Don't Forget Where You Belong", 'Irresistible']: wr(t, 'Tom Fletcher')
for t in ['I Would', "Don't Forget Where You Belong", 'Irresistible']: wr(t, 'Danny Jones', 'Dougie Poynter')
for t in ['Everything About You', 'Same Mistakes', 'Summer Love']: wr(t, 'Steve Robson', 'Wayne Hector')
wr('Summer Love', 'Lindy Robbins'); wr('I Should Have Kissed You', 'Steve Robson', 'Ina Wroldsen'); wr("Why Don't We Go There?", 'Steve Robson', 'Wayne Hector', 'Claude Kelly')
wr('Half a Heart', 'Steve Robson', 'Ed Drewett', 'Lindy Robbins'); wr('Stand Up', 'Roy Stride', 'Josh Wilkinson')
wr('Moments', 'Ed Sheeran', 'Si Hulbert'); wr('Little Things', 'Ed Sheeran', 'Fiona Bevan'); wr('Over Again', 'Ed Sheeran', 'Robert Conlon', 'Alexander Gowers'); wr('18', 'Ed Sheeran', 'Oliver Frank')
for t in ['Kiss You', 'Heart Attack', 'Nobody Compares']: wr(t, 'Shellback')
for t in ['Kiss You', 'Heart Attack']: wr(t, 'Kristian Lundin')
for t in ['Kiss You', 'Last First Kiss', 'Back for You']: wr(t, 'Kristoffer Fogelmark', 'Albin Nedler')
wr('Rock Me', 'Allan Grigg', 'Sam Hollander', 'Peter Svensson', 'Dr. Luke', 'Cirkut')
wr("They Don't Know About Us", 'Peter Wallevik', 'Tebey', 'Tommy Gregersen', 'Tommy Lee James'); wr('Loved You First', 'Tebey', 'Tommy Lee James', 'Tim Wood')
wr("She's Not Afraid", 'Tim Wood'); wr('Right Now', 'Ryan Tedder'); wr('Little Black Dress', 'Teddy Geiger'); wr('Where Do Broken Hearts Go', 'Teddy Geiger', 'Ruth-Anne Cunningham', 'Ali Tamposi')
wr('No Control', 'Ruth-Anne Cunningham'); wr('Through the Dark', 'Toby Smith'); wr('Something Great', 'Jacknife Lee', 'Gary Lightbody')
wr('One Way or Another (Teenage Kicks)', 'Debbie Harry', 'Nigel Harrison', 'John O\'Neill')
wr("Fool's Gold", 'MoZella'); wr('Perfect', 'MoZella', 'Jacob Kasher', 'Jesse Shatkin'); wr('Stockholm Syndrome', 'Johan Carlsson'); wr('If I Could Fly', 'Johan Carlsson', 'Ross Golan')
wr('Change Your Ticket', 'Sam Martin'); wr('End of the Day', 'Jacob Kasher', 'LunchMoney Lewis'); wr('Love You Goodbye', 'Jacob Kasher')
wr('What a Feeling', 'Mike Needle', 'Daniel Bryer'); wr('I Want to Write You a Song', 'Ammar Malik'); wr('Temporary Fix', 'TMS'); wr('Wolves', 'Will Champlin', 'Andrew Haas', 'Ian Franzino')
for t in ['Best Song Ever', 'Little White Lies', 'Steal My Girl', 'Act My Age', 'Hey Angel', 'End of the Day', 'History', 'A.M.']: wr(t, 'Ed Drewett')
for t in ['Best Song Ever', 'Little White Lies', 'Steal My Girl', 'End of the Day', 'History', 'Temporary Fix', 'A.M.']: wr(t, 'Wayne Hector')
JS = ['More Than This', 'Stole My Heart', "C'mon, C'mon", "She's Not Afraid", 'Story of My Life', 'Diana', 'Midnight Memories', 'You & I', 'Strong', 'Through the Dark',
      'Better Than Words', 'Does He Know?', 'Alive', 'Ready to Run', "Fool's Gold", 'Night Changes', 'No Control', 'Fireproof', 'Spaces', 'Clouds', 'Illusion',
      'Once in a Lifetime', 'Drag Me Down', 'Infinity', 'Long Way Down', 'Never Enough', 'What a Feeling', 'Walking in the Wind', 'Home']
for t in JS: wr(t, 'Jamie Scott')
JB = ["C'mon, C'mon", "She's Not Afraid", 'Loved You First', 'Best Song Ever', 'Story of My Life', 'Diana', 'Midnight Memories', 'You & I', 'Strong', 'Little Black Dress',
      'Little White Lies', 'Better Than Words', 'Does He Know?', 'Alive', 'Steal My Girl', 'Ready to Run', 'Where Do Broken Hearts Go', 'Girl Almighty', 'Night Changes',
      'No Control', 'Fireproof', 'Spaces', 'Stockholm Syndrome', 'Clouds', 'Change Your Ticket', 'Illusion', 'Once in a Lifetime', 'Act My Age', 'Hey Angel',
      'Drag Me Down', 'Perfect', 'Infinity', 'End of the Day', 'Long Way Down', 'Never Enough', 'Olivia', 'Love You Goodbye', 'I Want to Write You a Song', 'History',
      'Walking in the Wind', 'A.M.']
for t in JB: wr(t, 'Julian Bunetta')
for t in JB + ['Girl Almighty']:
    if t not in ('Where Do Broken Hearts Go', 'Love You Goodbye'): wr(t, 'John Ryan')
W['John Ryan'] = sorted(set(W['John Ryan']), key=W['John Ryan'].index)
GROUPS = {'McFly': ['Tom Fletcher', 'Danny Jones', 'Dougie Poynter'], 'Snow Patrol': ['Gary Lightbody'], 'OneRepublic': ['Ryan Tedder'],
          'Blondie': ['Debbie Harry', 'Nigel Harrison'], 'The Undertones': ["John O'Neill"], 'Scouting for Girls': ['Roy Stride']}
WRITER_PTS = {10: ['Ed Sheeran'], 25: ['McFly', 'Tom Fletcher', 'Kelly Clarkson'],
  40: ['Julian Bunetta', 'John Ryan', 'Jamie Scott', 'Savan Kotecha', 'Ryan Tedder', 'OneRepublic', 'Gary Lightbody', 'Snow Patrol', 'Rami Yacoub', 'Carl Falk',
       'Danny Jones', 'Dougie Poynter', 'Teddy Geiger', 'Wayne Hector', 'Blondie', 'Debbie Harry'],
  60: ['Ed Drewett', 'Shellback', 'Fiona Bevan', 'Steve Mac', 'RedOne', 'Dr. Luke', 'Toby Gad', 'Lindy Robbins', 'Steve Robson', 'Ali Tamposi', 'Ruth-Anne Cunningham',
       'Jacob Kasher', 'Claude Kelly', 'Cirkut', 'Ammar Malik', 'MoZella', 'Johan Carlsson', 'Ross Golan', 'Jesse Shatkin', 'LunchMoney Lewis', 'Scouting for Girls',
       'Roy Stride', 'The Undertones', "John O'Neill", 'Nigel Harrison', 'Jacknife Lee', 'Tommy Lee James'],
  80: ['Kristian Lundin', 'Kristoffer Fogelmark', 'Albin Nedler', 'Ina Wroldsen', 'Tebey', 'Toby Smith', 'Tim Wood', 'Si Hulbert', 'Oliver Frank', 'Sam Martin',
       'August Rigo', 'Matt Squire', 'Teddy Sky', 'Bilal Hajji', 'Iain James', 'Trevor Dahl', 'Sam Hollander', 'Peter Svensson', 'Allan Grigg', 'Mike Needle',
       'Daniel Bryer', 'Robert Conlon', 'Alexander Gowers', 'Tom Meredith', 'Shep Solomon', 'Josh Wilkinson', 'Will Champlin', 'Peter Wallevik', 'Tommy Gregersen'],
  100: ['BeatGeek', 'Jimmy Joker', 'Achraf Jannusi', 'Alaina Beaton', 'Eric Sanicola', 'Geo Slam', 'James Murray', 'Mustapha Omer', 'TMS', 'Andrew Haas', 'Ian Franzino']}
wcredit = {}
for n, songs in W.items(): wcredit[n] = 'co-wrote ' + lst(songs)
for g, ms in GROUPS.items():
    songs = []
    for m in ms:
        for t in W[m]:
            if t not in songs: songs.append(t)
    wcredit[g] = f"{' / '.join(ms)} · co-wrote {lst(songs)}"
wcredit['Ammar Malik'] += ' (no relation to Zayn!!)'
wcredit['Kelly Clarkson'] += ' (yes, THAT Kelly Clarkson)'
wcredit['Roy Stride'] += " (Scouting for Girls, who also wrote Louis's audition song!)"
wcredit['Scouting for Girls'] += " (Louis sang their song at his audition!)"
WAKA = {'Ed Sheeran': ['ed', 'sheeran'], 'RedOne': ['nadir khayat', 'red one'], 'Dr. Luke': ['lukasz gottwald'], 'Cirkut': ['henry walter'],
        'MoZella': ['maureen mcdonald'], 'LunchMoney Lewis': ['lunch money lewis', 'gamal lewis'], 'Tebey': ['tebey ottoh'], 'Teddy Geiger': ['theodore geiger'],
        'Debbie Harry': ['deborah harry'], 'McFly': ['mcfly'], 'OneRepublic': ['one republic']}
writers = ranked(WRITER_PTS, WAKA, wcredit)

# ---------- singers with a song WITH one of the boys (member + group discography pages) ----------
COLLAB = {  # artist: (who, song, year or None)
  'Anne-Marie': ('Niall', 'Our Song', 2021), 'Maren Morris': ('Niall', 'Seeing Blind', None), 'Ella Bright': ('Niall', 'Baby Now That I Found You', None),
  'Lizzy McAlpine': ('Niall', 'You Could Start a Cult', None), 'Myles Smith': ('Niall', 'Drive Safe', 2026), 'Julia Michaels': ('Niall', 'What a Time', 2019),
  'Ashe': ('Niall', 'Moral of the Story', 2020), 'Fletcher': ('Niall', 'Lover', None),
  'Kehlani': ('Zayn', 'Wrong', None), 'Taylor Swift': ('Zayn', "I Don't Wanna Live Forever", 2017), 'PartyNextDoor': ('Zayn', 'Still Got Time', 2017),
  'Sia': ('Zayn', 'Dusk Till Dawn', None), 'Timbaland': ('Zayn', 'Too Much', None), 'Nicki Minaj': ('Zayn', 'No Candle No Light', None),
  'Shaed': ('Zayn', 'Trampoline (Remix)', 2019), 'R3hab': ('Zayn', 'Flames', 2020), 'Jungleboi': ('Zayn', 'Flames', 2020),
  'Ingrid Michaelson': ('Zayn', 'To Begin Again', 2021), 'Jimi Hendrix': ('Zayn', 'Angel', 2022), 'Jisoo': ('Zayn', 'Eyes Closed', 2025),
  'Chris Brown': ('Zayn', 'Back to Sleep (Remix)', 2016), 'Usher': ('Zayn', 'Back to Sleep (Remix)', 2016), 'Snakehips': ('Zayn', 'Cruel', 2016),
  'M.I.A.': ('Zayn', 'Freedun', None), 'Sabrina Claudio': ('Zayn', 'Rumors', 2019), 'AUR': ('Zayn', 'Tu Hai Kahan', 2024), 'Ayra Starr': ('Zayn', 'Heaven Baby', 2026),
  'August Alsina': ('Zayn', "Don't Matter (Remix)", 2018), 'Zhavia Ward': ('Zayn', 'A Whole New World', 2019), 'Becky G': ('Zayn', 'Un Mundo Ideal', 2019),
  'Aitana': ('Zayn', 'Un Mundo Ideal', 2019), 'Teddy Pendergrass': ('Zayn', "You Can't Hide (remix)", 2016), 'Grandmaster Flash': ('Zayn', "You Can't Hide (remix)", 2016),
  'Yung Bleu': ('Zayn', 'Fire Inside', 2022),
  'Quavo': ('Liam', 'Strip That Down', 2017), 'Zedd': ('Liam', 'Get Low', None), 'Rita Ora': ('Liam', 'For You', 2018), 'J Balvin': ('Liam', 'Familiar', None),
  'French Montana': ('Liam', 'First Time', None), 'Jonas Blue': ('Liam', 'Polaroid', None), 'Lennon Stella': ('Liam', 'Polaroid', None),
  'A Boogie wit da Hoodie': ('Liam', 'Stack It Up', 2019), 'Cheat Codes': ('Liam', 'Live Forever', None), 'Dixie D\'Amelio': ('Liam', 'Naughty List', 2020),
  'Alesso': ('Liam', 'Midnight', 2020), 'LunchMoney Lewis': ('1D', 'Drag Me Down (Big Payno remix)', 2015),
  'Steve Aoki': ('Louis', 'Just Hold On', 2016), 'Bebe Rexha': ('Louis', 'Back to You', 2017), 'Digital Farm Animals': ('Louis', 'Back to You', 2017),
  'JLS': ('1D', 'Wishing on a Star', 2011)}
COLLAB_PTS = {10: ['Taylor Swift'], 25: ['Sia', 'Quavo'],
  40: ['Rita Ora', 'Zedd', 'Steve Aoki', 'Bebe Rexha', 'Anne-Marie', 'J Balvin', 'Maren Morris', 'Nicki Minaj', 'Jisoo'],
  60: ['Kehlani', 'PartyNextDoor', 'Julia Michaels', 'Ashe', 'Jonas Blue', 'Lennon Stella', 'Alesso', 'Cheat Codes', 'Timbaland', 'Lizzy McAlpine', 'Chris Brown',
       'Usher', 'Zhavia Ward', 'A Boogie wit da Hoodie', 'French Montana', 'Dixie D\'Amelio', 'Digital Farm Animals', 'JLS'],
  80: ['Snakehips', 'M.I.A.', 'Sabrina Claudio', 'Shaed', 'R3hab', 'Ingrid Michaelson', 'Fletcher', 'Myles Smith', 'Ayra Starr', 'August Alsina', 'Becky G', 'Aitana', 'Ella Bright'],
  100: ['Jimi Hendrix', 'Jungleboi', 'AUR', 'Teddy Pendergrass', 'Grandmaster Flash', 'Yung Bleu', 'LunchMoney Lewis']}
ccredit = {a: f"{w} · “{s}”" + (f' ({y})' if y else '') for a, (w, s, y) in COLLAB.items()}
ccredit['Jimi Hendrix'] += ' (yes, really!!)'
CAKA = {'PartyNextDoor': ['party next door', 'pnd'], 'A Boogie wit da Hoodie': ['a boogie'], 'R3hab': ['rehab'], 'Nicki Minaj': ['nicki'],
        'Zhavia Ward': ['zhavia'], 'Jisoo': ['jisoo blackpink'], 'LunchMoney Lewis': ['lunch money lewis'], 'Dixie D\'Amelio': ['dixie damelio', 'dixie']}
collabs = ranked(COLLAB_PTS, CAKA, ccredit)

# ---------- X Factor 2010 people (series 7 page) ----------
XFP_PTS = {10: ['Simon Cowell'], 25: ['Cheryl Cole', 'Louis Walsh', 'Cher Lloyd'],
  40: ['Dannii Minogue', 'Matt Cardle', 'Dermot O\'Leary', 'Rebecca Ferguson', 'Katy Perry', 'Nicole Scherzinger'],
  60: ['Mary Byrne', 'Wagner', 'Konnie Huq', 'Geri Halliwell', 'Pixie Lott', 'Natalie Imbruglia'],
  80: ['Katie Waissel', 'Belle Amie', 'Aiden Grimshaw', 'Paije Richardson', 'Treyc Cohen'],
  100: ['John Adeleye', 'Diva Fever', 'Storm Lee', 'F.Y.D.', 'Nicolo Festa']}
xcredit = {'Simon Cowell': 'judge, and their mentor', 'Cheryl Cole': 'judge (mentored the Girls)', 'Louis Walsh': 'judge (mentored the Over 28s)',
  'Dannii Minogue': 'judge (mentored the Boys)', "Dermot O'Leary": 'presenter', 'Konnie Huq': 'presenter of The Xtra Factor',
  'Katy Perry': 'guest judge, Dublin auditions', 'Nicole Scherzinger': 'guest judge, Manchester auditions and bootcamp',
  'Geri Halliwell': 'guest judge, Glasgow auditions', 'Pixie Lott': 'guest judge, Cardiff auditions',
  'Natalie Imbruglia': 'guest judge in Birmingham... AND the voice of “Torn”!!'}
PLACE = [('Matt Cardle', 'the winner!!'), ('Rebecca Ferguson', 'runner-up'), ('Cher Lloyd', '4th'), ('Mary Byrne', '5th'), ('Wagner', '6th'),
  ('Katie Waissel', '7th'), ('Paije Richardson', '8th'), ('Aiden Grimshaw', '9th'), ('Treyc Cohen', '10th'), ('Belle Amie', '11th'), ('John Adeleye', '12th'),
  ('Diva Fever', '13th'), ('Storm Lee', '14th'), ('F.Y.D.', '15th'), ('Nicolo Festa', '16th')]
for n, pl in PLACE: xcredit[n] = f'finalist · {pl}'
xcredit['Belle Amie'] += ' (the girl group made at bootcamp, same day as 1D!)'
XAKA = {'Cheryl Cole': ['cheryl', 'cheryl tweedy'], 'Simon Cowell': ['simon'], 'F.Y.D.': ['fyd'], 'Dannii Minogue': ['dannii', 'danni minogue']}
xfp = ranked(XFP_PTS, XAKA, xcredit)

# ---------- famous people the boys have dated (stated as fact on the member pages, partner has own article) ----------
DATE_PTS = {10: ['Taylor Swift'], 25: ['Gigi Hadid', 'Perrie Edwards'], 40: ['Kendall Jenner', 'Olivia Wilde', 'Cheryl', 'Zoë Kravitz'],
  60: ['Hailee Steinfeld', 'Caroline Flack'], 80: ['Camille Rowe', 'Taylor Russell', 'Danielle Campbell', 'Maya Henry', 'Zara McDermott'], 100: ['Rebecca Ferguson']}
dcredit = {'Taylor Swift': 'Harry · 2012', 'Gigi Hadid': 'Zayn · 2015–2021', 'Perrie Edwards': 'Zayn · 2011–2015', 'Kendall Jenner': 'Harry',
  'Olivia Wilde': 'Harry · 2021–2022', 'Cheryl': 'Liam · 2016–2018', 'Zoë Kravitz': 'Harry · since 2025', 'Hailee Steinfeld': 'Niall · 2017–2018',
  'Caroline Flack': 'Harry · 2011–2012', 'Camille Rowe': 'Harry · 2017–2018', 'Taylor Russell': 'Harry · 2023–2024', 'Danielle Campbell': 'Louis · 2015–2016',
  'Maya Henry': 'Liam · 2019–2022', 'Zara McDermott': 'Louis · since 2025', 'Rebecca Ferguson': 'Zayn · she was the 2010 X Factor runner-up!!'}
DAKA = {'Taylor Swift': ['taylor', 'tswift'], 'Gigi Hadid': ['gigi'], 'Perrie Edwards': ['perrie'], 'Kendall Jenner': ['kendall'], 'Cheryl': ['cheryl cole', 'cheryl tweedy'],
        'Hailee Steinfeld': ['hailee'], 'Zoë Kravitz': ['zoe']}
dated = ranked(DATE_PTS, DAKA, dcredit)

# ---------- award shows where 1D won (List of awards and nominations page) ----------
AW = {'Brit Awards': '2012–2016 (5 years running!)', 'Teen Choice Awards': '2012, 2015, 2016', 'MTV Video Music Awards': '2012',
  'American Music Awards': '2013', "Nickelodeon Kids' Choice Awards": '2013 (USA)', 'Billboard Music Awards': '2013, 2015', 'MTV Europe Music Awards': '2012, 2014',
  "People's Choice Awards": '2013', 'Radio Disney Music Awards': '2013, 2014, 2016', 'BBC Radio 1 Teen Awards': '2012, 2015', 'NME Awards': '2012',
  'World Music Awards': '2014', "Nickelodeon UK Kids' Choice Awards": '2012', 'ARIA Music Awards': '2012 (Australia)', 'MuchMusic Video Awards': '2015 (Canada)',
  'YouTube Music Awards': '2015', 'Billboard Touring Awards': '2013', 'Shorty Awards': '2013', 'Bambi Awards': '2012 (Germany)', 'Bravo Otto': '2012 (Germany)',
  'Japan Gold Disc Awards': '2013', 'NRJ Music Awards': '2012 (France)', 'MTV Video Music Awards Brazil': '2012', 'MTV Music Awards Italy': '2013, 2016',
  "Nickelodeon Mexico Kids' Choice Awards": '2012, 2014, 2015', "Nickelodeon Australian Kids' Choice Awards": '2013',
  'Los Premios 40 Principales España': '2012, 2014 (Spain)', 'Music Video Honours': '2011 (4Music, UK)', 'IFPI Global Recording Artist Award': '2014',
  'JIM Awards': '2012, 2015 (Belgium)', 'Telehit Awards': '2012 (Mexico)', 'Myx Music Awards': '2013 (Philippines)', 'Meus Prêmios Nick': '2012, 2015 (Brazil)',
  "Nickelodeon Kids' Choice Awards Argentina": '2012', "Nickelodeon Kids' Choice Awards Colombia": '2014', 'Los Premios 40 Principales América': '2012',
  'NewNowNext Awards': '2013', 'Pure Beauty Awards': '2013, 2014', 'United By Pop Awards': '2018', 'Youth Rock Awards': '2011', 'FiFi Awards': '2014 (for their perfume!)',
  'Rockbjörnen': 'Sweden'}
AW_PTS = {10: ['Brit Awards'], 25: ['Teen Choice Awards', 'MTV Video Music Awards', 'American Music Awards', "Nickelodeon Kids' Choice Awards"],
  40: ['Billboard Music Awards', 'MTV Europe Music Awards', "People's Choice Awards", 'Radio Disney Music Awards'],
  60: ['BBC Radio 1 Teen Awards', 'NME Awards', 'World Music Awards', "Nickelodeon UK Kids' Choice Awards", 'ARIA Music Awards', 'MuchMusic Video Awards',
       'YouTube Music Awards', 'Billboard Touring Awards', 'Shorty Awards'],
  80: ['Bambi Awards', 'Bravo Otto', 'Japan Gold Disc Awards', 'NRJ Music Awards', 'MTV Video Music Awards Brazil', 'MTV Music Awards Italy',
       "Nickelodeon Mexico Kids' Choice Awards", "Nickelodeon Australian Kids' Choice Awards", 'Los Premios 40 Principales España', 'Music Video Honours',
       'IFPI Global Recording Artist Award'],
  100: ['JIM Awards', 'Telehit Awards', 'Myx Music Awards', 'Meus Prêmios Nick', "Nickelodeon Kids' Choice Awards Argentina", "Nickelodeon Kids' Choice Awards Colombia",
        'Los Premios 40 Principales América', 'NewNowNext Awards', 'Pure Beauty Awards', 'United By Pop Awards', 'Youth Rock Awards', 'FiFi Awards', 'Rockbjörnen']}
acredit = {a: f'won {y}' if y[0].isdigit() else f'won ({y})' for a, y in AW.items()}
AAKA = {'Brit Awards': ['brits', 'brit', 'the brits', 'brit award'], 'Teen Choice Awards': ['teen choice', 'tcas', 'tca'],
  'MTV Video Music Awards': ['vmas', 'vma', 'mtv vmas', 'video music awards'], 'American Music Awards': ['amas', 'ama'],
  "Nickelodeon Kids' Choice Awards": ['kids choice awards', 'kids choice', 'kcas', 'kca'], 'Billboard Music Awards': ['bbmas', 'billboard', 'billboard awards'],
  'MTV Europe Music Awards': ['emas', 'ema', 'mtv emas', 'europe music awards'], "People's Choice Awards": ['peoples choice', 'pcas'],
  'Radio Disney Music Awards': ['rdmas', 'radio disney'], 'BBC Radio 1 Teen Awards': ['radio 1 teen awards', 'teen awards'], 'NME Awards': ['nme'],
  'ARIA Music Awards': ['arias', 'aria'], 'MuchMusic Video Awards': ['muchmusic', 'mmvas'], 'YouTube Music Awards': ['youtube awards'], 'Shorty Awards': ['shortys'],
  'Bambi Awards': ['bambi', 'bambis'], 'Japan Gold Disc Awards': ['japan gold disc'], 'NRJ Music Awards': ['nrj'], 'MTV Video Music Awards Brazil': ['vma brazil', 'vmb'],
  'MTV Music Awards Italy': ['mtv italy'], "Nickelodeon Mexico Kids' Choice Awards": ['kids choice awards mexico'],
  "Nickelodeon Australian Kids' Choice Awards": ['kids choice awards australia'], 'Los Premios 40 Principales España': ['40 principales', 'premios 40 principales'],
  'Music Video Honours': ['4music video honours'], 'IFPI Global Recording Artist Award': ['ifpi'], 'JIM Awards': ['jim'], 'Telehit Awards': ['telehit'],
  'Myx Music Awards': ['myx'], "Nickelodeon UK Kids' Choice Awards": ['kids choice awards uk'], 'FiFi Awards': ['fifis']}
awards = ranked(AW_PTS, AAKA, acredit)
NOM_ONLY = ['iHeartRadio Music Awards', 'JUNO Awards', 'Kerrang! Awards', 'MTV Video Music Awards Japan', 'Young Hollywood Awards', 'UK Music Video Awards',
            'O Music Awards', 'Do Something Awards', 'Golden Trailer Awards', 'Canadian Radio Music Awards', 'International Dance Music Awards', 'Premios Oye!',
            'Neox Fan Awards', 'Pollstar Awards']

# ---------- acts that toured with 1D (tour pages: opening acts; 1D page: tours they opened on) ----------
TOUR_ACTS = {'5 Seconds of Summer': 'opened Take Me Home (2013) and Where We Are (2014)', 'Big Time Rush': 'THEY opened for Big Time Rush in 2012 (Better with U Tour)',
  'Olly Murs': 'opened Up All Night in North America (2012) and Japan (2013)', 'Icona Pop': 'opened On the Road Again (2015)',
  'McBusted': 'opened Where We Are (2014) and On the Road Again (2015)', 'Camryn': 'opened Up All Night and Take Me Home',
  'Jamie Lawson': 'opened On the Road Again in London (2015)', 'Augustana': 'opened On the Road Again (2015)',
  'Samantha Jade': 'opened On the Road Again in Australia (2015)', 'Abraham Mateo': 'opened Where We Are in Lima and Barcelona (2014)',
  'Boyce Avenue': 'opened Up All Night in the UK and Ireland (2011–12)', 'Jamie Scott': 'opened Where We Are (2014)... and co-wrote loads of their songs!!',
  'Justice Crew': 'opened Up All Night in Australia (2012)', 'Johnny Ruffo': 'opened Up All Night in Australia (2012)',
  'Annah Mac': 'opened Up All Night in New Zealand (2012)', 'Manika': 'opened Up All Night in North America (2012)',
  'Matt Lonsdale': 'opened Up All Night in the UK and Ireland (2011–12)', 'JetLag': 'opened Take Me Home in Mexico City (2013)',
  'El Freaky': 'opened Where We Are in Bogotá (2014)', 'Sonus': 'opened Where We Are in Buenos Aires (2014)', 'P9': 'opened Where We Are in Rio (2014)',
  'D.A.M.A': 'opened Where We Are in Porto (2014)', 'DJ Lincey': 'opened On the Road Again in Singapore (2015)', 'DJ Ono': 'opened On the Road Again in Bangkok (2015)',
  'DJ Yin': 'opened On the Road Again in Hong Kong (2015)', 'DJ Nivram': 'opened On the Road Again in Manila (2015)', 'CDLC': 'opened On the Road Again in Jakarta (2015)',
  'Johnny Apple': 'opened On the Road Again in Johannesburg (2015)'}
TA_PTS = {10: ['5 Seconds of Summer'], 25: ['Big Time Rush', 'Olly Murs'], 40: ['Icona Pop', 'McBusted', 'Camryn'],
  60: ['Jamie Lawson', 'Augustana', 'Samantha Jade', 'Abraham Mateo', 'Boyce Avenue', 'Jamie Scott'],
  80: ['Justice Crew', 'Johnny Ruffo', 'Annah Mac', 'Manika', 'Matt Lonsdale'],
  100: ['JetLag', 'El Freaky', 'Sonus', 'P9', 'D.A.M.A', 'DJ Lincey', 'DJ Ono', 'DJ Yin', 'DJ Nivram', 'CDLC', 'Johnny Apple']}
TAKA = {'5 Seconds of Summer': ['5sos', 'five seconds of summer', '5 sos'], 'Big Time Rush': ['btr'], 'McBusted': ['mcfly', 'busted'], 'D.A.M.A': ['dama']}
tour_acts = ranked(TA_PTS, TAKA, TOUR_ACTS)

# ---------- days ----------
any_song = {s['title']: ed_default(s) for s in SONGS}
for t in SINGLES: any_song[t] = 40
any_song['More Than This'] = 60
tiered(any_song, {10: ['What Makes You Beautiful'], 25: ['Story of My Life', 'Night Changes', 'Drag Me Down', 'Best Song Ever']})
vivian = {t: ed_default(by[t]) for t in by if first_letter(t) in 'VIAN'}
HOMETOWNS = {'Bradford': "Zayn's hometown, but they never played there :(", 'Doncaster': "Louis's hometown, but they never played there :(",
             'Mullingar': "Niall's hometown, but they never played there :(", 'Holmes Chapel': "Harry's hometown, but they never played there :("}
PRIVATE = ['Eleanor Calder', 'Danielle Peazer', 'Sophia Smith', 'Kate Cassidy', 'Amelia Woolley', 'Briana Jungwirth']
XF_TOUR = ['Matt Cardle', 'Rebecca Ferguson', 'Cher Lloyd', 'Mary Byrne', 'Wagner', 'Katie Waissel', 'Aiden Grimshaw', 'Paije Richardson', 'Treyc Cohen']
band_nope = {b: 'nice try!! someone NOT in the band' for b in BAND}
day1 = [
  songs_q(any_song, host='harry', prompt='name a One Direction song', why='is that a 1D song?? :('),
  free_q(cities, decoys=['Leeds', 'Rome', 'Moscow', 'Beijing', 'Seoul', 'Mumbai', 'Cairo', 'Athens', 'Istanbul', 'Prague', 'Warsaw', 'Budapest', 'Asunción',
                         'New Jersey', 'Lagos', 'Nairobi', 'Shanghai', 'Kuala Lumpur', 'Portland', 'Honolulu', *HOMETOWNS],
    nope={'Asunción': 'that show got cancelled :( (2014)', 'New Jersey': "that's a state!! (MetLife Stadium is in East Rutherford)",
          'Leeds': 'no Leeds show :( Sheffield was close tho', **HOMETOWNS},
    host='niall', prompt='name a city where 1D played a concert', why='no 1D concert there :('),
  free_q(collabs, decoys=['Robbie Williams', 'Ed Sheeran', 'Big Time Rush', 'Little Mix', 'Justin Bieber', 'Ariana Grande', 'Selena Gomez', 'Shawn Mendes', 'Blackpink', *BAND],
    nope={'Robbie Williams': 'they SANG with him on the X Factor final, but never released a song together!!',
          'Ed Sheeran': 'he WROTE songs for them, but never sang on one!!', 'Big Time Rush': 'they toured together, but no song!!',
          'Blackpink': 'close!! it was Jisoo, solo', **{b: "that's one of the boys!! who did they sing WITH?" for b in BAND}},
    host='louis', prompt='name a singer who has a song WITH one of the boys', why='no song with the boys (yet)!!'),
  free_q(writers, decoys=['Simon Cowell', 'Taylor Swift', *BAND],
    nope={'Simon Cowell': 'he signed them, but never wrote one!!', 'Taylor Swift': 'never wrote a 1D song!!', **band_nope},
    host='liam', prompt='name a songwriter (NOT in the band) who wrote a 1D song', why='not credited on a 1D song!!'),
  songs_q(tiered(vivian, {10: ['Night Changes'], 25: ['Infinity'], 40: ['I Want to Write You a Song', 'If I Could Fly', 'Never Enough']}),
          host='zayn', prompt='name a 1D song that starts with a letter in V·I·V·I·A·N', why='{first} isn\'t in VIVIAN!!'),
]
day2 = [
  free_q(countries, decoys=['Paraguay', 'Russia', 'China', 'India', 'South Korea', 'Poland', 'Greece', 'Turkey', 'Egypt', 'Nigeria', 'Israel', 'Iceland',
                            'Malaysia', 'Puerto Rico', 'Venezuela', 'Dubai'],
    nope={'Paraguay': 'that show got cancelled :( (2014)', 'Dubai': "that's the city!! which country is it in?"},
    host='niall', prompt='name a country where 1D played a concert', why='no 1D concert there :('),
  free_q(xfp, decoys=['One Direction', 'Olly Murs', 'Little Mix', 'Leona Lewis', 'JLS', 'Alexandra Burke', 'James Arthur', 'Gary Barlow', 'Tulisa', 'Caroline Flack', *BAND],
    nope={'One Direction': "that's them!! someone ELSE", 'Olly Murs': 'Olly was the year BEFORE (2009)!!', 'Little Mix': 'Little Mix won the year AFTER (2011)!!',
          'Leona Lewis': 'she won back in 2006!!', 'JLS': 'JLS were 2008!!', 'Alexandra Burke': 'she won in 2008!!', 'James Arthur': 'he won in 2012!!',
          'Gary Barlow': 'he judged from 2011!!', 'Tulisa': 'she judged from 2011!!', 'Caroline Flack': 'she hosted The Xtra Factor from 2011!!',
          **{b: "that's one of the boys!! someone ELSE" for b in BAND}},
    host='louis', prompt="name a judge, host or contestant from the boys' X Factor year (2010)", why='not on the 2010 series!!'),
  free_q(dated, decoys=PRIVATE,
    nope={n: 'true!! but only famous-in-their-own-right people count here' for n in PRIVATE},
    host='zayn', prompt='name a famous person one of the boys has dated', why='not a confirmed 1D relationship!!'),
  songs_q(merge_albums(['MM', 'FOUR'], {10: ['Story of My Life'], 25: ['Night Changes', 'Steal My Girl', 'Best Song Ever'],
                       40: ['Midnight Memories', 'You & I', 'Diana', '18', 'Fireproof', 'Where Do Broken Hearts Go'], 100: ['Illusion', 'Once in a Lifetime']}),
          host='liam', prompt='name a song from Midnight Memories or Four', why="that's on {album}!!"),
  solo_q([s for s in SOLO if s['artist'] == H], {10: ['As It Was'], 25: ['Watermelon Sugar', 'Sign of the Times'],
                 40: ['Adore You', 'Late Night Talking', 'Golden', 'Falling', 'Matilda', 'Lights Up', 'Aperture', 'American Girls',
                      'Music for a Sushi Restaurant', 'Kiwi', 'Sweet Creature', 'Satellite'],
                 100: ['To Be So Lonely', 'Sunflower, Vol. 6', 'Daydreaming', 'Season 2 Weight Loss', 'Paint by Numbers', 'Ready, Steady, Go!']},
         lambda s: 60 if s['single'] else 80, host='harry', prompt='name a Harry Styles solo song', why="that's {artist}, not Harry!!"),
]
wrote = {t: ed_default(by[t]) for t in WROTE}
tiered(wrote, {10: ['Story of My Life'], 25: ['Night Changes'], 40: ['Steal My Girl', 'Perfect', 'Diana', 'History', 'Olivia', 'Midnight Memories']})
q_wrote = songs_q(wrote, host='niall', prompt='name a 1D song one of the boys helped write', why='none of the boys have a writing credit on that one!!',
  nope={'Moments': 'Ed Sheeran wrote that one!!', 'Little Things': 'Ed Sheeran wrote that one!!', '18': 'Ed Sheeran wrote that one!!',
        'Over Again': 'Ed Sheeran wrote that one!!', 'I Want to Write You a Song': 'that was Ammar Malik... NOT Zayn Malik!!'})
for a in q_wrote['answers']: a['credit'] = f"written with {WROTE[a['a']]}"
day3 = [
  free_q(awards, decoys=['Grammy Awards', 'Grammys', 'Golden Globes', 'Oscars', 'Emmys', 'BET Awards', 'CMT Music Awards', 'Latin Grammys', *NOM_ONLY],
    nope={'Grammy Awards': 'never even nominated for a Grammy :(', 'Grammys': 'never even nominated for a Grammy :(',
          **{n: 'only nominated there :(' for n in NOM_ONLY}},
    host='louis', prompt='name an award show where 1D won something', why='no 1D win there :('),
  free_q(tour_acts, decoys=['Ed Sheeran', 'Taylor Swift', 'Justin Bieber', 'The Wanted', 'JLS', *XF_TOUR],
    nope={n: "the X Factor Live tour doesn't count, openers only!!" for n in XF_TOUR},
    host='liam', prompt='name an act that toured with 1D (opened for them, or they opened for)', why='never toured with 1D!!'),
  free_q(states, decoys=[s for s in ALL_STATES if s not in cities_in] + ['Washington, D.C.', 'Puerto Rico'],
    nope={'Kansas': 'Kansas City is actually in MISSOURI!!', 'Washington, D.C.': "DC isn't a state (yet)!!"},
    host='harry', prompt='name a US state where 1D played a concert', why='they never played there :('),
  q_wrote,
  solo_q([s for s in SOLO if s['album'] in DEBUTS], {10: ['Sign of the Times'], 25: ['Pillowtalk', 'Slow Hands', 'Strip That Down', 'This Town'],
                 40: ['Two of Us', 'Kiwi', 'Too Much to Ask', 'Walls', 'Kill My Mind', 'Sweet Creature', 'Like I Would', 'Wrong', 'Get Low']},
         lambda s: (60 if s['edition'] == 'standard' else 80 if s['edition'] == 'deluxe' else 100),
         host='zayn', prompt="name a song from one of the boys' FIRST solo albums", why="that's not on a first solo album!!"),
]
DAYS = [('2026-12-09', 'wed', day1), ('2026-12-10', 'thu', day2), ('2026-12-11', 'fri', day3)]
cat = {'source': 'English Wikipedia album, discography and tour pages, read 2026-12-08', 'songs': SONGS, 'solo': SOLO}
open(f'{OUT}/catalog.json', 'w').write(dump(cat) + '\n')
for n, (date, dow, qs) in enumerate(DAYS, 1):
    hosts = [q['host'] for q in qs]; assert sorted(hosts) == ['harry', 'liam', 'louis', 'niall', 'zayn'], hosts
    for q in qs:
        assert all(a['pts'] in (10, 25, 40, 60, 80, 100) for a in q['answers'])
        names = [a['a'] for a in q['answers']]
        dup = {x for x in names if names.count(x) > 1}
        assert not dup or q['pool'] == 'solo', dup
    open(f'{OUT}/{date}.json', 'w').write(dump({'quiz': n, 'date': date, 'questions': [tidy(q) for q in qs]}) + '\n')

open(f'{OUT}/index.json', 'w').write(json.dumps({'days': [d for d, _, _ in DAYS]}) + '\n')
T = [10, 25, 40, 60, 80, 100]
print(f'catalog: {len(SONGS)} 1D songs, {len(SOLO)} solo songs; {len(stops)} tour cities in {len(by_country)} countries; {len(cities_in)} US states\n')
for n, (date, dow, qs) in enumerate(DAYS, 1):
    print(f'== quiz #{n} · {dow} {date}')
    for q in qs:
        by_t = {}
        for a in q['answers']: by_t.setdefault(a['pts'], []).append(a['a'])
        counts = ' '.join(f'{p}:{len(by_t.get(p, []))}' for p in T)
        print(f"  {q['host']:5} | {q['prompt']}  [{len(q['answers'])} | {counts}]")
        print(f"        10: {', '.join(by_t.get(10, [])[:3]) or '-'} | 100: {', '.join(by_t.get(100, [])[:5]) or '-'}")
