"""Quizzes #12–#15: Sun 12/20 – Wed 12/23."""
import re
from collections import defaultdict
from lib import own, songs_q, solo_q, nwords, rows
import lib


def days():
    D = {}
    MM = [s['title'] for s in lib.CAT['songs'] if s['album'] == 'Midnight Memories']
    D['2026-12-20'] = [
        songs_q('zayn', 'name a song from Midnight Memories', "that's on {album}!!", MM,
                top={'Story of My Life': 10, 'Best Song Ever': 25, 'Midnight Memories': 25, 'Diana': 40, 'You & I': 40, 'Strong': 40,
                     'Happily': 40, 'Little Black Dress': 40, 'Through the Dark': 40, "Don't Forget Where You Belong": 40, 'Right Now': 40}),
        own('louis', 'name a 5 Seconds of Summer song', 'hmm... is that a 5SOS song??', FIVESOS, dict='songs',
            dictLine="that's {by}, not 5SOS!!",
            nope={'Night Changes': "that's 1D!! (5SOS opened for them tho)", 'Story of My Life': "that's 1D!! (5SOS opened for them tho)",
                  'Little Things': "that's 1D!! (5SOS opened for them tho)"}),
        own('harry', 'name a Coachella headliner', 'never headlined Coachella!!', '''
10 Harry Styles ~ harry | HARRY!! (2022)
25 Beyoncé ~ beyonce; beychella | 2018
25 Lady Gaga ~ gaga | 2017 and 2025
25 Ariana Grande ~ ariana | 2019
25 Billie Eilish ~ billie | 2022
25 Sabrina Carpenter ~ sabrina | 2026
40 Justin Bieber ~ bieber | 2026
40 Kendrick Lamar ~ kendrick | 2017
40 The Weeknd ~ weeknd | 2018 and 2022
40 Drake | 2015
40 Bad Bunny | 2023
40 Blackpink ~ black pink | 2023
40 Coldplay | 2005
40 Eminem | 2018
40 Tyler, the Creator ~ tyler the creator | 2024
40 Lana Del Rey ~ lana | 2024
40 Doja Cat | 2024
40 Post Malone | 2025
40 Kanye West ~ kanye; ye | 2011
40 Paul McCartney | 2009
60 Frank Ocean | 2023
60 Karol G | 2026
60 No Doubt | 2024
60 Green Day | 2025
60 Travis Scott | 2025
60 Blink-182 ~ blink 182 | 2023
60 Swedish House Mafia | 2022
60 Childish Gambino | 2019
60 Tame Impala | 2019
60 Radiohead | 2004, 2012 and 2017
60 Jay-Z ~ jay z | 2010
60 Prince | 2008
60 The Cure | 2004 and 2009
60 Red Hot Chili Peppers ~ rhcp | 2003, 2007 and 2013
60 The Killers | 2009
60 Gorillaz | 2010
60 The Strokes | 2011
60 Dr. Dre ~ dr dre | 2012, with Snoop
60 Snoop Dogg ~ snoop | 2012, with Dre
60 Outkast | 2014
60 AC/DC ~ acdc | 2015
60 Guns N' Roses ~ guns n roses; gnr | 2016
60 Calvin Harris | 2016 and 2023
60 Rage Against the Machine ~ ratm | 1999 and 2007
60 Oasis | 2002
60 Beastie Boys | 2003
60 Nine Inch Nails ~ nin | 2005
60 Dua Lipa | announced for 2027!!
60 SZA | announced for 2027!!
80 Arcade Fire | 2011 and 2014
80 Muse | 2010 and 2014
80 Kings of Leon | 2011
80 The Black Keys | 2012
80 The Stone Roses | 2013
80 Blur | 2013
80 Phoenix | 2013
80 Jack White | 2015
80 LCD Soundsystem | 2016
80 Beck | 1999
80 Tool | 1999 and 2006
80 Björk ~ bjork | 2002 and 2007
80 Depeche Mode | 2006
80 Jack Johnson | 2008
80 Roger Waters | 2008
100 Jane's Addiction ~ janes addiction | 2001
100 Portishead | 2008
100 Anyma | 2026
''', dict='people', nope={'Lizzo': "she joined Harry's set!! not a headliner", 'Shania Twain': "she joined Harry's set!! not a headliner",
                          'Daft Punk': 'a LEGENDARY set (2006), but not a headliner!!', 'One Direction': 'never played Coachella :(',
                          'Taylor Swift': 'never played Coachella!!'}),
        own('liam', 'name a famous Liam (not Payne!)', 'hmm... not a famous Liam we know!!', '''
10 Liam Neeson ~ neeson | "I will find you..."
25 Liam Hemsworth | Miley's ex!!
25 Liam Gallagher | Oasis!! (Louis's favourite band)
60 Liam Cunningham | Game of Thrones
60 Liam Lawson | F1
60 Liam Howlett | The Prodigy
60 Liam Charles | Bake Off!!
60 Liam Delap | footballer
80 Liam Aiken | A Series of Unfortunate Events
80 Liam James | The Way Way Back
80 Liam McIntyre | Spartacus
80 Liam Fox | politician
80 Liam Brady | footballer
80 Liam Livingstone | cricketer
80 Liam Rosenior | football manager
100 Liam Byrne | politician
100 Liam Fray | The Courteeners
100 Liam Clancy | folk singer
100 Liam Finn | musician
100 Liam Kyle Sullivan | "Shoes"!!
100 Liam Plunkett | cricketer
100 Liam Williams | rugby
100 Liam Tancock | swimmer
100 Liam Hendriks | baseball
100 Liam Cooper | footballer
100 Liam Dunbar | Teen Wolf
''', dict='people', nope={'Liam Payne': 'we said NOT Payne!! ♥', 'Liam': 'first AND last name pls!!',
                          'Liam James Payne': 'we said NOT Payne!! ♥'}),
        own('niall', 'name a British band', 'not a British band!!', BRITBANDS, dict='people',
            nope={'One Direction': 'lol nope, pick another!!', 'U2': "Irish!! (so close)", 'The Cranberries': 'Irish!!',
                  'Westlife': 'Irish!!', 'Boyzone': 'Irish!!', 'The Script': 'Irish!!', 'Inhaler': 'Irish!!', 'Kodaline': 'Irish!!',
                  'Maroon 5': 'American!!', 'Imagine Dragons': 'American!!', 'Jonas Brothers': 'American!!',
                  'Backstreet Boys': 'American!!', 'NSYNC': 'American!!', '5 Seconds of Summer': 'Australian!!', 'ABBA': 'Swedish!!',
                  'BTS': 'Korean!!', 'Blackpink': 'Korean!!'}),
    ]

    FOURPLUS = [s['title'] for s in lib.CAT['songs'] if nwords(s['title']) >= 4]
    Y2017 = [s for s in lib.CAT['solo'] if (s.get('released') or s['year']) == 2017]
    D['2026-12-21'] = [
        songs_q('louis', 'name a 1D song with 4 or more words in the title', 'only {words} word(s) in that one!!', FOURPLUS,
                top={'Story of My Life': 10, 'What Makes You Beautiful': 25, "Live While We're Young": 40, "They Don't Know About Us": 40,
                     'Where Do Broken Hearts Go': 40, 'End of the Day': 40, 'If I Could Fly': 40, "Don't Forget Where You Belong": 40,
                     'Tell Me a Lie': 40}),
        solo_q('harry', 'name a solo song that came out in 2017 (any of the boys)', 'that came out in {year}!!', Y2017,
               top={'Sign of the Times': 10, 'Slow Hands': 25, 'Strip That Down': 25, 'Dusk Till Dawn': 25, 'Kiwi': 40,
                    'Sweet Creature': 40, 'Too Much to Ask': 40, 'Back to You': 40, 'Get Low': 40, 'Bedroom Floor': 40,
                    'Two Ghosts': 40, 'Still Got Time': 40},
               nope={"I Don't Wanna Live Forever": 'so close!! December 2016', 'This Town': 'so close!! 2016'}),
        own('niall', 'name an Irish musician or band', 'not Irish!! (that we know of)', IRISH, dict='people',
            nope={'Ed Sheeran': 'English!! (his granddad was Irish tho)', 'Lewis Capaldi': 'Scottish!!', 'Harry Styles': 'English!!',
                  'Louis Tomlinson': 'English!!', 'Snow White': 'lol', 'Coldplay': 'English!!', 'The Beatles': 'English!! (Irish roots tho)'}),
        own('zayn', 'name a talk show 1D went on', 'hmm... no 1D appearance there that we know of!!', '''
10 The Ellen DeGeneres Show ~ ellen; the ellen show; ellen degeneres | 2012, 2014, 2015
25 The Tonight Show ~ jimmy fallon; tonight show; fallon; the tonight show starring jimmy fallon | 2014 (Santa Claus Is Coming to Town on classroom instruments!!)
25 The Late Late Show with James Corden ~ james corden; corden; carpool karaoke; late late show | 2015, with Carpool Karaoke!!
25 Good Morning America ~ gma | 2013 and 2015
25 Today ~ the today show; today show | 2012, 2013, 2014
40 Jimmy Kimmel Live! ~ jimmy kimmel; kimmel; jimmy kimmel live | 2015
40 Late Show with David Letterman ~ letterman; david letterman; the late show | 2012
40 Alan Carr: Chatty Man ~ chatty man; alan carr | 2011, 2012, 2015
40 The Graham Norton Show ~ graham norton | 2014
60 The Jonathan Ross Show ~ jonathan ross | 2013 and 2015
60 Loose Women | 2012 and 2015
60 Saturday Night Takeaway ~ ant and dec; ant & dec; ant and decs saturday night takeaway | 2013 and 2014
60 The Xtra Factor ~ xtra factor | 2010!!
60 The Late Late Show (Ireland) ~ rte late late show; late late show ireland; the late late show rte | 2011 and 2012
80 Sunrise | Sydney, 2012
80 Chris Moyles' Quiz Night ~ chris moyles quiz night | 2011
80 Surprise Surprise | 2015
100 12 Again ~ twelve again | 2012
''', nope={'Saturday Night Live': "SNL's a sketch show!! not a talk show", 'SNL': "SNL's a sketch show!! not a talk show",
           'The X Factor': "that's a talent show!!", 'Sesame Street': 'not a talk show!! (but iconic)', 'iCarly': 'a sitcom!! not a talk show',
           'This Morning': 'no 1D appearance found!!', 'The Oprah Winfrey Show': 'nope!! Oprah ended in 2011',
           'The Kelly Clarkson Show': 'that started after 1D went on break!!'}),
        own('liam', 'name a famous drummer', 'not a famous drummer we know!!', DRUMMERS, dict='people',
            nope={'Ed Sheeran': "guitar guy!!", 'Niall Horan': "he plays GUITAR!!", 'Louis Tomlinson': 'nope!! (sorry Louis)'}),
    ]

    LIAM_L = [s['title'] for s in lib.CAT['songs'] if s['title'][0].upper() in 'LIAM']
    D['2026-12-22'] = [
        songs_q('liam', 'name a 1D song that starts with a letter in L·I·A·M', "{first} isn't in LIAM!!", LIAM_L,
                top={'Little Things': 10, 'Midnight Memories': 25, "Live While We're Young": 25, 'Moments': 40, 'More Than This': 40,
                     'Last First Kiss': 40, 'Little Black Dress': 40, 'Little White Lies': 40, 'Love You Goodbye': 40, 'Long Way Down': 40,
                     'I Wish': 40, 'Infinity': 40, 'If I Could Fly': 40}),
        own('zayn', 'name a Little Mix song', 'hmm... is that a Little Mix song??', LITTLEMIX, dict='songs',
            dictLine="that's {by}, not Little Mix!!",
            nope={'Pillowtalk': "that's ZAYN!! (we know, we know)", 'Night Changes': "that's 1D!! not Little Mix"}),
        own('louis', 'name a word that appears in a 1D song title', 'not in any 1D song title!!', title_words(),
            nope={'Baby': "that's Bieber!! not in a 1D title", 'Direction': 'not a title word!! (just the band name)',
                  'Forever': 'not in a 1D title!! (Harry\'s "Forever"? nope)', 'Watermelon': "that's Harry solo!!",
                  'Sugar': "that's Harry solo!!", 'Pillowtalk': "that's Zayn solo!!"}),
        own('niall', 'name an X Factor UK winner', "didn't win The X Factor UK!!", '''
10 Little Mix | 2011 — the first group to win!!
25 Leona Lewis | 2006
25 James Arthur | 2012
25 Matt Cardle | 2010 — 1D's year!!
25 Alexandra Burke | 2008
40 Shayne Ward | 2005
40 Joe McElderry | 2009
40 Sam Bailey | 2013
40 Ben Haenow | 2014
40 Louisa Johnson | 2015
60 Steve Brookstein | 2004 — the first winner!!
60 Leon Jackson | 2007
60 Matt Terry | 2016
60 Rak-Su ~ raksu; rak su | 2017
60 Dalton Harris | 2018 — Louis Tomlinson's act!!
80 Megan McKenna | won The X Factor: Celebrity (2019)
100 RLY ~ real like you | won The X Factor: The Band (2019)
''', dict='people', nope={'One Direction': '3rd!! (still the biggest act ever tho)', 'Olly Murs': 'runner-up (2009)!!',
                          'Rebecca Ferguson': "runner-up in 1D's year!!", 'JLS': 'runner-up (2008)!!', 'Fleur East': 'runner-up (2014)!!',
                          'Cher Lloyd': "4th in 1D's year!!", 'Ella Henderson': '6th (2012)!!', 'Rylan Clark': '5th (2012)!! (but iconic)',
                          'Stacey Solomon': '3rd (2009)!!', 'Jedward': '6th (2009)!!', 'Fifth Harmony': "X Factor USA, and 3rd!!",
                          'Union J': '4th (2012)!!'}),
        own('harry', 'name a flower', 'is that a flower??', FLOWERS,
            nope={'Fern': "a plant, not a flower!!", 'Grass': "a plant, not a flower!!", 'Moss': "a plant, not a flower!!",
                  'Oak': "a tree!!", 'Watermelon': "that's a fruit!! (and a sugar)", 'Flowers': 'one flower pls!! (and that\'s Niall\'s song)'}),
    ]

    YOU = [s['title'] for s in lib.CAT['songs'] if 'you' in re.findall(r"[a-z']+", s['title'].lower())]
    HSINGLES = [s for s in lib.CAT['solo'] if s['artist'] == 'Harry Styles' and s['single']]
    D['2026-12-23'] = [
        songs_q('zayn', 'name a 1D song with "you" in the title', 'no "you" in that one!!', YOU,
                top={'What Makes You Beautiful': 10, 'Kiss You': 25, 'You & I': 25, 'Gotta Be You': 40, 'Everything About You': 40,
                     "Don't Forget Where You Belong": 40, 'Love You Goodbye': 40, 'I Want to Write You a Song': 40, 'Back for You': 40,
                     'Save You Tonight': 40}),
        solo_q('harry', 'name a Harry Styles single', "that's not a Harry single!!", HSINGLES,
               top={'As It Was': 10, 'Watermelon Sugar': 25, 'Sign of the Times': 25, 'Adore You': 40, 'Late Night Talking': 40,
                    'Golden': 40, 'Falling': 40, 'Lights Up': 40, 'Satellite': 40, 'Music for a Sushi Restaurant': 40, 'Aperture': 40,
                    'American Girls': 40, 'Kiwi': 40, 'Treat People with Kindness': 60, 'Two Ghosts': 60, 'Fine Line': 60,
                    'Sweet Creature': 60, 'Dance No More': 60, 'Coming Up Roses': 60}),
        own('louis', 'name a member of Westlife, Take That or Boyzone', 'not in Westlife, Take That or Boyzone!!', '''
10 Gary Barlow ~ gary | Take That · an X Factor judge!!
25 Robbie Williams ~ robbie | Take That
25 Ronan Keating ~ ronan | Boyzone
40 Mark Owen | Take That
40 Howard Donald ~ howard | Take That
40 Jason Orange | Take That
40 Shane Filan | Westlife
40 Nicky Byrne ~ nicky | Westlife
40 Kian Egan ~ kian | Westlife
40 Mark Feehily | Westlife
40 Brian McFadden ~ brian | Westlife
40 Stephen Gately | Boyzone
60 Keith Duffy ~ keith | Boyzone
60 Mikey Graham ~ mikey | Boyzone
60 Shane Lynch | Boyzone
''', dict='people', nope={'Louis Walsh': 'he MANAGED Westlife & Boyzone!! not a member', 'Simon Cowell': 'nope!! he signed Westlife tho',
                          'Mark': 'which Mark?? (Owen or Feehily!)', 'Shane': 'which Shane?? (Filan or Lynch!)'}),
        own('liam', 'name a city Harry played on Love On Tour', "no Love On Tour show there!!", LOT_CITIES, dict='cities',
            nope={'Birmingham': 'that show got cancelled :(', 'Sheffield': 'that show got cancelled :(', 'Moscow': 'that show got cancelled :(',
                  'Vancouver': 'that show got cancelled :(', 'Montreal': 'that show got cancelled :(', 'Copenhagen': 'that show got cancelled :(',
                  'Holmes Chapel': 'home sweet home, but no show there!!', 'Mullingar': "that's Niall's town!! no Harry show"}),
        own('niall', 'name a golf term', 'hmm... not a golf term!!', GOLF,
            nope={'Touchdown': 'wrong sport!!', 'Home run': 'wrong sport!!', 'Goal': 'wrong sport!!', 'Strike': 'wrong sport!!',
                  'Slam dunk': 'wrong sport!!', 'Try': 'wrong sport!!', 'Wicket': 'wrong sport!!', 'Offside': 'wrong sport!!'}),
    ]
    return D


