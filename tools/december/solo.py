"""The boys' solo songs, extended for December (English Wikipedia album and discography pages, read 2026-12-11).

Line format inside an album block:  <fame> <title> [*] [@year] [~ aka; aka] [+ featured artist]
  fame = points when the question is "name any song by him"; * = released as a single;
  @year = released before the album (a lead single); + = sung with / featuring.
"""
import re

H, N, Z, L, T = 'Harry Styles', 'Niall Horan', 'Zayn', 'Liam Payne', 'Louis Tomlinson'

LINE = re.compile(r'^(\d+)\s+(.+?)(\s+\*)?(\s+@\d{4})?(\s+~\s+[^+]+?)?(\s+\+\s+.+)?$')


def album(artist, name, year, text, edition='standard'):
    out, ed = [], edition
    for raw in text.strip().splitlines():
        line = raw.strip()
        if not line:
            continue
        if line.startswith('#'):
            ed = line[1:].strip()
            continue
        m = LINE.match(line)
        assert m, raw
        fame, title, single, rel, aka, feat = m.groups()
        s = {'title': title.strip(), 'artist': artist, 'album': name, 'year': year, 'edition': ed,
             'single': 1 if single else 0, 'aka': [a.strip() for a in aka.strip()[1:].split(';')] if aka else []}
        if rel:
            s['released'] = int(rel.strip()[1:])
        if feat:
            s['feat'] = feat.strip()[1:].strip()
        out.append((int(fame), s))
    return out


NEW = []
NEW += album(N, 'Heartbreak Weather', 2020, '''
60 Heartbreak Weather
40 Black and White *
60 Dear Patience
80 Bend the Rules
80 Small Talk
40 Nice to Meet Ya * @2019
40 Put a Little Love on Me * @2019
80 Arms of a Stranger
80 Everywhere
80 Cross Your Mind
80 New Angel
60 No Judgement *
80 San Francisco
80 Still
# deluxe edition
100 Dress
100 Nothing
''')
NEW += album(N, 'The Show', 2023, '''
25 Heaven *
60 If You Leave Me
60 Meltdown *
60 Never Grow Up
60 The Show
60 You Could Start a Cult
80 Save My Life
80 On a Night Like Tonight
80 Science
80 Must Be Love
''')
NEW += album(N, 'Dinner Party', 2026, '''
80 Tastes So Good
60 Dinner Party *
80 Monochromatic
80 She Gets It from Her Mother
80 Better Man
60 Little More Time *
80 Flowers
80 Boys Are Fun
80 Fighting over Nothing
80 Pretty
80 Die If I Don't
60 End of an Era *
# bonus track
100 Mia
100 Loneliest Girl in the World
''')
NEW += album(N, 'single', 2018, '''
80 Finally Free
''')
NEW += album(N, 'single', 2021, '''
60 Our Song * + Anne-Marie
''')
NEW += album(N, 'single', 2019, '''
80 What a Time * + Julia Michaels (her song!)
''')
NEW += album(N, 'single', 2020, '''
80 Moral of the Story * + Ashe (her song!)
''')

NEW += album(T, 'Faith in the Future', 2022, '''
80 The Greatest
60 Written All Over Your Face
40 Bigger Than Me *
80 Lucky Again
60 Face the Music
80 Chicago
80 Common People
60 Out of My System *
80 Angels Fly
80 Saturdays
60 Silver Tongues *
80 She Is Beauty We Are World Class
80 All This Time
80 That's the Way Love Goes
# deluxe edition
100 Headline
100 Holding On to Heartache
100 Paradise
100 Change
100 High in California
''')
NEW += album(T, 'How Did I Get Here?', 2026, '''
40 Lemonade * @2025
80 On Fire
80 Sunflowers
80 Lazy
60 Palaces * @2025
80 Last Night
80 Broken Bones
80 Dark to Light
60 Imposter *
80 Sanity
80 Jump the Gun
80 Lucid
''')
NEW += album(T, 'single', 2017, '''
40 Back to You * + Bebe Rexha and Digital Farm Animals
80 Just Like You
''')

