"""Quizzes #4–#7: Sat 12/12 – Tue 12/15."""
from lib import own, songs_q, solo_q, solo_by
import lib


def days():
    D = {}
    TMH = [s['title'] for s in lib.CAT['songs'] if s['album'] == 'Take Me Home']
    D['2026-12-12'] = [
        songs_q('zayn', 'name a song from Take Me Home', "that's on {album}!!", TMH,
                top={'Little Things': 10, "Live While We're Young": 25, 'Kiss You': 25, 'Rock Me': 40, "C'mon, C'mon": 40,
                     'Heart Attack': 40, 'Over Again': 40, "They Don't Know About Us": 40, 'Summer Love': 40, 'Back for You': 40}),
        own('louis', 'name a word that rhymes with "Direction"', "hmm... that doesn't rhyme with Direction!!", '''
10 Perfection | 1D Perfection™
25 Connection
25 Protection
25 Collection
25 Election
25 Selection
25 Reflection
25 Affection
40 Infection
40 Section
40 Correction
40 Detection
40 Inspection
40 Injection
40 Rejection
40 Projection
40 Objection
60 Intersection
60 Dissection
60 Imperfection
60 Resurrection
60 Misdirection | lol, the opposite of 1D
60 Redirection
60 Disconnection
60 Confection
60 Complexion | a perfect rhyme, actually!!
80 Introspection
80 Insurrection
80 Recollection
80 Interjection
80 Deflection
80 Defection
80 Inflection
80 Cross-section ~ cross section
80 Midsection ~ mid section
80 Subsection ~ sub section
80 Reconnection
80 Re-election ~ reelection
100 Predilection
100 Genuflection
100 Vivisection
100 Circumspection
100 Disaffection
100 Bisection
100 Trisection
100 Interconnection
100 Preselection
''', nope={'Direction': "nice try!! that's the word itself", 'One Direction': "lol nope, that's the band",
           'Erection': 'keep it PG!!', 'Fiction': 'so close!! but -iction ≠ -ection',
           'Friction': 'so close!! but -iction ≠ -ection', 'Action': 'needs to end in -ection!!',
           'Mission': 'needs to end in -ection!!', 'Session': 'close!! but -ession ≠ -ection'}),
        own('liam', 'name a boy band (not 1D!)', 'not a boy band!!', '''
10 Backstreet Boys ~ bsb; the backstreet boys
25 NSYNC ~ n sync; *nsync; nsync
25 Jonas Brothers ~ jonas bros; the jonas brothers
25 BTS ~ bangtan boys; bangtan sonyeondan
40 The Wanted
40 Westlife
40 Take That
40 5 Seconds of Summer ~ 5sos; five seconds of summer | they'd say "band", but ok!!
40 Big Time Rush ~ btr
40 New Kids on the Block ~ nkotb
40 Boyz II Men ~ boys 2 men; boyz 2 men
40 The Beatles ~ beatles | the OG boy band, if u squint
60 Boyzone
60 JLS | X Factor 2008 runners-up
60 McFly
60 Busted
60 New Edition
60 Hanson
60 98 Degrees ~ 98°; ninety eight degrees
60 O-Town ~ o town; otown
60 Menudo
60 The Jackson 5 ~ jackson 5; jackson five; the jackson five
60 Why Don't We
60 CNCO
60 The Vamps
60 Blue
60 EXO
60 Seventeen
60 Stray Kids
60 Big Bang ~ bigbang
60 Super Junior
60 The Monkees
60 Jedward | a duo, but they count!!
80 NCT
80 SHINee
80 Got7
80 Monsta X
80 Tomorrow X Together ~ txt
80 Enhypen
80 Union J | X Factor 2012
80 5ive ~ five
80 East 17
80 A1
80 Bay City Rollers
80 The Osmonds ~ osmonds
80 LFO
80 B2K
80 Mindless Behavior
80 Il Divo | a Simon Cowell group!!
80 PrettyMuch | Simon Cowell put them together
100 Another Level
100 Dream Street
100 Rak-Su | won The X Factor 2017!!
100 Stereo Kicks | X Factor 2014
100 In Real Life | the ABC boy band show, 2017
100 Wanna One
''', dict='people', nope={'One Direction': 'lol we said NOT 1D!!', '1D': 'lol we said NOT 1D!!',
                          'Little Mix': "that's a GIRL group!!", 'Spice Girls': "that's a GIRL group!!",
                          'Fifth Harmony': "that's a GIRL group!!", 'Coldplay': "that's a band band, not a boy band!!"}),
        own('harry', 'name an actor in a movie with Harry', 'not in a Harry movie!!', '''
10 Florence Pugh | Don't Worry Darling (2022)
25 Olivia Wilde | Don't Worry Darling (she directed it too!)
25 Chris Pine | Don't Worry Darling
25 Angelina Jolie | Eternals (2021)
40 Emma Corrin | My Policeman (2022)
40 Tom Hardy | Dunkirk (2017)
40 Cillian Murphy | Dunkirk
40 Kenneth Branagh | Dunkirk
40 Barry Keoghan | Dunkirk AND Eternals!!
40 Salma Hayek | Eternals
40 Kit Harington | Eternals
40 Richard Madden | Eternals
40 Gemma Chan | Eternals AND Don't Worry Darling!!
40 Kumail Nanjiani | Eternals
60 Mark Rylance | Dunkirk
60 Fionn Whitehead | Dunkirk
60 Brian Tyree Henry | Eternals
60 Don Lee ~ ma dong-seok; ma dong seok | Eternals
60 Bill Skarsgård | Eternals (voice)
60 Mahershala Ali | Eternals (voice, as Blade)
60 Nick Kroll | Don't Worry Darling
60 Rupert Everett | My Policeman
80 Michael Caine | Dunkirk (a voice cameo!)
80 Jack Lowden | Dunkirk
80 Aneurin Barnard | Dunkirk
80 Tom Glynn-Carney | Dunkirk
80 James D'Arcy | Dunkirk
80 Lauren Ridloff | Eternals
80 Lia McHugh | Eternals
80 Patton Oswalt | Eternals (voice of Pip)
80 KiKi Layne | Don't Worry Darling
80 Sydney Chandler | Don't Worry Darling
80 Timothy Simons | Don't Worry Darling
80 Dita Von Teese | Don't Worry Darling
80 Linus Roache | My Policeman
80 Gina McKee | My Policeman
80 David Dawson | My Policeman
100 Kate Berlant | Don't Worry Darling
100 Douglas Smith | Don't Worry Darling
100 Ari'el Stachel | Don't Worry Darling
100 Freya Mavor | My Policeman
100 Elliott Tittensor | Dunkirk
100 Will Attenborough | Dunkirk
100 Harry Collett | Dunkirk
100 Luke Thompson | Dunkirk
100 Harish Patel | Eternals
100 Haaz Sleiman | Eternals
100 Zain Al Rafeea | Eternals
''', dict='people', nope={'Timothée Chalamet': 'not yet!! (imagine tho)', 'Zendaya': "nope!! u might be thinking of Spider-Man",
                          'Harry Styles': "lol he's IN the movie", 'Tom Holland': 'nope!! wrong British heartthrob'}),
        solo_q('niall', 'name a Niall Horan solo song', "that's {artist}, not Niall!!", solo_by('Niall Horan'),
               top={'Slow Hands': 10, 'This Town': 25, 'Heaven': 25, 'Too Much to Ask': 25, 'Nice to Meet Ya': 40,
                    'Black and White': 40, 'Flicker': 40, 'On the Loose': 40, 'Seeing Blind': 40, 'Put a Little Love on Me': 40}),
    ]

    NEVER = [s['title'] for s in lib.CAT['songs'] if not s['single']]
    D['2026-12-13'] = [
        songs_q('liam', 'name a 1D song that was NEVER a single', 'that was a single in {single}!!', NEVER,
                top={'Diana': 10, '18': 25, 'Fireproof': 25, 'Olivia': 25, 'Stockholm Syndrome': 40, 'Heart Attack': 40,
                     'Rock Me': 40, 'Summer Love': 40, "They Don't Know About Us": 40, "C'mon, C'mon": 40, 'Moments': 40,
                     'Up All Night': 40, 'Happily': 40, 'Little Black Dress': 40, 'Clouds': 40, 'Where Do Broken Hearts Go': 40},
                nope={'What Makes You Beautiful': 'that was their FIRST single (2011)!!'}),
        own('harry', "it's Taylor Swift's birthday!! name a Taylor Swift song", "hmm... is that a Taylor song??", TAYLOR,
            dict='songs', dictLine="that's {by}, not Taylor!!",
            nope={'Night Changes': "that's 1D!! not Taylor", 'Story of My Life': "that's 1D!! not Taylor",
                  'What Makes You Beautiful': "that's 1D!! not Taylor", 'Little Things': "that's 1D (Ed Sheeran wrote it)!! not Taylor",
                  'Perfect': "that's 1D's (rumoured to be about Taylor tho...)", 'Two Ghosts': "that's Harry's (rumoured to be about Taylor tho...)",
                  'Since U Been Gone': "that's Kelly Clarkson!!"}),
        own('louis', "name a parent, sibling or kid of one of the boys", "not one of the boys' family!! (that we know of)", '''
10 Gemma Styles ~ gemma | Harry's big sister
25 Anne Twist ~ anne; anne cox; anne styles | Harry's mum
25 Lottie Tomlinson ~ lottie; charlotte tomlinson | Louis's sister
25 Bear Payne ~ bear; bear grey payne | Liam's son (b. 2017)
40 Freddie Tomlinson ~ freddie; freddie reign tomlinson | Louis's son (b. 2016)
40 Khai Malik ~ khai | Zayn's daughter (b. 2020)
40 Greg Horan ~ greg | Niall's big brother
40 Johannah Deakin ~ jay; johannah; jay deakin; johannah poulston; jay tomlinson | Louis's mum
40 Karen Payne ~ karen | Liam's mum
40 Trisha Malik ~ trisha; tricia malik | Zayn's mum
40 Maura Gallagher ~ maura | Niall's mum
40 Des Styles ~ des | Harry's dad
60 Bobby Horan ~ bobby | Niall's dad
60 Geoff Payne ~ geoff | Liam's dad
60 Félicité Tomlinson ~ fizzy; felicite; fizzy tomlinson | Louis's sister
60 Doniya Malik ~ doniya | Zayn's big sister
60 Ruth Payne ~ ruth; ruth gibbins | Liam's sister
60 Nicola Payne ~ nicola | Liam's sister
60 Daisy Tomlinson ~ daisy | Louis's sister (a twin!)
60 Phoebe Tomlinson ~ phoebe | Louis's sister (a twin!)
60 Robin Twist ~ robin | Harry's stepdad
60 Yaser Malik ~ yaser | Zayn's dad
80 Waliyha Malik ~ waliyha | Zayn's little sister
80 Safaa Malik ~ safaa | Zayn's little sister
80 Mark Tomlinson ~ mark | Louis's stepdad
80 Ernest Deakin ~ ernest | Louis's little brother (a twin!)
80 Doris Deakin ~ doris | Louis's little sister (a twin!)
100 Dan Deakin ~ dan | Louis's stepdad
100 Troy Austin ~ troy | Louis's biological dad
''', nope={'Theo Horan': "that's Niall's nephew!! (parents, siblings, kids only)",
           'Eleanor Calder': 'girlfriend, not family!!', 'Simon Cowell': 'the dad of 1D, but not technically!!'}),
        own('niall', 'name an Irish county', 'not an Irish county!!', COUNTIES, dict='cities',
            nope={'Mullingar': "that's Niall's town!! which county is it in?",
                  'Belfast': "that's a city!! it's in County Antrim", 'Dublin City': 'just "Dublin" works!!',
                  'Ulster': "that's a province!! counties are smaller", 'Munster': "that's a province!! counties are smaller",
                  'Leinster': "that's a province!! counties are smaller", 'Connacht': "that's a province!! counties are smaller",
                  'Yorkshire': "that's in England!! wrong island", 'Lancashire': "that's in England!! wrong island"}),
        own('zayn', 'name a fruit', 'is that a fruit??', '''
10 Apple
25 Banana
25 Orange
25 Strawberry
25 Watermelon ~ watermelon sugar | ♪ Watermelon Sugar!!
25 Grape ~ grapes; grapejuice; grape juice | ♪ Grapejuice (Harry's House)
40 Mango
40 Pineapple
40 Cherry ~ cherries | ♪ Cherry (Fine Line)
40 Kiwi ~ kiwi fruit; kiwifruit | ♪ Kiwi (Harry, 2017)
40 Peach ~ peaches
40 Pear
40 Lemon ~ lemons; lemonade | ♪ Lemonade (Louis, 2025)
40 Blueberry ~ blueberries
40 Melon
60 Lime
60 Raspberry ~ raspberries
60 Blackberry ~ blackberries
60 Plum
60 Apricot
60 Coconut
60 Papaya
60 Grapefruit
60 Pomegranate
60 Avocado | technically!!
60 Cranberry ~ cranberries
80 Tomato | technically a fruit!!
80 Fig
80 Nectarine
80 Passion fruit ~ passionfruit
80 Dragon fruit ~ dragonfruit; pitaya
80 Lychee ~ litchi
80 Guava
80 Cantaloupe
80 Honeydew ~ honeydew melon
80 Clementine
80 Tangerine
80 Mandarin
80 Satsuma
80 Blood orange
80 Date ~ dates
80 Plantain
100 Persimmon
100 Durian
100 Jackfruit
100 Starfruit ~ star fruit; carambola
100 Kumquat
100 Quince
100 Gooseberry ~ gooseberries
100 Elderberry
100 Mulberry
100 Rambutan
100 Ackee
100 Soursop
100 Feijoa
100 Loquat
100 Boysenberry
100 Cherimoya
100 Olive | technically!!
100 Cucumber | botanically, yes!!
''', nope={'Carrot': "that's a vegetable!!", 'Potato': "that's a vegetable!!", 'Broccoli': "that's a vegetable!!",
           'Lettuce': "that's a vegetable!!", 'Onion': "that's a vegetable!!", 'Spinach': "that's a vegetable!!",
           'Sunflower': "that's a flower (and a Harry song)!! not a fruit"}),
    ]

    HARRY_L = [s['title'] for s in lib.CAT['songs'] if s['title'][0].upper() in 'HARY']
    BONUS = [s['title'] for s in lib.CAT['songs'] if s['edition'] != 'standard']
    D['2026-12-14'] = [
        songs_q('harry', 'name a 1D song that starts with a letter in H·A·R·R·Y', "{first} isn't in HARRY!!", HARRY_L,
                top={'History': 10, 'You & I': 25, 'Heart Attack': 40, 'Happily': 40, 'Hey Angel': 40, 'Rock Me': 40}),
        solo_q('zayn', 'name a Zayn solo song', "that's {artist}, not Zayn!!", solo_by('Zayn'),
               top={'Pillowtalk': 10, 'Dusk Till Dawn': 25, "I Don't Wanna Live Forever": 25, "It's You": 40, 'Let Me': 40,
                    'Like I Would': 40, 'Befour': 40, 'Still Got Time': 40, 'A Whole New World': 40, 'Wrong': 40}),
        own('louis', 'name a big event or TV special 1D performed at (not a talk show!)', 'hmm... no 1D performance there that we know of!!', '''
10 The X Factor ~ x factor; xfactor; the x factor uk; x factor uk; the x factor usa; x factor usa | 2010 contestants, then back every year 2011–2015
25 London 2012 Olympics ~ olympics; the olympics; london olympics; 2012 olympics; olympic closing ceremony; closing ceremony; 2012 olympics closing ceremony | the closing ceremony, on the back of a lorry!!
25 Saturday Night Live ~ snl | 2012, 2013 and 2014
25 American Music Awards ~ amas; ama; the amas | 2013, 2014, 2015
25 Brit Awards ~ brits; the brits; brit award; brit awards 2013 | 2013, One Way or Another
40 MTV Video Music Awards ~ vmas; the vmas; vma; mtv vmas | 2012, One Thing
40 Children in Need ~ bbc children in need | 2011–2014
40 Teen Choice Awards ~ teen choice; tcas; tca | 2013, Best Song Ever
40 Kids' Choice Awards ~ nickelodeon kids choice awards; kids choice awards; kcas; kca | 2012
40 Royal Variety Performance ~ royal variety; the royal variety | 2012 (for the Queen!) and 2014
40 Jingle Ball ~ z100 jingle ball; iheartradio jingle ball; kiis fm jingle ball | Madison Square Garden 2012, and 2015
60 Jingle Bell Ball ~ capital jingle bell ball; capital fm jingle bell ball; capital jbb | London, 2011 and 2012
60 Summertime Ball ~ capital summertime ball | Wembley, 2015 (their first London show as four)
60 iHeartRadio Music Festival ~ iheart music festival; iheartradio festival | Las Vegas, 2014
60 iTunes Festival ~ itunes festival 2012 | the Roundhouse, 2012
60 Teen Awards ~ bbc radio 1 teen awards; radio 1 teen awards | 2011 and 2012
60 New Year's Rockin' Eve ~ new years rockin eve; dick clarks new years rockin eve; rockin eve; new years eve | 2014 and 2015 (their last TV show as a group)
60 1D Day ~ 1d day | a 7-hour YouTube livestream, 2013
60 Comic Relief ~ red nose day | their 2013 charity single, One Way or Another
80 BBC Music Awards | 2014 and 2015
80 One Direction: The TV Special ~ the tv special; one direction tv special; nbc special | NBC, 2014
80 ARIA Music Awards ~ arias; aria awards | Sydney, 2014
100 Logie Awards ~ logies; the logies | Melbourne, 2012
100 The London Session ~ london session; apple music london session | Apple Music, 2015
''', nope={'Victoria\'s Secret Fashion Show': 'nope!! that was Harry, solo, in 2017',
           'Grammys': '1D never got a Grammy nod :(', 'Grammy Awards': '1D never got a Grammy nod :(',
           'Super Bowl': 'no Super Bowl for 1D :(', 'Ellen': 'talk shows get their own day!!',
           'The Ellen DeGeneres Show': 'talk shows get their own day!!', 'Jimmy Fallon': 'talk shows get their own day!!',
           'The Tonight Show': 'talk shows get their own day!!', 'Good Morning America': 'talk shows get their own day!!',
           'Today': 'talk shows get their own day!!', 'The Today Show': 'talk shows get their own day!!',
           'Carpool Karaoke': 'talk shows get their own day!!', 'James Corden': 'talk shows get their own day!!',
           'Wembley': "that's a tour stop!! we mean events & TV specials", 'Eurovision': 'no Eurovision for 1D!!'}),
        own('niall', 'name a girl group', 'not a girl group!!', '''
10 Little Mix | X Factor 2011 winners!!
25 Spice Girls ~ the spice girls
25 Destiny's Child ~ destinys child
25 Fifth Harmony ~ 5h; fifth harmony | formed on X Factor USA, 2012
25 Blackpink ~ black pink
40 Pussycat Dolls ~ the pussycat dolls; pcd
40 Girls Aloud | formed on Popstars: The Rivals, 2002
40 Sugababes
40 TLC
40 All Saints
40 The Saturdays
40 Atomic Kitten
40 The Supremes ~ supremes
40 Twice
60 Salt-N-Pepa ~ salt n pepa
60 En Vogue
60 Bananarama
60 The Ronettes ~ ronettes
60 Haim
60 The Chicks ~ dixie chicks; the dixie chicks
60 The Bangles ~ bangles
60 The Go-Go's ~ go gos; the go gos
60 Red Velvet
60 Girls' Generation ~ snsd; girls generation
60 Aespa
60 NewJeans ~ new jeans
60 2NE1
60 Katseye
60 B*Witched ~ bwitched; b witched
60 The Cheetah Girls ~ cheetah girls
80 The Shirelles ~ shirelles
80 Wilson Phillips
80 SWV
80 Xscape
80 Mis-Teeq ~ misteeq
80 Itzy
80 Le Sserafim
80 (G)I-dle ~ gidle; g idle
80 Mamamoo
80 Wonder Girls
80 Eternal
80 Danity Kane
100 Stooshe
100 Neon Jungle
100 M.O
100 Four of Diamonds
100 Belle Amie | the X Factor 2010 girl group, same year as 1D!!
100 Shampoo
100 Cleopatra
100 3LW
100 The Pipettes
''', dict='people', nope={'Jonas Brothers': "that's a BOY band!!", 'Backstreet Boys': "that's a BOY band!!",
                          'The Wanted': "that's a BOY band!!", 'JLS': "that's a BOY band!!", 'One Direction': 'lol. no.'}),
        own('liam', "name a Victoria's Secret model", "never walked for VS that we know of!!", '''
10 Gigi Hadid ~ gigi | dated Zayn!!
25 Tyra Banks ~ tyra
25 Heidi Klum ~ heidi
25 Gisele Bündchen ~ gisele; gisele bundchen
25 Adriana Lima ~ adriana
25 Kendall Jenner ~ kendall | dated Harry!!
25 Bella Hadid ~ bella
25 Miranda Kerr ~ miranda
40 Alessandra Ambrosio ~ alessandra
40 Candice Swanepoel ~ candice
40 Karlie Kloss ~ karlie
40 Behati Prinsloo ~ behati
40 Taylor Hill
40 Cara Delevingne ~ cara
40 Barbara Palvin ~ barbara
40 Doutzen Kroes ~ doutzen
40 Rosie Huntington-Whiteley ~ rosie huntington whiteley
60 Elsa Hosk
60 Lily Aldridge
60 Josephine Skriver
60 Romee Strijd
60 Stella Maxwell
60 Jasmine Tookes
60 Sara Sampaio
60 Martha Hunt
60 Lais Ribeiro
60 Karolína Kurková ~ karolina kurkova
60 Chanel Iman
60 Izabel Goulart
60 Helena Christensen
60 Winnie Harlow
60 Joan Smalls
60 Jourdan Dunn
80 Erin Heatherton
80 Selita Ebanks
80 Marisa Miller
80 Lindsay Ellingson
80 Leomie Anderson
80 Grace Elizabeth
80 Alexina Graham
80 Stephanie Seymour
80 Laetitia Casta
80 Karen Mulder
80 Daniela Peštová ~ daniela pestova
100 Jac Jagaciak
100 Kate Grigorieva
100 Chandra North
100 Inés Rivero ~ ines rivero
''', dict='people', nope={'Kylie Jenner': "that's KENDALL's sister!! (Kylie never walked)",
                          'Harry Styles': 'he SANG at the 2017 show!! (but not a model)', 'Taylor Swift': 'she sang at it (2013)!! not a model'}),
    ]

    D['2026-12-15'] = [
        songs_q('zayn', 'name a 1D bonus track (not on the standard album)', "that's on the standard {album}!!", BONUS,
                top={'Moments': 10, 'Half a Heart': 25, 'Still the One': 25, 'Act My Age': 40, 'Wolves': 40,
                     'Once in a Lifetime': 40, 'Change Your Ticket': 40, 'Stand Up': 40, "She's Not Afraid": 40, 'A.M.': 40,
                     'One Way or Another (Teenage Kicks)': 60},
                credit=lambda s: f"{s['album']} · {s['edition']}"),
        own('liam', 'name a Justin Bieber song', 'hmm... is that a Bieber song??', BIEBER, dict='songs',
            dictLine="that's {by}, not Bieber!!",
            nope={'Night Changes': "that's 1D!! not Bieber", 'Story of My Life': "that's 1D!! not Bieber",
                  'Drag Me Down': "that's 1D!! not Bieber"}),
        own('louis', 'name a 1D ship name', 'never heard of that ship!!', '''
10 Larry ~ larry stylinson; stylinson | Harry + Louis (the big one)
25 Ziam ~ ziam mayne | Zayn + Liam
25 Narry ~ narry storan | Niall + Harry
25 Haylor | Harry + Taylor Swift
40 Nouis | Niall + Louis
40 Lilo ~ paynlinson | Liam + Louis
40 Zouis | Zayn + Louis
40 Zarry | Zayn + Harry
40 Niam | Niall + Liam
40 Zerrie | Zayn + Perrie Edwards
40 Zigi | Zayn + Gigi Hadid
40 Elounor | Eleanor Calder + Louis
40 OT5 ~ ot 5 | all five!!
60 Ziall | Zayn + Niall
60 OT4 ~ ot 4 | all four
80 Lirry | Liam + Harry
''', nope={'Brangelina': 'wrong fandom!!', 'Bennifer': 'wrong fandom!!', 'Larrie': 'so close!! it\'s "Larry"'}),
        own('niall', 'name a coach on The Voice US', 'never a coach on The Voice US!!', '''
10 Blake Shelton ~ blake
25 Adam Levine ~ adam
25 Kelly Clarkson
25 Gwen Stefani ~ gwen
25 Niall Horan ~ niall | NIALL!! won all 3 of his seasons
40 Christina Aguilera ~ christina; xtina
40 John Legend
40 Ariana Grande ~ ariana
40 Miley Cyrus ~ miley
40 Shakira
40 Nick Jonas
60 Usher
60 Pharrell Williams ~ pharrell
60 CeeLo Green ~ cee lo green; cee lo
60 Alicia Keys
60 Jennifer Hudson ~ j hud; jhud
60 Camila Cabello ~ camila
60 Chance the Rapper ~ chance
60 Reba McEntire ~ reba
60 Michael Bublé ~ michael buble; buble
60 Snoop Dogg ~ snoop
80 Dan + Shay ~ dan and shay; dan & shay
80 Kelsea Ballerini
80 Queen Latifah
80 Joe Jonas | coming soon (season 31)
100 Riley Green
''', dict='people', nope={'Simon Cowell': 'wrong show!! (X Factor / AGT)', 'Carson Daly': "he's the HOST!! not a coach",
                          'Louis Tomlinson': 'close!! Louis judged The X Factor, Niall did The Voice',
                          'Sharon Osbourne': 'wrong show!! (X Factor)', 'Paula Abdul': 'wrong show!! (American Idol / X Factor USA)'}),
        own('harry', 'name a member of the royal family', 'not a royal!!', '''
10 Queen Elizabeth II ~ the queen; queen elizabeth; elizabeth ii; queen elizabeth 2; elizabeth | 1D sang for her at the Royal Variety, 2012!!
25 King Charles III ~ charles; king charles; prince charles; charles iii; king charles 3
25 Prince William ~ william; prince of wales; william prince of wales | watched 1D at the Royal Variety, 2014
25 Catherine, Princess of Wales ~ kate; kate middleton; catherine; princess catherine; princess kate | watched 1D at the Royal Variety, 2014
25 Prince Harry ~ harry; duke of sussex; prince harry duke of sussex | the OTHER Harry!!
25 Meghan Markle ~ meghan; duchess of sussex; meghan duchess of sussex
25 Princess Diana ~ diana; lady di; diana spencer; princess di
40 Queen Camilla ~ camilla; camilla parker bowles
40 Prince George ~ george
40 Princess Charlotte ~ charlotte
40 Prince Louis ~ louis | a LOUIS!!
40 Prince Philip ~ philip; duke of edinburgh
40 Princess Anne ~ anne; princess royal
60 Prince Andrew ~ andrew; andrew mountbatten-windsor; andrew mountbatten windsor
60 Prince Edward ~ edward
60 Princess Beatrice ~ beatrice
60 Princess Eugenie ~ eugenie
60 Zara Tindall ~ zara; zara phillips
60 Prince Archie ~ archie
60 Princess Lilibet ~ lilibet; lili
60 Princess Margaret ~ margaret
60 Queen Victoria ~ victoria | a bit before 1D's time
60 The Queen Mother ~ queen mother; queen mum; the queen mum
80 Mike Tindall
80 Peter Phillips
80 Sophie, Duchess of Edinburgh ~ sophie; sophie wessex; duchess of edinburgh
80 Lady Louise Windsor ~ lady louise
80 King George VI ~ george vi; george 6
80 Henry VIII ~ henry 8; king henry viii | WAY before 1D's time
100 James, Earl of Wessex ~ james; earl of wessex
100 Prince Michael of Kent
100 King Edward VIII ~ edward viii
''', dict='people', nope={'Harry Styles': 'royalty, yes. royal family, no!!', 'Kate Moss': 'wrong Kate!!'}),
    ]
    return D