def title_words():
    seen = defaultdict(list)
    shown = {}
    for s in lib.CAT['songs']:
        for w in re.findall(r"[A-Za-z0-9][A-Za-z0-9'.]*", s['title'].replace('(', ' ').replace(')', ' ')):
            w = w.rstrip('.') if w != 'A.M.' else w
            k = w.lower().replace("'", '').replace('.', '')
            if s['title'] not in seen[k]:
                seen[k].append(s['title'])
            shown.setdefault(k, w[0].upper() + w[1:])
    ans = []
    for k, titles in seen.items():
        n = len(titles)
        p = 10 if n >= 8 else 25 if n >= 4 else 40 if n >= 2 else max(40, lib.FAME.get(titles[0], 60))
        quoted = [f'“{t}”' for t in titles]
        credit = ', '.join(quoted[:3]) + (f' +{n - 3} more' if n > 3 else '')
        ans.append({'a': shown[k], 'pts': p, 'credit': credit})
    return ans


FIVESOS = '''
10 She Looks So Perfect | they opened for 1D (2013–14)!!
25 Youngblood
25 Teeth
25 Amnesia
40 Good Girls
40 Don't Stop
40 Jet Black Heart
40 Girls Talk Boys
40 Hey Everybody! ~ hey everybody
40 She's Kinda Hot
40 Want You Back
40 Easier
40 No Shame
40 Old Me
40 Wildflower
40 Lie to Me
40 What I Like About You
40 Who Do You Love | with The Chainsmokers
40 Heartbreak Girl
40 Complete Mess
40 Valentine
40 Ghost of You
40 Try Hard
40 Out of My Limit
60 Kiss Me Kiss Me
60 18 | also a 1D song title!!
60 Everything I Didn't Say
60 Beside You
60 End Up Here
60 Long Way Home
60 English Love Affair
60 Money
60 Permanent Vacation
60 Catch Fire
60 Waste the Night
60 Vapor
60 Castaway
60 Fly Away
60 Invisible
60 Airplanes
60 San Francisco
60 Outer Space/Carry On ~ outer space; carry on
60 Talk Fast
60 Moving Along
60 If Walls Could Talk
60 Better Man
60 More
60 Why Won't You Love Me
60 Woke Up in Japan
60 Empty Wallets
60 Red Desert
60 Best Years
60 Not in the Same Way
60 Lover of Mine
60 Thin White Lies
60 Lonely Heart
60 High
60 Easy for You to Say
60 Bad Omens
60 Me Myself & I ~ me myself and i
60 Take My Hand
60 Carousel
60 Older
60 Haze
60 You Don't Go to Parties
60 Blender
60 Caramel
60 Best Friends
60 Bleach
60 Red Line
60 Everyone's a Star! ~ everyones a star
60 Not OK
60 Telephone Busy
60 Boyband | lol, relatable
60 Lighter | with Galantis
80 Mrs All American
80 Lost Boy
80 Social Casualty
80 Never Be
80 Voodoo Doll
80 Safety Pin
80 The Girl Who Cried Wolf
80 Broken Home
80 Monster Among Men
80 Meet You There
80 Babylon
80 Kill My Time
80 Moodswings
80 Flatline
80 Emotions
80 Bloodhound
80 Tears!
80 No. 1 Obsession
80 I'm Scared I'll Never Sleep Again
80 Istillfeelthesame
80 Ghost
80 Sick of Myself
80 Evolve
80 The Rocks
80 Jawbreaker
100 Heartache on the Big Screen
100 The Only Reason
100 Rejects
100 Disconnected
100 Wherever You Are
100 Wrapped Around Your Finger
100 Daylight
100 Just Saying
100 Greenlight
100 Tomorrow Never Dies
100 Independence Day
100 Close as Strangers
100 The Space Between a Rock and a Hard Place
100 Story of Another Us
100 Lost in Reality
100 Over and Out
100 Broken Pieces
100 When You Walk Away
100 Best Friend
100 Midnight
100 Start Over
100 Wishful Dreaming
100 Chest
100 I'll Find You
100 Cool Dad
'''

