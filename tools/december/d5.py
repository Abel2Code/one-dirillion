"""Quizzes #20–#23: Mon 12/28 – Thu 12/31 (the finale!!)."""
import ast, os, re
from collections import defaultdict
from lib import own, songs_q, solo_q, solo_by
import lib


def xf_songs():
    """the X Factor song list from the original level generator (tools/make_levels.py)"""
    src = open(os.path.join(lib.ROOT, 'tools', 'make_levels.py'), encoding='utf-8').read()
    for node in ast.parse(src).body:
        if isinstance(node, ast.Assign) and getattr(node.targets[0], 'id', None) == 'XF':
            return ast.literal_eval(node.value)
    raise KeyError('XF')


EUROPE = {'England', 'Scotland', 'Wales', 'Northern Ireland', 'Ireland', 'Germany', 'Spain', 'Denmark', 'France', 'Italy',
          'Belgium', 'Switzerland', 'Norway', 'Sweden', 'Portugal', 'Netherlands', 'Finland', 'Austria'}


def euro_cities():
    q = lib.load('2026-12-09.json')['questions'][1]
    out = []
    for a in q['answers']:
        c = a.get('credit', '')
        country = c.split(' · ')[0]
        if country in EUROPE or a['a'] == 'Wolverhampton':
            b = dict(a)
            if a['a'] == 'London':
                b['pts'] = 10        # the obvious one in Europe
            out.append(b)
    return out


def word_answers(titles, fame=None, credit_fmt='“{}”'):
    seen, shown = defaultdict(list), {}
    for t in titles:
        for w in re.findall(r"[A-Za-z0-9][A-Za-z0-9'.!?$]*", t.replace('(', ' ').replace(')', ' ')):
            w = w.rstrip('.,!?')
            k = w.lower().replace("'", '')
            if not k:
                continue
            if t not in seen[k]:
                seen[k].append(t)
            shown.setdefault(k, w[0].upper() + w[1:])
    ans = []
    for k, ts in seen.items():
        n = len(ts)
        p = 10 if n >= 6 else 25 if n >= 3 else 40 if n >= 2 else max(40, min(fame.get(t, 60) for t in ts) if fame else 60)
        if k in {'a', 'i', 'the', 'my', 'me', 'to', 'of', 'in', 'on', 'be', 'and', 'you', 'it', 'is'}:
            p = 10
        c = ', '.join(credit_fmt.format(t) for t in ts[:3]) + (f' +{n - 3} more' if n > 3 else '')
        ans.append({'a': shown[k], 'pts': p, 'credit': c})
    return ans