TAYLOR = '''
10 Love Story
25 Shake It Off
25 Blank Space
25 You Belong with Me
25 Anti-Hero ~ antihero
25 Cruel Summer
25 Style | rumoured to be about Harry!!
40 Out of the Woods | rumoured to be about Harry!!
40 I Knew You Were Trouble
40 We Are Never Ever Getting Back Together ~ we are never getting back together; wanegbt
40 Bad Blood
40 Look What You Made Me Do ~ lwymmd
40 Wildest Dreams
40 Delicate
40 Lover
40 Cardigan
40 All Too Well
40 22
40 Enchanted
40 Mine
40 Fifteen
40 Teardrops on My Guitar
40 Our Song
40 Red
40 Willow
40 Karma
40 Fortnight
40 The Fate of Ophelia ~ fate of ophelia
40 Me! ~ me
40 You Need to Calm Down
40 Back to December
40 Mean
40 Fearless
40 White Horse
40 Exile
40 August
40 Betty
40 Lavender Haze
40 Bejeweled
40 Getaway Car
40 Champagne Problems
40 The Man
40 ...Ready for It? ~ ready for it
40 End Game
40 I Don't Wanna Live Forever ~ i dont want to live forever | with ZAYN!! (2016)
40 Everything Has Changed | with Ed Sheeran
40 Snow on the Beach
40 Is It Over Now?
40 Opalite
40 Elizabeth Taylor
60 Gorgeous
60 Paper Rings
60 Cornelia Street
60 Daylight
60 New Romantics
60 Welcome to New York
60 State of Grace
60 Begin Again
60 Sparks Fly
60 Speak Now
60 Long Live
60 Picture to Burn
60 Tim McGraw
60 Should've Said No
60 Clean
60 Wonderland
60 How You Get the Girl
60 I Know Places
60 I Wish You Would
60 All You Had to Do Was Stay
60 This Love
60 Call It What You Want
60 Don't Blame Me
60 Dress
60 King of My Heart
60 New Year's Day
60 Dancing with Our Hands Tied
60 I Did Something Bad
60 So It Goes...
60 This Is Why We Can't Have Nice Things
60 The Archer
60 London Boy
60 Death by a Thousand Cuts
60 Miss Americana & the Heartbreak Prince
60 False God
60 I Forgot That You Existed
60 I Think He Knows
60 The 1
60 My Tears Ricochet
60 Mirrorball
60 Seven
60 Invisible String
60 Illicit Affairs
60 Mad Woman
60 Epiphany
60 Peace
60 Hoax
60 The Last Great American Dynasty
60 Gold Rush
60 'Tis the Damn Season ~ tis the damn season
60 Tolerate It
60 No Body, No Crime
60 Happiness
60 Dorothea
60 Coney Island
60 Ivy
60 Cowboy like Me
60 Long Story Short
60 Marjorie
60 Evermore
60 Mr. Perfectly Fine
60 You All Over Me
60 Nothing New
60 I Bet You Think About Me
60 Message in a Bottle
60 Maroon
60 Midnight Rain
60 Question...?
60 Vigilante Shit
60 Mastermind
60 You're on Your Own, Kid ~ youre on your own kid
60 Sweet Nothing
60 Would've, Could've, Should've ~ wouldve couldve shouldve
60 Hits Different
60 You're Losing Me
60 Now That We Don't Talk
60 Say Don't Go
60 'Slut!' ~ slut
60 Suburban Legends
60 Down Bad
60 So Long, London ~ so long london
60 But Daddy I Love Him
60 Florida!!! ~ florida
60 Guilty as Sin?
60 Who's Afraid of Little Old Me?
60 I Can Do It with a Broken Heart
60 The Smallest Man Who Ever Lived
60 The Alchemy
60 Clara Bow
60 The Black Dog
60 The Tortured Poets Department ~ tortured poets department; ttpd
60 Father Figure
60 Wood
60 Eldest Daughter
60 Ruin the Friendship
60 Actually Romantic
60 Wi$h Li$t ~ wish list
60 Cancelled! ~ cancelled
60 Honey
60 The Life of a Showgirl ~ life of a showgirl
60 Christmas Tree Farm
80 The Best Day
80 Change
80 Breathe
80 Hey Stephen
80 Forever & Always ~ forever and always
80 You're Not Sorry
80 The Way I Loved You
80 Tell Me Why
80 Jump Then Fall
80 Untouchable
80 Superstar
80 The Other Side of the Door
80 Dear John
80 Haunted
80 Innocent
80 Last Kiss
80 Ours
80 The Story of Us ~ story of us
80 Superman
80 Never Grow Up
80 Better than Revenge
80 If This Was a Movie
80 Today Was a Fairytale
80 Safe & Sound ~ safe and sound
80 Eyes Open
80 Holy Ground
80 I Almost Do
80 The Lucky One
80 The Moment I Knew
80 Sad Beautiful Tragic
80 Starlight
80 Stay Stay Stay
80 Treacherous
80 Girl at Home
80 Come Back... Be Here ~ come back be here
80 Ronan
80 Sweeter than Fiction
80 Highway Don't Care
80 You Are in Love
80 Beautiful Ghosts
80 It's Nice to Have a Friend
80 Afterglow
80 Soon You'll Get Better
80 Only the Young
80 Closure
80 It's Time to Go
80 Right Where You Left Me
80 Renegade
80 Gasoline
80 Run
80 That's When
80 The Very First Night
80 We Were Happy
80 Don't You
80 Forever Winter
80 Bye Bye Baby
80 Labyrinth
80 Paris
80 Glitch
80 High Infidelity
80 Bigger Than the Whole Sky
80 The Great War
80 Dear Reader
80 Electric Touch
80 Timeless
80 When Emma Falls in Love
80 I Can See You
80 Foolish One
80 Castles Crumbling
80 All of the Girls You Loved Before
80 The Alcott
80 My Boy Only Breaks His Favorite Toys
80 Fresh Out the Slammer
80 Loml
80 I Can Fix Him (No Really I Can)
80 I Hate It Here
80 I Look in People's Windows
80 The Prophecy
80 Cassandra
80 Peter
80 The Bolter
80 Robin
80 The Manuscript
80 The Albatross
80 Chloe or Sam or Sophia or Marcus
80 How Did It End?
80 So High School
80 Thank You Aimee
80 Imgonnagetyouback
80 Us
80 Carolina
80 Babe
80 Both of Us
80 Two Is Better Than One
80 Half of My Heart
80 Birch
80 Big Star
80 September
80 Macavity
80 Patient Zero
80 Cleveland!
80 Pink Clouding
80 Babylon
80 I Knew It I Knew You
100 Cold as You
100 Stay Beautiful
100 Mary's Song (Oh My My My) ~ marys song
100 Tied Together with a Smile
100 The Outside
100 A Place in This World
100 Invisible
100 A Perfectly Good Heart
100 I'm Only Me When I'm with You
100 Christmases When You Were Mine
100 Christmas Must Be Something More
100 Beautiful Eyes
100 I Heart ?
100 American Girl
100 Crazier
100 Come in with the Rain
100 Breathless
100 Bette Davis Eyes
100 The Last Time
100 Hold On
'''