LITTLEMIX = '''
10 Black Magic
25 Shout Out to My Ex
25 Wings
25 Touch
25 Woman Like Me | with Nicki Minaj
25 Sweet Melody
40 DNA
40 Move
40 Salute
40 Secret Love Song | with Jason Derulo
40 Hair
40 Power | with Stormzy
40 No More Sad Songs
40 Break Up Song
40 Holiday
40 Confetti
40 Love Me Like You
40 Change Your Life
40 Little Me
40 How Ya Doin'? ~ how ya doin
40 Cannonball | their X Factor winner's single!!
40 Word Up!
40 Heartbreak Anthem | with Galantis & David Guetta
40 Kiss My (Uh-Oh) ~ kiss my uh oh; kiss my | with Anne-Marie
40 Wasabi
40 Reggaetón Lento ~ reggaeton lento | with CNCO
40 Bounce Back
40 Wishing on a Star | with 1D AND JLS!! (2011)
60 Always Be Together
60 Stereo Soldier
60 Pretend It's OK
60 Turn Your Face
60 We Are Who We Are
60 Red Planet
60 Going Nowhere
60 Madhouse
60 Nothing Feels Like You
60 Towers
60 Competition
60 These Four Walls
60 About the Boy
60 Boy
60 Good Enough
60 Mr Loverboy ~ mr. loverboy
60 A Different Beat
60 Weird People
60 Grown
60 I Love You
60 OMG
60 Lightning
60 A.D.I.D.A.S. ~ adidas
60 Love Me or Leave Me
60 The End
60 F.U. ~ fu
60 Oops | with Charlie Puth
60 You Gotta Not
60 Down & Dirty ~ down and dirty
60 Your Love
60 Nobody Like You
60 Private Show
60 Nothing Else Matters
60 The National Manthem
60 Think About Us
60 Strip
60 Monster in Me
60 Joan of Arc
60 Love a Girl Right
60 American Boy
60 Told You So
60 More Than Words
60 Motivate
60 Notice
60 The Cure
60 Only You | with Cheat Codes
60 Happiness
60 Not a Pop Song
60 Nothing But My Feelings
60 Gloves Up
60 A Mess (Happy 4 U) ~ a mess
60 My Love Won't Let You Down
60 Rendezvous
60 If You Want My Love
60 Breathe
60 One I've Been Missing
60 No Time for Tears | with Nathan Dawe
60 Love (Sweet Love) ~ love sweet love
60 No
60 Between Us
60 Cut You Off
80 Love Drunk
80 Make You Believe
80 Case Closed
80 See Me Now
80 They Just Don't Know You
80 Stand Down
80 I Won't
80 Secret Love Song, Pt. II ~ secret love song pt 2; secret love song part 2
80 Clued Up
80 The Beginning
80 Beep Beep
80 Freak
80 Forget You Not
80 Woman's World
80 If I Get My Way
80 Is Your Love Enough?
80 Dear Lover
80 Trash
100 Une Autre Personne
100 Dreamin' Together
'''