def days():
    D = {}
    AM = [s['title'] for s in lib.CAT['songs'] if s['album'] == 'Made in the A.M.']
    Y22 = [s for s in lib.CAT['solo'] if (s.get('released') or s['year']) >= 2022]
    D['2026-12-28'] = [
        songs_q('liam', 'name a song from Made in the A.M.', "that's on {album}!!", AM,
                top={'Drag Me Down': 10, 'Perfect': 25, 'History': 25, 'Infinity': 40, 'Olivia': 40, 'Love You Goodbye': 40,
                     'If I Could Fly': 40, 'End of the Day': 40, 'Hey Angel': 40, 'Long Way Down': 40, 'What a Feeling': 40}),
        solo_q('niall', 'name a solo song from 2022 or later (any of the boys)', 'that came out in {year}!!', Y22,
               top={'As It Was': 10, 'Late Night Talking': 25, 'Heaven': 25, 'Music for a Sushi Restaurant': 40, 'Satellite': 40,
                    'Matilda': 40, 'Aperture': 40, 'Meltdown': 40, 'The Show': 40, 'Bigger Than Me': 40, 'Love of My Life': 40,
                    'Daylight': 40, 'Grapejuice': 40, 'Cinema': 40, 'Boyfriends': 40, 'Little Freak': 40, 'Keep Driving': 40,
                    'Daydreaming': 40},
               nope={'Golden': 'so close!! 2019', 'Watermelon Sugar': 'so close!! 2019', 'Adore You': 'so close!! 2019',
                     'Pillowtalk': 'way back in 2016!!', 'Slow Hands': 'way back in 2017!!', 'Walls': 'so close!! 2020'}),
        own('harry', 'name a famous Olivia', 'hmm... not a famous Olivia we know!!', '''
10 Olivia Rodrigo ~ olivia rodrigo | "drivers license"!!
25 Olivia Wilde | directed Harry in Don't Worry Darling (and dated him!!)
25 Olivia Newton-John ~ olivia newton john; onj | Grease!!
25 Olivia Colman | The Crown
40 Olivia Benson | Law & Order: SVU
40 Olivia Munn
40 Olivia Culpo | Miss Universe 2012
40 Olivia Dean | "Man I Need"
40 Olivia Dunne ~ livvy dunne | gymnast
60 Olivia Pope | Scandal
60 Olivia Holt
60 Olivia Palermo
60 Olivia de Havilland | Gone with the Wind
60 Olivia Cooke | House of the Dragon
60 Olivia Hussey | Romeo and Juliet (1968)
60 Olivia Attwood | Love Island
60 Olivia the pig ~ olivia the pig | the picture books!!
80 Olivia Jade
80 Olivia Thirlby
80 Olivia Williams
80 Olivia Buckland ~ olivia bowen | Love Island
100 Olivia Hye | LOONA
100 Olivia Sanabia
100 Olivia Ponton
''', dict='people', nope={'Olivia': "that's a 1D song!! ♥ (we need a famous person tho)", 'Octavia Spencer': "that's OCTAVIA!!",
                          'Olive Oyl': "OLIVE!! so close"}),
        own('zayn', 'name a member of the Jonas Brothers, Big Time Rush or the Backstreet Boys', 'not in any of those bands!!', '''
10 Nick Jonas | Jonas Brothers
25 Joe Jonas | Jonas Brothers
25 Nick Carter | Backstreet Boys
40 Kevin Jonas | Jonas Brothers
40 Brian Littrell | Backstreet Boys
40 AJ McLean ~ a.j. mclean; aj | Backstreet Boys
40 Howie Dorough ~ howie d; howie | Backstreet Boys
40 Kevin Richardson | Backstreet Boys
60 Kendall Schmidt | Big Time Rush (1D opened for them in 2012!!)
60 James Maslow | Big Time Rush
60 Carlos PenaVega ~ carlos pena; carlos penavega; carlos | Big Time Rush
60 Logan Henderson | Big Time Rush
''', dict='people', nope={'Frankie Jonas': 'the BONUS Jonas!! not in the band', 'Kevin': 'which Kevin?? (Jonas or Richardson!)',
                          'Nick': 'which Nick?? (Jonas or Carter!)', 'Justin Timberlake': "NSYNC!!", 'Aaron Carter': "Nick's brother!! not a BSB"}),
        own('louis', 'name a country Harry played on Love On Tour', 'no Love On Tour show there!!', '''
10 United States ~ usa; us; america; united states of america | 42 shows in 2021 alone!!
25 United Kingdom ~ uk; britain; great britain
25 Mexico
40 England
40 Canada
40 Ireland | including Slane Castle!!
40 Australia
40 Brazil
40 Japan
40 Germany
40 France
40 Italy
40 Spain
40 Netherlands ~ holland | 5 nights in Amsterdam
40 Scotland
40 Argentina
40 Colombia
40 South Korea ~ korea
60 Wales
60 Peru
60 Chile
60 Sweden
60 Norway
60 Belgium
60 Portugal
60 Austria
60 Poland
60 Hungary
60 Czech Republic ~ czechia
60 Denmark
60 New Zealand
60 Singapore
60 Thailand
60 Philippines
''', dict='countries', nope={'Russia': 'that show got cancelled :(', 'Switzerland': 'no Love On Tour stop there!!',
                             'India': 'not on Love On Tour!!', 'South Africa': 'not on Love On Tour!!'}),
    ]

    HARRY_TITLES = [s['title'] for s in solo_by('Harry Styles')]
    D['2026-12-29'] = [
        own('liam', 'name a song 1D sang on The X Factor', "they didn't sing that on the show!!",
            [dict({'a': t, 'pts': p, 'credit': c}, **({'aka': aka} if aka else {})) for t, p, aka, c in xf_songs()],
            dict='songs', dictLine="good song, but 1D didn't sing it on The X Factor!!"),
        own('louis', 'name an Oasis song (Louis\'s favourite band!!)', 'hmm... is that an Oasis song??', OASIS, dict='songs',
            dictLine="that's {by}, not Oasis!!",
            nope={'Wall of Glass': "that's Liam Gallagher SOLO!!", "For What It's Worth": "that's Liam Gallagher SOLO!!",
                  'Dead in the Water': "that's Noel SOLO!!", 'AKA... What a Life!': "that's Noel SOLO!!",
                  'Bitter Sweet Symphony': "that's The Verve!! (classic mix-up)", 'Parklife': "that's Blur!! (the RIVALS lol)",
                  'Song 2': "that's Blur!! (the RIVALS lol)", 'Common People': "that's Pulp!! (Louis covered it tho)"}),
        own('harry', 'name a word in a Harry Styles solo song title', 'not in any Harry song title!!', word_answers(HARRY_TITLES, {s['title']: lib.FAME.get((s['title'], 'Harry Styles'), 60) for s in solo_by('Harry Styles')}),
            nope={'Pillowtalk': "that's Zayn!!", 'Fireproof': "that's 1D!!", 'Story': "that's 1D (Story of My Life)!!"}),
        own('niall', 'name a European city where 1D played a concert', 'no 1D show there!! (or not in Europe)', euro_cities(),
            dict='cities', nope={'Mullingar': "Niall's hometown, but no 1D show there :(", 'Holmes Chapel': "Harry's village, no show!!",
                                 'Doncaster': "Louis's hometown, no 1D show!!", 'Bradford': "Zayn's hometown, no 1D show!!"}),
        own('zayn', 'name a famous Simon (first OR last name!)', 'hmm... not a famous Simon we know!!', '''
10 Simon Cowell ~ cowell | he put 1D together!!
25 Simon Pegg
25 Paul Simon | Simon & Garfunkel
40 Carly Simon | "You're So Vain"
40 Simon Le Bon | Duran Duran
40 Simon Helberg | The Big Bang Theory
40 Simon Basset ~ the duke; simon bassett | Bridgerton!!
40 Simon Spier | Love, Simon
40 Simon Says ~ simon says | the game!! we'll allow it
60 Simon Amstell
60 Simon Bird | The Inbetweeners
60 Simon Baker | The Mentalist
60 Simon Rex
60 Simon Fuller | Pop Idol (and the Spice Girls' manager!!)
60 Simon Minter ~ miniminter | the Sidemen
60 Simon Mayo
60 Simon Sinek | "start with why"
60 Simon Webbe | Blue
60 Simón Bolívar ~ simon bolivar
60 Simon Seville | Alvin and the Chipmunks (the smart one)
60 Neil Simon | playwright
80 Simon Schama
80 Simon Rattle
80 Simon Callow
80 Simon Reeve
80 Simon Armitage | Poet Laureate
80 Simon Peter ~ saint peter | the apostle
80 Simon Gallup | The Cure
80 Simon Harris | Ireland's Taoiseach!!
80 Simon Gregson | Coronation Street
80 Simon Lewis | Shadowhunters
80 Simon Brodkin | the prankster
100 Simon Templar | The Saint
100 Simon Belmont | Castlevania
100 Simon Snow | Carry On
100 Simon Coveney
100 Simon Kinberg
''', dict='people', nope={'Simone Biles': 'SimonE!! so close', 'Nina Simone': 'SimonE!! so close', 'Simon': 'first AND last name pls!!'}),
    ]

    HH = [s for s in lib.CAT['solo'] if s['album'] == "Harry's House"]
    D['2026-12-30'] = [
        solo_q('harry', "name a song from Harry's House", "that's not on Harry's House!!", HH,
               top={'As It Was': 10, 'Late Night Talking': 25, 'Music for a Sushi Restaurant': 25, 'Matilda': 40, 'Satellite': 40,
                    'Grapejuice': 40, 'Daylight': 40, 'Cinema': 40, 'Boyfriends': 40, 'Little Freak': 60, 'Keep Driving': 60,
                    'Daydreaming': 60, 'Love of My Life': 60},
               nope={'Watermelon Sugar': "that's Fine Line!!", 'Golden': "that's Fine Line!!", 'Adore You': "that's Fine Line!!",
                     'Sign of the Times': "that's his first album!!"}),
        own('niall', 'name a Fleetwood Mac song', 'hmm... is that Fleetwood Mac??', FLEETWOOD, dict='songs',
            dictLine="that's {by}, not Fleetwood Mac!!",
            nope={'Edge of Seventeen': "that's Stevie Nicks SOLO!!", 'Stand Back': "that's Stevie Nicks SOLO!!",
                  'Leather and Lace': "that's Stevie Nicks SOLO!!", "Stop Draggin' My Heart Around": "that's Stevie Nicks SOLO!!",
                  'Go Insane': "that's Lindsey Buckingham SOLO!!", 'Hotel California': "that's the Eagles!!"}),
        own('louis', 'name a word that rhymes with "Styles"', "doesn't rhyme with Styles!!", '''
10 Smiles ~ smile
25 Miles ~ mile
25 Files ~ file
25 Tiles ~ tile
25 Piles ~ pile
40 Aisles ~ aisle
40 Isles ~ isle | the British Isles!!
40 Dials ~ dial
40 Trials ~ trial
40 Profiles ~ profile
40 Crocodiles ~ crocodile
40 Whiles ~ while; awhile
60 Vials ~ vial
60 Wiles ~ wile
60 Denials ~ denial
60 Exiles ~ exile
60 Reptiles ~ reptile
60 Missiles ~ missile | American pronunciation!!
60 Compiles ~ compile
60 Giles | as in Giles from Buffy
60 Biles | as in Simone!!
60 Nile's ~ niles; nile | lol
80 Juveniles ~ juvenile
80 Turnstiles ~ turnstile
80 Stockpiles ~ stockpile
80 Textiles ~ textile
80 Mobiles ~ mobile | British pronunciation!!
80 Domiciles ~ domicile
80 Rank and files ~ rank and file
100 Defiles ~ defile
100 Beguiles ~ beguile
100 Reconciles ~ reconcile
100 Rials ~ rial
100 Senile ~ seniles
''', nope={'Styles': 'lol, a different word pls!!', 'Harry': 'cute, but no!!', 'Style': "that's Taylor's song lol (no S!!)"}),
        own('liam', 'name a Harry Potter character', 'not in Harry Potter!!', POTTER, dict='people',
            nope={'Harry Styles': 'WRONG HARRY lol ♥', 'Gandalf': "that's Lord of the Rings!!", 'Frodo': "that's Lord of the Rings!!",
                  'Edward Cullen': "that's Twilight!! (same actor as Cedric tho)", 'Daniel Radcliffe': 'the ACTOR!! character pls',
                  'Emma Watson': 'the ACTOR!! character pls', 'Rupert Grint': 'the ACTOR!! character pls'}),
        own('zayn', 'name someone Taylor Swift has dated', "not one of Taylor's exes (that we know of)!!", '''
10 Harry Styles ~ harry | HARRY!! (2012–13) "Style", anyone?
25 Travis Kelce | engaged!! (2025)
25 Joe Alwyn | 2016–2023
25 Calvin Harris | 2015–16
25 Tom Hiddleston | 2016
25 Jake Gyllenhaal | 2010 ("All Too Well")
40 Taylor Lautner | 2009
40 John Mayer | 2009–10
40 Joe Jonas | 2008
40 Matty Healy | 2023 (briefly)
60 Conor Kennedy | 2012
''', dict='people', nope={'Ed Sheeran': 'just friends!!', 'Selena Gomez': 'BFF!!', 'Karlie Kloss': 'just friends!!',
                          'Kanye West': 'LOL no', 'Zac Efron': 'just rumours!!', 'Niall Horan': 'just rumours lol',
                          'Louis Tomlinson': 'lol no', 'Lucas Till': 'never confirmed!!', 'Cory Monteith': 'never confirmed!!'}),
    ]

    ALL1D = [s['title'] for s in lib.CAT['songs']]
    ONEDIR = [s['title'] for s in lib.CAT['songs'] if s['title'][0].upper() in 'ONEDIRL']
    D['2026-12-31'] = [
        solo_q('harry', 'FINALE!! name ANY song by 1D or any of the boys', "hmm... not a song by 1D or the boys!!",
               lib.CAT['solo'], pool='all', extra_1d=ALL1D,
               top={'As It Was': 10, 'Watermelon Sugar': 25, 'Sign of the Times': 25, 'Pillowtalk': 25, 'Slow Hands': 40,
                    'Strip That Down': 40, 'Dusk Till Dawn': 40},
               top1d={'What Makes You Beautiful': 10, 'Story of My Life': 25, 'Night Changes': 25, 'Drag Me Down': 25,
                      'Best Song Ever': 25, 'Little Things': 25, 'One Thing': 25, 'Steal My Girl': 25, 'Perfect': 40,
                      'Live While We\'re Young': 40, 'Kiss You': 40}),
        songs_q('niall', 'name a 1D song that starts with a letter in O·N·E·D·I·R·I·L·L·I·O·N', "{first} isn't in ONEDIRILLION!!",
                ONEDIR,
                top={'One Thing': 10, 'Night Changes': 25, 'Little Things': 25, 'Drag Me Down': 25, 'Diana': 40, 'Infinity': 40,
                     'Olivia': 40, 'No Control': 40, 'Ready to Run': 40, 'Right Now': 40, 'End of the Day': 40, 'I Wish': 40}),
        own('louis', 'name an album by 1D or any of the boys solo', 'not one of their albums!!', '''
10 Up All Night | One Direction (2011)
25 Take Me Home | One Direction (2012)
25 Midnight Memories | One Direction (2013)
25 Four | One Direction (2014)
25 Made in the A.M. ~ made in the am | One Direction (2015)
25 Fine Line | Harry (2019)
25 Harry's House ~ harrys house | Harry (2022)
40 Harry Styles | Harry's first album (2017)
40 Flicker | Niall (2017)
40 Heartbreak Weather | Niall (2020)
40 Mind of Mine | Zayn (2016)
40 Walls | Louis (2020)
40 LP1 | Liam (2019)
60 Kiss All the Time. Disco, Occasionally. ~ kiss all the time; kiss all the time disco occasionally | Harry (2026)
60 The Show | Niall (2023)
60 Faith in the Future | Louis (2022)
60 Icarus Falls | Zayn (2018)
60 Nobody Is Listening | Zayn (2021)
80 Room Under the Stairs | Zayn (2024)
80 Dinner Party | Niall (2026)
80 How Did I Get Here? ~ how did i get here | Louis (2026)
80 Konnakol | Zayn (2026)
100 First Time | Liam's EP (2018)
''', nope={'Pillowtalk': "a song, not an album!!", 'Night Changes': 'a song, not an album!!', 'As It Was': 'a song, not an album!!',
           'This Is Us': 'a MOVIE (and a soundtrack lol)... albums pls!!', 'Live': "Louis's live album! we said studio albums ♥"}),
        own('liam', 'name a tour by 1D or any of the boys solo', "that's not one of their tours!!", '''
10 Love On Tour | Harry (2021–23)
25 Where We Are Tour ~ where we are | One Direction (2014), stadiums!!
25 On the Road Again Tour ~ on the road again; otra | One Direction (2015)
25 Take Me Home Tour ~ take me home tour | One Direction (2013)
25 Up All Night Tour ~ up all night tour | One Direction (2011–12)
40 Harry Styles: Live on Tour ~ harry styles live on tour; live on tour | Harry (2017–18)
40 Flicker World Tour ~ flicker tour | Niall (2018)
40 The Show: Live on Tour ~ the show live on tour; the show tour | Niall (2024)
40 Faith in the Future World Tour ~ faith in the future tour | Louis (2023–24)
40 Louis Tomlinson World Tour | Louis (2020–22)
60 Dinner Party: Live on Tour ~ dinner party tour; dinner party live on tour | Niall (2026–27)
60 Flicker Sessions | Niall (2017)
60 The X Factor Live Tour ~ x factor tour; x factor live tour | 2011, with the other finalists
60 Stairway to the Sky Tour ~ stairway to the sky | Zayn (2024)
80 How Did We Get Here? World Tour ~ how did we get here tour; how did i get here tour | Louis (2026)
80 Nice to Meet Ya Tour ~ nice to meet ya | Niall (2020), sadly cancelled :(
100 Better with U Tour ~ better with u | 1D OPENED for Big Time Rush (2012)!!
100 Away from Home Festival ~ away from home | Louis's own festival (2019)
''', nope={'Eras Tour': "that's Taylor!!", 'The Eras Tour': "that's Taylor!!"}),
        own('zayn', 'name a pop star known by just ONE name (Zayn counts!!)', 'hmm... not a one-name pop star we know!!', ONENAME,
            dict='people', nope={'Harry': 'he has a last name lol!!', 'Niall': 'he has a last name lol!!',
                                 'Louis': 'he has a last name lol!!', 'Liam': 'he has a last name lol!!',
                                 'Taylor Swift': 'two names!!', 'Lady Gaga': 'two words!! (Gaga alone? we\'ll allow it)'}),
    ]
    return D