COUNTIES = '\n'.join(
    f"{p} {name} ~ county {name.lower()}; co {name.lower()}; co. {name.lower()}{extra}"
    for p, name, extra in [
        (10, 'Dublin', ''), (25, 'Cork', ''), (25, 'Galway', ''), (25, 'Kerry', ''),
        (40, 'Westmeath', ' | NIALL\'S COUNTY!! ♥ (Mullingar)'),
        (40, 'Kildare', ''), (40, 'Limerick', ''), (40, 'Wicklow', ''), (40, 'Donegal', ''), (40, 'Mayo', ''), (40, 'Clare', ''),
        (40, 'Antrim', ' | Northern Ireland'), (40, 'Kilkenny', ''), (40, 'Waterford', ''), (40, 'Tipperary', ' ~ tipp'),
        (60, 'Meath', ''), (60, 'Wexford', ''), (60, 'Sligo', ''), (60, 'Louth', ''), (60, 'Roscommon', ''),
        (60, 'Down', ' | Northern Ireland'), (60, 'Armagh', ' | Northern Ireland'), (60, 'Tyrone', ' | Northern Ireland'),
        (60, 'Derry', '; londonderry; county londonderry | Northern Ireland'),
        (80, 'Laois', ''), (80, 'Offaly', ''), (80, 'Longford', ''), (80, 'Leitrim', ''), (80, 'Cavan', ''),
        (80, 'Monaghan', ''), (80, 'Carlow', ''), (80, 'Fermanagh', ' | Northern Ireland'),
    ]).replace(' ~ tipp', '; tipp')