BRITBANDS = '''
10 The Beatles ~ beatles
25 Coldplay
25 Queen
25 Oasis | Louis's favourite!!
25 The Rolling Stones ~ rolling stones; the stones
25 Arctic Monkeys
40 Radiohead
40 Muse
40 Blur
40 The 1975 ~ 1975
40 Little Mix
40 Spice Girls ~ the spice girls
40 Take That
40 The Who
40 Led Zeppelin
40 Pink Floyd
40 Black Sabbath
40 McFly | they wrote songs with 1D!!
40 The Wanted
40 Mumford & Sons ~ mumford and sons
40 Florence + the Machine ~ florence and the machine
40 Bastille
40 The Police
40 Duran Duran
40 Gorillaz
60 The Kinks ~ kinks
60 The Clash
60 Sex Pistols ~ the sex pistols
60 The Smiths
60 The Cure
60 Joy Division
60 New Order
60 Depeche Mode
60 Wham!
60 Bee Gees ~ the bee gees
60 Dire Straits
60 Def Leppard
60 Iron Maiden
60 Deep Purple
60 Genesis
60 Keane
60 Snow Patrol | Northern Irish, and wrote with 1D!!
60 Kaiser Chiefs
60 Franz Ferdinand
60 Kasabian
60 The Libertines
60 Stereophonics
60 Manic Street Preachers ~ manics
60 Pulp
60 The Verve
60 The Stone Roses
60 Massive Attack
60 Bring Me the Horizon ~ bmth
60 Biffy Clyro
60 Royal Blood
60 Wolf Alice
60 The Vamps
60 Busted
60 JLS
60 Girls Aloud
60 Sugababes
60 Glass Animals
60 Rudimental
60 Clean Bandit
60 alt-J ~ alt j
60 Foals
60 Catfish and the Bottlemen
60 Wet Leg | opened for Harry!!
60 Madness
60 Status Quo
60 Simply Red
60 Tears for Fears
60 Culture Club
60 Pet Shop Boys
60 Eurythmics
60 Bananarama
60 Steps
60 S Club 7
60 Blue
60 Elbow
60 Travis
60 Placebo
60 Electric Light Orchestra ~ elo
60 The Prodigy
60 The Jam
60 Fleetwood Mac | started out British!!
80 Supergrass
80 Suede
80 Happy Mondays
80 The Charlatans
80 Primal Scream
80 Portishead
80 Years & Years ~ years and years
80 London Grammar
80 Two Door Cinema Club
80 The Courteeners
80 UB40
80 Spandau Ballet
80 Erasure
80 Five ~ 5ive
80 East 17
80 Bombay Bicycle Club
80 The Kooks
80 Editors
80 The Maccabees
80 Doves
80 Embrace
80 Ocean Colour Scene
80 Space
80 Sleeper
80 Echo & the Bunnymen ~ echo and the bunnymen
80 Simple Minds
80 Big Country
80 Stone Sour
80 The Darkness
80 Feeder
80 Hard-Fi
80 Razorlight
80 The Fratellis
80 Blossoms
80 The Snuts
80 Sports Team
100 Inspiral Carpets
100 James
100 Shed Seven
100 Cast
100 The La's ~ the las
'''
BRITBANDS = '\n'.join(l for l in BRITBANDS.splitlines() if 'Stone Sour' not in l)   # Stone Sour is American