OASIS = '''
10 Wonderwall
25 Don't Look Back in Anger ~ dont look back in anger
25 Champagne Supernova
25 Live Forever | also the name of a LIAM song!!
40 Stop Crying Your Heart Out
40 Supersonic
40 Some Might Say
40 Whatever
40 Cigarettes & Alcohol ~ cigarettes and alcohol
40 Rock 'n' Roll Star ~ rock n roll star; rock and roll star
40 Roll with It
40 Morning Glory
40 Half the World Away | The Royle Family theme!!
40 Stand by Me
40 Little by Little
40 The Masterplan ~ masterplan
40 Slide Away
40 Acquiesce
40 D'You Know What I Mean? ~ do you know what i mean; dyou know what i mean
60 Talk Tonight
60 Shakermaker
60 All Around the World
60 Go Let It Out
60 Who Feels Love?
60 Sunday Morning Call
60 The Hindu Times
60 Songbird
60 Lyla
60 The Importance of Being Idle
60 Let There Be Love
60 Falling Down
60 The Shock of the Lightning
60 I'm Outta Time ~ im outta time
60 She's Electric ~ shes electric
80 Married with Children
80 Columbia
80 Up in the Sky
80 Digsy's Dinner ~ digsys dinner
80 Bring It On Down
80 Hey Now!
80 Cast No Shadow
80 Hello
80 Magic Pie
80 Be Here Now
80 My Big Mouth
80 Fade In-Out
80 Don't Go Away
80 Gas Panic!
80 Where Did It All Go Wrong?
80 Force of Nature
80 Turn Up the Sun
80 Mucky Fingers
80 Fade Away
80 Listen Up
80 Rockin' Chair ~ rocking chair
80 I Am the Walrus | their Beatles cover!!
80 Stay Young
100 Little James | the first song Liam wrote!!
100 It's Gettin' Better (Man!!) ~ its gettin better man
100 Born on a Different Cloud
100 The Meaning of Soul
100 Part of the Queue
100 Keep the Dream Alive
100 Waiting for the Rapture
100 Bag It Up
100 To Be Where There's Life
100 Ain't Got Nothin'
100 (Get Off Your) High Horse Lady ~ high horse lady
100 Soldier On
100 Underneath the Sky
100 Round Are Way
100 The Swamp Song
100 Headshrinker
100 It's Good (To Be Free) ~ its good to be free
100 Step Out
100 Going Nowhere
100 (I Got) The Fever ~ the fever
100 Take Me Away
100 D'Yer Wanna Be a Spaceman? ~ dyer wanna be a spaceman
100 Cloudburst
'''