BIEBER = '''
10 Baby | with Ludacris (2010)
25 Sorry
25 Love Yourself
25 What Do You Mean? ~ what do you mean
25 Peaches
25 Despacito ~ despacito remix | the remix, with Luis Fonsi & Daddy Yankee (2017)
40 Boyfriend
40 Never Say Never
40 Stay | with The Kid Laroi (2021)
40 Yummy
40 Ghost
40 Beauty and a Beat
40 As Long as You Love Me
40 One Time
40 One Less Lonely Girl
40 Somebody to Love
40 Mistletoe
40 Where Are Ü Now ~ where are u now | with Jack Ü (Skrillex & Diplo)
40 Let Me Love You | with DJ Snake
40 Cold Water | with Major Lazer
40 I Don't Care | with Ed Sheeran
40 10,000 Hours ~ 10000 hours; ten thousand hours | with Dan + Shay
40 Intentions
40 Holy
40 Anyone
40 Lonely
40 Company
40 Purpose
40 Eenie Meenie
40 U Smile
40 Stuck with U | with Ariana Grande
40 Monster | with Shawn Mendes
40 I'm the One ~ im the one | with DJ Khaled & friends
40 Daisies
60 Favorite Girl
60 Down to Earth
60 Love Me
60 First Dance
60 Bigger
60 Never Let You Go
60 Runaway Love
60 Stuck in the Moment
60 Overboard
60 Up
60 That Should Be Me
60 Pray
60 All I Want for Christmas Is You ~ all i want for christmas | with Mariah Carey!!
60 Santa Claus Is Coming to Town
60 Drummer Boy
60 Fa La La
60 All Around the World
60 Right Here
60 Die in Your Arms
60 Believe
60 Catching Feelings
60 Take You
60 Fall
60 Thought of You
60 One Love
60 Be Alright
60 Heartbreaker
60 All That Matters
60 Hold Tight
60 Recovery
60 Bad Day
60 All Bad
60 Confident
60 Roller Coaster
60 Change Me
60 Mark My Words
60 I'll Show You
60 No Pressure
60 No Sense
60 The Feeling
60 Life Is Worth Living
60 Children
60 Habitual
60 Forever
60 Changes
60 Get Me
60 Running Over
60 Second Emotion
60 E.T.A.
60 2 Much
60 Deserve You
60 As I Am
60 Off My Face
60 Unstable
60 Die for You
60 Hold On
60 Somebody
60 Love You Different
60 Loved by You
60 Yukon
60 First Place
60 Love Song
60 Speed Demon
60 Bad Honey
60 No Brainer | with DJ Khaled
80 Only Thing I Ever Get for Christmas
80 Christmas Eve
80 All I Want Is You
80 Home This Christmas
80 Silent Night
80 The Christmas Song
80 Christmas Love
80 Someday at Christmas
80 Kiss and Tell
80 Common Denominator
80 Out of Town Girl
80 She Don't Like the Lights
80 Maria
80 Fairytale
80 PYD
80 Backpack
80 What's Hatnin'
80 Swap It Out
80 Memphis
80 Been You
80 Get Used to It
80 We Are
80 Trust
80 All in It
80 All Around Me
80 Come Around Me
80 Available
80 Take It Out on Me
80 Confirmation
80 That's What Love Is
80 At Least for Now
80 MLK Interlude
80 Lifetime
80 There She Go
80 Hailey
80 All I Can Take
80 Go Baby
80 Things You Do
80 Butterflies
80 Way It Is
80 Walking Away
80 Devotion
80 Sweet Spot
80 405
80 Swag
80 Zuma House
80 Too Long
80 Better Man
80 I Do
80 I Think You're Special
80 Mother in You
80 Eye Candy
80 Witchya
80 Don't Wanna
80 Everything Hallelujah
80 Story of God
100 Flatline
100 Alone
100 Hit the Ground
100 The Most
100 Just Like Them
100 Hey Girl
100 Red Eye
100 Angels Speak
100 Name
100 Know No Better
100 Wish You Would
100 I Can't Be Myself
'''