IRISH = '''
10 U2
25 Niall Horan ~ niall | NIALL!! ♥
25 Bono
25 Hozier
25 Westlife
25 The Script
25 The Cranberries ~ cranberries
40 Enya
40 Sinéad O'Connor ~ sinead oconnor; sinead o'connor
40 Dolores O'Riordan ~ dolores oriordan
40 Boyzone
40 Ronan Keating
40 Van Morrison | Northern Irish
40 Thin Lizzy
40 The Corrs ~ corrs
40 Snow Patrol | Northern Irish, and wrote with 1D!!
40 Jedward
40 Dermot Kennedy
40 The Pogues ~ pogues
60 Phil Lynott
60 Andrea Corr
60 Gary Lightbody | Snow Patrol, and co-wrote with 1D!!
60 Damien Rice
60 Glen Hansard
60 Kodaline
60 Picture This
60 CMAT
60 Fontaines D.C. ~ fontaines dc
60 Inhaler | opened for Harry!! (Bono's son's band)
60 Shane MacGowan
60 The Dubliners ~ dubliners
60 Rory Gallagher
60 Chris de Burgh
60 Daniel O'Donnell ~ daniel odonnell
60 Nicky Byrne
60 Shane Filan
60 Brian McFadden
60 Stephen Gately
60 Samantha Mumba
60 Imelda May
60 Ash | Northern Irish
60 The Undertones | Northern Irish
60 Two Door Cinema Club | Northern Irish
60 Bressie ~ niall breslin | from Mullingar, like Niall!!
60 Mary Byrne | X Factor 2010, with 1D!!
60 Bob Geldof
60 The Boomtown Rats ~ boomtown rats
60 Celtic Woman
60 Mark Feehily
60 Kian Egan
80 Luke Kelly
80 Christy Moore
80 Gilbert O'Sullivan ~ gilbert osullivan
80 Keith Duffy
80 Mikey Graham
80 Shane Lynch
80 Bell X1
80 The Frames
80 Foy Vance | Northern Irish
80 The Blizzards | Bressie's band, from Mullingar!!
80 Clannad
80 Mundy
80 Hothouse Flowers
80 Rea Garvey
80 Gavin James
80 The Coronas
80 Dana | won Eurovision 1970
80 Johnny Logan | won Eurovision twice!!
80 Bambie Thug
80 The Wolfe Tones
80 Elijah Hewson | Inhaler
100 Moya Brennan
100 Hudson Taylor
100 Walking on Cars
100 Wild Youth
100 Brooke Scullion
100 Aslan
100 The Saw Doctors
100 Bill Whelan | wrote Riverdance!!
'''