FLEETWOOD = '''
10 Dreams
25 Go Your Own Way
25 The Chain
25 Landslide
25 Rhiannon
40 Everywhere
40 Little Lies
40 Don't Stop ~ dont stop
40 Gypsy
40 Sara
40 Tusk
40 Songbird
40 Seven Wonders
40 Never Going Back Again
40 Hold Me
40 Say You Love Me
40 You Make Loving Fun
40 Silver Springs
40 Gold Dust Woman
60 Big Love
60 Albatross
60 Oh Well
60 Black Magic Woman | Peter Green wrote it before Santana!!
60 Man of the World
60 Need Your Love So Bad
60 Over My Head
60 Second Hand News
60 I Don't Want to Know ~ i dont want to know
60 Think About Me
60 Hypnotized
60 Monday Morning
60 Storms
60 Tango in the Night
80 Family Man
80 Isn't It Midnight ~ isnt it midnight
80 As Long as You Follow
80 Save Me
80 Say You Will
80 Warm Ways
80 Sentimental Lady
80 Sisters of the Moon
80 Brown Eyes
80 Over & Over ~ over and over
80 Oh Diane
80 Mystified
80 Caroline
80 Paper Doll
80 Rattlesnake Shake
80 The Green Manalishi (With the Two Prong Crown) ~ the green manalishi; green manalishi
80 Bare Trees
100 Peacekeeper
100 That's All for Everyone
100 The Ledge
100 Walk a Thin Line
100 Beautiful Child
100 Never Forget
100 Straight Back
100 Eyes of the World
100 Can't Go Back
100 Book of Love
100 Wish You Were Here
100 Welcome to the Room...Sara ~ welcome to the room sara
100 When I See You Again
100 You and I, Part II ~ you and i part ii; you and i part 2
100 Love Shines
'''