NEW += album(Z, 'Icarus Falls', 2018, '''
40 Let Me *
80 Natural
80 Back to Life
80 Common
80 Imprint
80 Stand Still
80 Tonight
80 Flight of the Stars
80 If I Got You
80 Talk to Me
80 There You Are
80 I Don't Mind
100 Icarus Interlude
80 Good Guy
80 You Wish You Knew
60 Sour Diesel *
80 Satisfaction
80 Scripted
60 Entertainer *
80 All That
80 Good Years
80 Fresh Air
80 Rainberry
80 Insomnia
60 No Candle No Light * + Nicki Minaj
80 Fingers *
60 Too Much * + Timbaland
# Japan edition
25 Dusk Till Dawn * @2017 + Sia
40 Still Got Time * @2017 + PartyNextDoor
''')
NEW += album(Z, 'Nobody Is Listening', 2021, '''
80 Calamity
60 Better * @2020
80 Outside
60 Vibez *
80 When Love's Around + Syd
80 Connexion ~ connection
80 Sweat
80 Unfuckwitable
80 Windowsill + Devlin
80 Tightrope
80 River Road
''')
NEW += album(Z, 'Room Under the Stairs', 2024, '''
80 Dreamin ~ dreaming
60 What I Am *
80 Grateful
60 Alienated *
80 My Woman
80 How It Feels
60 Stardust *
80 Gates of Hell
80 Birds on a Cloud
80 Concrete Kisses
80 False Starts
80 The Time
80 Something in the Water
80 Shoot at Will
80 Fuchsia Sea
''')
NEW += album(Z, 'Konnakol', 2026, '''
80 Nusrat
80 Betting Folk
80 Used to the Blues
60 Sideways *
80 5th Element ~ fifth element
80 Prayers
80 Side Effects
80 Met Tonight
80 Fatal
80 Take Turns
80 Blooming
80 Like I Have You
80 Loving the Way I Do
80 Breathe
60 Die for Me *
''')
NEW += album(Z, 'single', 2016, '''
25 I Don't Wanna Live Forever * + Taylor Swift ~ i dont want to live forever; idwlf
80 Cruel * + Snakehips (their song!)
100 Freedun * + M.I.A. (her song!)
''')
NEW += album(Z, 'single', 2019, '''
40 A Whole New World * + Zhavia Ward
80 Rumors * + Sabrina Claudio (her song!)
80 Flames * + R3hab and Jungleboi
''')
NEW += album(Z, 'single', 2021, '''
80 To Begin Again * + Ingrid Michaelson
''')
NEW += album(Z, 'single', 2022, '''
80 Angel * + Jimi Hendrix
''')
NEW += album(Z, 'single', 2023, '''
80 Love Like This *
''')
NEW += album(Z, 'single', 2025, '''
60 Eyes Closed * + Jisoo
''')

NEW += album(L, 'First Time', 2018, '''
60 First Time * + French Montana
100 Home with You
100 Depend On It
100 Slow
''')
NEW += album(L, 'single', 2020, '''
60 Naughty List * + Dixie D'Amelio
80 Midnight * + Alesso (his song!)
''')
NEW += album(L, 'single', 2021, '''
80 Sunshine *
''')
NEW += album(L, 'single', 2024, '''
60 Teardrops *
''')
NEW += album(L, 'single', 2019, '''
100 Let It Snow, Let It Snow, Let It Snow ~ let it snow
''')

# changes to songs already in the catalog: (title, artist) → fields
FIX = {
    ('This Town', N): {'released': 2016},
    ('Seeing Blind', N): {'feat': 'Maren Morris'},
    ('Wrong', Z): {'feat': 'Kehlani'},
    ('Strip That Down', L): {'released': 2017, 'feat': 'Quavo'},
    ('Get Low', L): {'released': 2017, 'feat': 'Zedd'},
    ('Bedroom Floor', L): {'released': 2017},
    ('Familiar', L): {'released': 2018, 'feat': 'J Balvin'},
    ('For You', L): {'released': 2018, 'feat': 'Rita Ora'},
    ('Polaroid', L): {'released': 2018, 'feat': 'Jonas Blue and Lennon Stella', 'single': 1},
    ('Stack It Up', L): {'feat': 'A Boogie wit da Hoodie'},
    ('Live Forever', L): {'feat': 'Cheat Codes'},
    ('Just Hold On', T): {'released': 2016, 'feat': 'Steve Aoki', 'single': 1},
    ('Miss You', T): {'released': 2017, 'single': 1},
    ('Two of Us', T): {'released': 2019},
    ('Kill My Mind', T): {'released': 2019},
    ('We Made It', T): {'released': 2019},
}


def extend(cat, fame_from_days):
    """add the new songs to cat['solo'] (once), fix the old ones, and return {(title, artist): fame}"""
    fame = {}
    for s in cat['solo']:
        s['single'] = 1 if s.get('single') else 0
        s.update(FIX.get((s['title'], s['artist']), {}))
        s.pop('fame', None)
    have = {(s['title'], s['artist']) for s in cat['solo']}
    for f, s in NEW:
        key = (s['title'], s['artist'])
        fame[key] = f
        if key not in have:
            cat['solo'].append(s)
            have.add(key)
    for (t, a), p in fame_from_days.items():
        fame.setdefault((t, a), p)
    for s in cat['solo']:
        fame.setdefault((s['title'], s['artist']), 80)
    return fame