DRUMMERS = '''
10 Ringo Starr ~ ringo
25 Travis Barker
25 Dave Grohl
25 Phil Collins
40 Taylor Hawkins
40 Lars Ulrich
40 Neil Peart
40 John Bonham
40 Keith Moon
40 Charlie Watts
40 Roger Taylor | Queen
40 Josh Dun | twenty one pilots
40 Ashton Irwin | 5SOS!!
40 Harry Judd | McFly
40 Josh Devine | 1D's own drummer!!
40 Questlove
40 Sheila E. ~ sheila e
40 Karen Carpenter
40 Tommy Lee
40 Chad Smith
40 Meg White
40 Mick Fleetwood | Fleetwood Mac
40 Anderson .Paak ~ anderson paak
40 Animal | the Muppet!!
60 Stewart Copeland
60 Ginger Baker
60 Buddy Rich
60 Larry Mullen Jr. ~ larry mullen; larry mullen jr
60 Danny Carey
60 Joey Jordison
60 Dave Lombardo
60 Matt Helders | Arctic Monkeys
60 Gene Krupa
60 Nick Mason | Pink Floyd
60 Alex Van Halen
60 Pete Best | the original Beatles drummer!!
60 Rick Allen | Def Leppard
60 Dominic Howard | Muse
60 Will Champion | Coldplay
60 George Daniel | The 1975
60 Tré Cool ~ tre cool | Green Day
60 Mike Portnoy
60 Sarah Jones | Harry's drummer!!
80 Matt Flynn | Maroon 5
80 Tony Allen
80 Max Roach
80 Art Blakey
80 Elvin Jones
80 Tony Williams
80 Steve Gadd
80 Bernard Purdie
80 Clyde Stubblefield
80 John Densmore | The Doors
80 Mitch Mitchell
80 Bill Ward | Black Sabbath
80 Ian Paice | Deep Purple
80 Topper Headon | The Clash
80 Phil Selway | Radiohead
80 Ben Thatcher | Royal Blood
80 Jon Fishman
80 Abe Cunningham
80 Patrick Wilson | Weezer
80 Jimmy Chamberlin
80 Matt Cameron
80 Cindy Blackman ~ cindy blackman santana
80 Phil Rudd | AC/DC
80 Jason Bonham
80 Joey Kramer | Aerosmith
80 Carter Beauford
80 Chris Frantz
'''