POTTER = '''
10 Harry Potter ~ harry | lol, HARRY!!
25 Hermione Granger ~ hermione
25 Ron Weasley ~ ron
25 Albus Dumbledore ~ dumbledore
25 Lord Voldemort ~ voldemort; tom riddle; he who must not be named; you know who
25 Severus Snape ~ snape
25 Rubeus Hagrid ~ hagrid
25 Draco Malfoy ~ draco; malfoy
40 Sirius Black ~ sirius
40 Dobby
40 Neville Longbottom ~ neville
40 Luna Lovegood ~ luna
40 Ginny Weasley ~ ginny
40 Fred Weasley ~ fred
40 George Weasley ~ george
40 Bellatrix Lestrange ~ bellatrix
40 Minerva McGonagall ~ mcgonagall; professor mcgonagall
40 Remus Lupin ~ lupin
40 Dolores Umbridge ~ umbridge
40 Cedric Diggory ~ cedric | played by Robert Pattinson!!
40 Hedwig
60 Lucius Malfoy ~ lucius
60 Cho Chang
60 Peter Pettigrew ~ wormtail; pettigrew
60 Mad-Eye Moody ~ mad eye moody; alastor moody
60 Nymphadora Tonks ~ tonks
60 Molly Weasley
60 Arthur Weasley
60 Percy Weasley
60 Lily Potter
60 James Potter
60 Petunia Dursley ~ aunt petunia
60 Vernon Dursley ~ uncle vernon
60 Dudley Dursley ~ dudley
60 Gilderoy Lockhart ~ lockhart
60 Quirinus Quirrell ~ quirrell; professor quirrell
60 Argus Filch ~ filch
60 Fawkes
60 Buckbeak
60 Scabbers
60 Nagini
60 Kreacher
60 Moaning Myrtle ~ myrtle
60 Nearly Headless Nick
60 Horace Slughorn ~ slughorn
60 Sybill Trelawney ~ trelawney
60 Filius Flitwick ~ flitwick
60 Viktor Krum ~ krum
60 Fleur Delacour ~ fleur
60 Gellert Grindelwald ~ grindelwald
60 Newt Scamander ~ newt
60 Rita Skeeter
60 Lavender Brown
60 Seamus Finnigan ~ seamus | Irish!! (very Niall)
60 Dean Thomas
60 Oliver Wood
60 Vincent Crabbe ~ crabbe
60 Gregory Goyle ~ goyle
60 Garrick Ollivander ~ ollivander; mr ollivander
80 Bill Weasley
80 Charlie Weasley
80 Mrs Norris ~ mrs. norris
80 Crookshanks
80 Winky
80 Peeves
80 Pomona Sprout ~ professor sprout
80 Madam Hooch
80 Madam Pomfrey
80 Aberforth Dumbledore ~ aberforth
80 Kingsley Shacklebolt ~ kingsley
80 Cornelius Fudge ~ fudge
80 Lee Jordan
80 Pansy Parkinson
80 Narcissa Malfoy
80 Scorpius Malfoy
80 Albus Severus Potter
80 Teddy Lupin
80 Griphook
80 Fluffy
80 Aragog
80 Norbert
80 Firenze
80 Grawp
80 Barty Crouch
80 Madame Maxime
80 Colin Creevey
100 Bathilda Bagshot
100 Xenophilius Lovegood
100 Mundungus Fletcher
100 Igor Karkaroff
100 Gregorovitch
100 Hokey
100 Bane
100 Errol
100 Pigwidgeon ~ pig
100 Dennis Creevey
100 Ernie Macmillan
100 Hannah Abbott
100 Romilda Vane
100 Marcus Flint
100 Cormac McLaggen
'''