FLOWERS = '''
10 Rose ~ roses | ♪ Coming Up Roses (Harry, 2026)!!
25 Sunflower ~ sunflowers | ♪ Sunflower, Vol. 6 (Harry) AND Sunflowers (Louis)!!
25 Tulip ~ tulips
25 Daisy ~ daisies
25 Lily ~ lilies
25 Orchid ~ orchids
40 Lavender
40 Daffodil ~ daffodils
40 Lotus
40 Peony ~ peonies
40 Carnation
40 Poppy ~ poppies
40 Violet
40 Marigold
40 Jasmine
40 Hibiscus
40 Iris
40 Lilac
40 Dandelion
40 Magnolia
40 Cherry blossom ~ sakura
40 Chrysanthemum ~ mum
60 Hydrangea
60 Gardenia
60 Begonia
60 Bluebell
60 Buttercup
60 Camellia
60 Forget-me-not ~ forget me not
60 Freesia
60 Geranium
60 Gerbera
60 Gladiolus
60 Honeysuckle
60 Hyacinth
60 Lily of the valley
60 Pansy
60 Petunia
60 Primrose
60 Snapdragon
60 Snowdrop
60 Sweet pea
60 Zinnia
60 Azalea
60 Calla lily
60 Crocus
60 Dahlia
60 Foxglove
60 Heather
60 Wisteria
60 Poinsettia | very Christmassy!!
80 Bougainvillea
80 Anemone
80 Aster
80 Clematis
80 Cosmos
80 Delphinium
80 Hollyhock
80 Jacaranda
80 Larkspur
80 Lupin
80 Morning glory
80 Nasturtium
80 Oleander
80 Periwinkle
80 Protea
80 Ranunculus
80 Rhododendron
80 Edelweiss
80 Amaryllis
80 Bird of paradise
80 Plumeria ~ frangipani
80 Gypsophila ~ baby's breath; babys breath
80 Cornflower
80 Thistle
80 Shamrock | very Niall
100 Lisianthus
100 Alstroemeria
100 Bluebonnet
100 Statice
100 Hellebore
100 Gazania
'''

LOT_CITIES = '''
10 London | 6 shows
25 New York City ~ new york; nyc | 20 shows (15 nights at Madison Square Garden!!)
25 Los Angeles ~ la; inglewood | 18 shows at the Forum!!
40 Chicago | 13 shows
40 Manchester
40 Dublin | 2 shows
40 Paris
40 Mexico City | 2 shows
40 Toronto
40 Sydney | 2 shows
40 Amsterdam | 5 shows
40 Madrid | 2 shows
40 Glasgow
40 Las Vegas ~ paradise; vegas | where it all started (Sept 2021)
40 Boston
40 Atlanta | 2 shows
40 Nashville | 2 shows
40 Austin | 2 shows
40 Tokyo | 2 shows
40 Melbourne | 2 shows
40 São Paulo ~ sao paulo | 3 shows
40 Buenos Aires | 2 shows
40 Berlin
40 Munich | 3 shows
40 Seoul
40 Singapore
40 Bangkok
40 Auckland
40 Barcelona
40 Lisbon | 2 shows
40 Stockholm
60 Denver
60 San Antonio
60 Dallas
60 St. Louis ~ saint louis; st louis
60 Philadelphia
60 Washington, D.C. ~ washington dc; dc; washington
60 Detroit
60 Saint Paul ~ st paul; st. paul
60 Orlando
60 Tampa
60 Raleigh
60 Pittsburgh
60 Cleveland
60 Milwaukee | 2 shows
60 Portland
60 Sacramento
60 San Jose
60 San Diego
60 Houston
60 Guadalajara
60 Monterrey
60 Bogotá ~ bogota | (the show was in Cota, just outside)
60 Lima
60 Santiago
60 Rio de Janeiro ~ rio
60 Edinburgh | 2 shows
60 Cardiff | 2 shows
60 Hamburg
60 Cologne
60 Düsseldorf ~ dusseldorf | 2 shows
60 Frankfurt | 2 shows
60 Oslo
60 Antwerp
60 Budapest
60 Prague
60 Vienna | 2 shows
60 Warsaw
60 Bologna
60 Turin
60 Perth
60 Gold Coast
80 Coventry | 2 shows
80 Kraków ~ krakow
80 Curitiba
80 Tacoma
80 Glendale
80 Sunrise
80 Saint-Denis ~ saint denis | 2 shows, at the Stade de France
100 Uncasville
100 North Little Rock
100 Elmont
100 Thousand Palms | 2 shows
100 Slane | Slane Castle!!
100 Werchter
100 Reggio Emilia
100 Horsens
100 Bocaue
100 Cota
'''

GOLF = '''
10 Hole in one ~ hole-in-one; ace | Niall co-founded a golf company (Modest! Golf)!!
25 Birdie
25 Eagle
25 Par
25 Bogey
25 Tee
25 Fore ~ fore!
25 Putt ~ putting
25 Swing
40 Caddie ~ caddy
40 Fairway
40 Green ~ putting green
40 Bunker ~ sand trap
40 Rough
40 Driver
40 Iron
40 Wedge
40 Putter
40 Handicap
40 Chip ~ chip shot
40 Drive
40 Hole
40 Club ~ golf club
40 Course ~ golf course
40 Tee off
60 Albatross ~ double eagle
60 Double bogey
60 Slice
60 Hook
60 Mulligan
60 Tee time
60 Tee box
60 Clubhouse
60 Divot
60 Pin ~ flagstick; flag
60 Hazard ~ water hazard
60 Back nine
60 Front nine
60 Sand wedge
60 Pitching wedge
60 Wood ~ fairway wood
60 Stroke
60 Ryder Cup | Niall never misses it!!
60 The Masters ~ masters
60 Green jacket
60 Golf cart ~ buggy; golf buggy
60 Out of bounds ~ ob
80 Fringe
80 Dogleg
80 Links
80 Nineteenth hole ~ 19th hole
80 Gimme
80 Hybrid
80 Lie
80 Lay up ~ layup
80 Shank
80 Yips
80 Backswing
80 Follow-through ~ follow through
80 Scratch golfer ~ scratch
80 Stroke play
80 Match play
80 Draw
80 Fade
80 Whiff
80 Approach
80 Grip
80 Stance
80 Sweet spot
100 Condor
100 Duff
100 Up and down
100 Topped
100 Address
100 Carry
100 Flop shot
100 Provisional
100 Sandbagger
'''