ONENAME = '''
10 Rihanna
25 Zayn | ZAYN!! ♥
25 Adele
25 Beyoncé ~ beyonce
25 Madonna
25 Shakira
25 Cher
25 Prince
25 Drake
25 Usher
40 Sia
40 Lizzo
40 Lorde
40 Rosalía ~ rosalia
40 Halsey
40 Seal
40 Sting
40 Björk ~ bjork
40 Pink ~ p!nk
40 Aaliyah
40 Kesha ~ ke$ha
40 Raye
40 Dido
40 Enya
40 SZA
40 Lisa | Blackpink
40 Jennie | Blackpink
40 Rosé ~ rose | Blackpink
40 Jungkook ~ jung kook | BTS
40 Jimin | BTS
40 Akon
40 Pitbull
40 Eminem
40 Nelly
40 Stormzy
40 Kylie | Kylie Minogue
40 Cheryl | X Factor judge in 1D's year!!
40 Elvis
40 Sade
40 Avicii
40 Marshmello
40 Zedd | made "Get Low" with LIAM!!
40 Kygo
40 Diplo
40 Fergie
40 Bono
60 Moby
60 Ciara
60 Brandy
60 Monica
60 Ashanti
60 Jewel
60 Selena | the Tejano queen
60 Doechii
60 Tyla
60 Rema
60 Wizkid
60 Davido
60 Anitta
60 Maluma
60 Ozuna
60 Ne-Yo ~ ne yo; neyo
60 Ludacris
60 Logic
60 Shaggy
60 Sisqó ~ sisqo
60 Robyn
60 Duffy
60 Lulu
60 Mika
60 Labrinth
60 Dave
60 Nena
60 Stromae
60 Tiësto ~ tiesto
60 Skrillex
60 Lauv
60 Mabel
60 Tinashe
60 Normani | Fifth Harmony
60 Kelis
60 Estelle
60 Pharrell
60 V | BTS
80 Mýa ~ mya
80 Liberace
80 Donovan
80 Falco
80 Ruel
80 Anastacia
80 Jamelia
100 Alizée ~ alizee
'''
