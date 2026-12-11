"""Quizzes #8–#11: Wed 12/16 – Sat 12/19."""
import re
from lib import own, songs_q, solo_q, solo_by, rows, nwords
import lib


def days():
    D = {}
    UAN = [s['title'] for s in lib.CAT['songs'] if s['album'] == 'Up All Night']
    D['2026-12-16'] = [
        songs_q('niall', 'name a song from Up All Night', "that's on {album}!!", UAN,
                top={'What Makes You Beautiful': 10, 'One Thing': 25, 'Gotta Be You': 25, 'More Than This': 40, 'Up All Night': 40,
                     'Moments': 40, 'Tell Me a Lie': 40, 'I Wish': 40, 'Taken': 40, 'Stole My Heart': 40, 'Save You Tonight': 40}),
        solo_q('liam', 'name a Liam Payne solo song', "that's {artist}, not Liam!!", solo_by('Liam Payne'),
               top={'Strip That Down': 10, 'For You': 25, 'Familiar': 25, 'Get Low': 40, 'Bedroom Floor': 40, 'Polaroid': 40,
                    'Teardrops': 40, 'All I Want (For Christmas)': 40, 'Stack It Up': 40, 'First Time': 40}),
        own('harry', 'name a famous Harry (not Styles!)', "hmm... not a famous Harry we know!!", '''
10 Harry Potter ~ potter
25 Prince Harry ~ duke of sussex
25 Harry Kane
40 Harry Houdini ~ houdini
40 Harry Truman ~ harry s truman; truman
40 Harry Connick Jr. ~ harry connick; harry connick jr
40 Harry Maguire
40 Harry Judd | McFly's drummer!!
40 Harry Osborn | Spider-Man's best friend
60 Harry Hill
60 Harry Redknapp
60 Harry Belafonte
60 Harry Melling | Dudley in Harry Potter!!
60 Harry Enfield
60 Harry Nilsson ~ nilsson
60 Harry Shum Jr. ~ harry shum
60 Harry Winston | the jeweller
60 Harry Lewis ~ w2s | the Sidemen
60 Harry Jowsey | Too Hot to Handle
60 Dirty Harry ~ harry callahan
80 Harry Wormwood | Matilda's dad!! (♪ Matilda)
80 Harry Burns | When Harry Met Sally
80 Harry Hart | Kingsman
80 Harry Dean Stanton
80 Harry Shearer
80 Harry Hamlin
80 Harry Chapin
80 Harry Kewell
80 Harry Winks
80 Harry Lloyd
80 Harry Lennix
80 Harry Mack
80 Harry Selfridge ~ selfridge
80 Harry Ramsden
80 Harry Secombe
100 Harry Treadaway
100 Harry Hole
100 Harry Dresden
100 Harry Bosch
100 Harry Lime
100 Harry Goldenblatt
100 Harry Gregson-Williams
100 Harry Corbett
100 Harry Vardon
100 Harry McVeigh
''', dict='people', nope={'Harry Styles': 'we said NOT Styles!! (nice try)', 'Harry': 'first AND last name pls!!',
                          'Harry Edward Styles': 'we said NOT Styles!! (nice try)'}),
        own('zayn', 'name a member of Little Mix, 5SOS, The Wanted or JLS', "not in Little Mix, 5SOS, The Wanted or JLS!!", '''
10 Perrie Edwards ~ perrie | Little Mix · was engaged to Zayn!!
25 Jesy Nelson ~ jesy | Little Mix
25 Jade Thirlwall ~ jade | Little Mix
25 Leigh-Anne Pinnock ~ leigh anne; leigh-anne; leigh anne pinnock | Little Mix
25 Luke Hemmings ~ luke | 5SOS
40 Michael Clifford | 5SOS
40 Calum Hood ~ calum | 5SOS
40 Ashton Irwin ~ ashton | 5SOS
40 Max George | The Wanted
40 Nathan Sykes ~ nathan | The Wanted
40 Aston Merrygold ~ aston | JLS
40 Marvin Humes ~ marvin | JLS
60 Tom Parker | The Wanted
60 Siva Kaneswaran ~ siva | The Wanted
60 Jay McGuiness | The Wanted
60 JB Gill ~ jb | JLS
60 Oritsé Williams ~ oritse; oritse williams | JLS
''', dict='people', nope={'Harry Judd': "that's McFly!!", 'Tom Fletcher': "that's McFly!! (he co-wrote 1D songs tho)",
                          'Danny Jones': "that's McFly!!", 'Dougie Poynter': "that's McFly!!", 'Matt Willis': "that's Busted!!",
                          'James Bourne': "that's Busted!!", 'Cher Lloyd': "solo!! (X Factor 2010, with 1D)"}),
        own('louis', 'name an English county', 'not an English county!!', ENG_COUNTIES, dict='cities',
            nope={'London': 'a city!! try "Greater London"', 'Manchester': 'a city!! try "Greater Manchester"',
                  'Liverpool': 'a city!! it\'s in Merseyside', 'Birmingham': 'a city!! it\'s in the West Midlands',
                  'Doncaster': "Louis's town!! which county is it in?", 'Holmes Chapel': "Harry's village!! which county is it in?",
                  'Bradford': "Zayn's city!! which county is it in?", 'Wolverhampton': "Liam's city!! which county is it in?",
                  'Fife': "that's in Scotland!!", 'Aberdeenshire': "that's in Scotland!!", 'Ayrshire': "that's in Scotland!!",
                  'Gwynedd': "that's in Wales!!", 'Powys': "that's in Wales!!", 'Pembrokeshire': "that's in Wales!!",
                  'Westmeath': "that's Niall's IRISH county!! we need English", 'Antrim': "that's Northern Ireland!!"}),
    ]

    ONE = [s['title'] for s in lib.CAT['songs'] if nwords(s['title']) == 1]
    D['2026-12-17'] = [
        songs_q('liam', 'name a 1D song with a ONE-word title', "that's {words} words!!", ONE,
                top={'History': 10, 'Perfect': 25, 'Diana': 40, 'Olivia': 40, 'Infinity': 40, '18': 40, 'Fireproof': 40,
                     'Moments': 40, 'Strong': 40, 'Happily': 40}),
        own('niall', 'name an Ed Sheeran song', 'hmm... is that an Ed Sheeran song??', ED, dict='songs', dictLine="that's {by}, not Ed!!",
            nope={'Little Things': 'Ed WROTE it, but 1D sang it!! so close', 'Moments': 'Ed WROTE it, but 1D sang it!! so close',
                  'Over Again': 'Ed co-wrote it, but 1D sang it!! so close', 'Love Yourself': "Ed co-wrote it, but it's Bieber's!!",
                  'Night Changes': "that's 1D!! not Ed"}),
        own('louis', "name ANYONE who's been on The X Factor UK (contestant, judge or host)",
            "hmm... not on The X Factor UK that we know of!!", xfactor(), dict='people',
            nope={'Louis': 'which Louis?? Tomlinson or Walsh!!', 'Paula Abdul': "that's X Factor USA!!", 'L.A. Reid': "that's X Factor USA!!",
                  'Demi Lovato': "that's X Factor USA!!", 'Britney Spears': "that's X Factor USA!!", 'Fifth Harmony': "that's X Factor USA!!",
                  'Ed Sheeran': 'nope!! he auditioned for Britannia High instead', 'Adele': 'nope, never on the show!!'}),
        own('zayn', 'name a movie or TV show one of the boys was in', "hmm... none of the boys were in that!!", '''
10 The X Factor ~ x factor; the x factor uk | where it all began (2010)
25 This Is Us ~ one direction this is us; 1d this is us | 1D's movie (2013)
25 Dunkirk | Harry, 2017
25 Don't Worry Darling ~ dont worry darling | Harry, 2022
40 My Policeman | Harry, 2022
40 Eternals | Harry, as Eros (2021)
40 iCarly ~ icarly igo one direction | "iGo One Direction" (2012)
40 Saturday Night Live ~ snl | 1D in 2012–14, and Harry hosted (2019, 2026)
40 The Voice ~ the voice us | Niall was a coach!!
60 Sesame Street | "What Makes U Useful" (2014)
60 Family Guy | Louis and Liam voiced themselves (2016)
60 Ron's Gone Wrong ~ rons gone wrong | Liam (voice cameo, 2021)
60 10 Lives ~ ten lives | Zayn (voice, 2024)
60 Where We Are: The Concert Film ~ where we are concert film; where we are | 1D, 2014
60 America's Got Talent ~ agt; americas got talent | Louis guest-judged (2016)
60 All of Those Voices | Louis's documentary (2023)
60 Building the Band | Liam (Netflix, 2025)
60 One Night in Manchester ~ harry styles one night in manchester | Harry (Netflix, 2026)
80 A Year in the Making ~ one direction a year in the making | 1D (2011)
80 Up All Night: The Live Tour ~ up all night the live tour | 1D (2012)
80 One Direction: The TV Special ~ the tv special | NBC, 2014
80 Waterloo Road | Louis was an extra!! (2006)
80 Fat Friends | Louis was an extra!! (2005)
80 The Voice Australia | Niall was a mentor (2018)
80 Celebrity Gogglebox ~ gogglebox | Niall (2016), Louis & Liam (2018)
80 Homecoming: The Road to Mullingar ~ the road to mullingar; homecoming | Niall (2022)
80 Jonas Brothers Family Roast ~ jonas brothers roast | Niall (2021)
80 Harry Styles: Behind the Album ~ behind the album | Harry (2017)
100 If I Had You | Louis, as an extra (2006 TV film)
100 Straight Talking ~ ant middleton and liam payne straight talking | Liam (2019)
100 One Night Only in New York | Harry (Apple Music, 2022)
''', nope={'Kraven the Hunter': "that's just his song in it!! (Sign of the Times)", 'Happy Together': "Harry produced it, he's not in it!!",
           'The Late Late Show': 'talk shows get their own day!!', 'Ellen': 'talk shows get their own day!!',
           'The Ellen DeGeneres Show': 'talk shows get their own day!!', 'The Tonight Show': 'talk shows get their own day!!',
           'Carpool Karaoke': 'talk shows get their own day!!', 'Doctor Who': 'not yet!! (petition for Harry as the Doctor)'}),
        own('harry', 'name a fashion brand', 'hmm... not a fashion brand we know!!', '''
10 Gucci | Harry was the face of it!! (+ his HA HA HA collab)
25 Chanel
25 Louis Vuitton ~ lv | a LOUIS!!
25 Prada
25 Dior ~ christian dior
25 Nike
40 Versace | Zayn designed a Versus Versace line!!
40 Zara
40 H&M ~ h and m; hm
40 Balenciaga
40 Burberry
40 Adidas
40 Calvin Klein ~ ck
40 Ralph Lauren ~ polo ralph lauren; polo
40 Hermès ~ hermes
40 Fendi
40 Givenchy
40 Saint Laurent ~ ysl; yves saint laurent
40 Tommy Hilfiger ~ tommy
40 Valentino
40 Armani ~ giorgio armani; emporio armani
40 Dolce & Gabbana ~ dolce and gabbana; d&g; dolce gabbana
60 Supreme
60 Off-White ~ off white
60 Michael Kors
60 Coach
60 Kate Spade
60 Topshop
60 Primark
60 Uniqlo
60 Gap
60 Levi's ~ levis
60 Converse
60 Vans
60 Puma
60 Lacoste
60 Moschino
60 Balmain
60 Alexander McQueen ~ mcqueen
60 Vivienne Westwood | a VIVIENNE!!
60 Stella McCartney
60 Victoria Beckham
60 Miu Miu
60 Bottega Veneta ~ bottega
60 Loewe
60 Celine
60 Marc Jacobs
60 Tom Ford
60 Diesel
60 Guess
60 Abercrombie & Fitch ~ abercrombie; abercrombie and fitch
60 Hollister
60 American Eagle
60 Urban Outfitters
60 ASOS
60 Shein
60 Hugo Boss ~ boss
60 Dr. Martens ~ doc martens; dr martens
60 Timberland
60 Reebok
60 New Balance
60 Lululemon
60 Skims
80 Jacquemus
80 Paul Smith
80 Ted Baker
80 Mulberry
80 Comme des Garçons ~ comme des garcons; cdg
80 Maison Margiela ~ margiela
80 Rick Owens
80 Oscar de la Renta
80 Carolina Herrera
80 Moncler
80 Stone Island
80 Golden Goose
80 Brandy Melville
80 Fashion Nova
80 JW Anderson ~ j.w. anderson | made Harry's famous patchwork cardigan!!
80 Pleasing | HARRY'S OWN BRAND ♥
80 Giuseppe Zanotti | Zayn designed shoes with them!!
100 Harris Reed | designed Harry's iconic looks!!
''', dict='people', nope={'Harry Styles': "he's an icon, not a brand!! (ok fine, he's both)", 'Fenty': 'Fenty Beauty is makeup!! but Savage X Fenty... ok, try that'}),
    ]

    NIALL_L = [s['title'] for s in lib.CAT['songs'] if s['title'][0].upper() in 'NIAL']
    FINE = [s for s in lib.CAT['solo'] if s['album'] == 'Fine Line']
    D['2026-12-18'] = [
        songs_q('niall', 'name a 1D song that starts with a letter in N·I·A·L·L', "{first} isn't in NIALL!!", NIALL_L,
                top={'Night Changes': 10, 'Little Things': 25, "Live While We're Young": 25, 'Last First Kiss': 40,
                     'Little Black Dress': 40, 'Little White Lies': 40, 'Love You Goodbye': 40, 'Long Way Down': 40, 'No Control': 40,
                     'I Wish': 40, 'Infinity': 40, 'If I Could Fly': 40}),
        solo_q('harry', 'name a song from Fine Line', "that's on {album}!!", FINE,
               top={'Watermelon Sugar': 10, 'Adore You': 25, 'Golden': 25, 'Falling': 25, 'Lights Up': 40,
                    'Treat People with Kindness': 40, 'Fine Line': 40, 'Cherry': 40, 'Sunflower, Vol. 6': 60, 'She': 60,
                    'Canyon Moon': 60, 'To Be So Lonely': 60}),
        own('zayn', 'name a word that rhymes with "Heart"', "hmm... that doesn't rhyme with Heart!!", '''
10 Start
25 Art
25 Part
25 Apart
25 Smart
25 Cart
25 Dart
25 Chart
25 Fart | lol
40 Tart
40 Mart
40 Kart ~ go kart; go-kart
40 Restart
40 Depart
40 Sweetheart
40 Hart | like Kevin Hart
40 Shopping cart
60 Impart
60 Counterpart
60 Upstart
60 Braveheart
60 Walmart
60 Jumpstart ~ jump start
60 Head start ~ headstart
60 Mozart
60 Outsmart
60 Bart | like Bart Simpson
60 Quart
80 Rampart
80 Kmart ~ k mart
80 Bogart
80 Flowchart ~ flow chart
80 Pie chart
80 Body part
80 Spare part
80 Street smart
100 Dispart
''', nope={'Heart': "nice try!! that's the word itself", 'Half a Heart': "that's a 1D song!! (a great one)",
           'Stole My Heart': "that's a 1D song!!", 'Hurt': 'close!! but not quite', 'Harder': 'close!! but not quite'}),
        own('liam', 'name a Kardashian or Jenner', 'not a Kardashian or Jenner!!', '''
10 Kim Kardashian ~ kim
25 Kylie Jenner ~ kylie
25 Kendall Jenner ~ kendall | dated Harry!!
25 Khloé Kardashian ~ khloe; khloe kardashian
25 Kourtney Kardashian ~ kourtney
25 Kris Jenner ~ kris; momager
40 Caitlyn Jenner ~ caitlyn; bruce jenner
40 Rob Kardashian ~ rob
40 North West ~ north
40 Stormi Webster ~ stormi
60 Robert Kardashian ~ robert kardashian sr | their dad
60 True Thompson ~ true
60 Penelope Disick ~ penelope
60 Mason Disick ~ mason
60 Reign Disick ~ reign
60 Saint West ~ saint
60 Chicago West ~ chicago
60 Psalm West ~ psalm
60 Dream Kardashian ~ dream
60 Brody Jenner ~ brody
60 Scott Disick ~ scott; lord disick | honorary!!
60 Travis Barker | married in!!
80 Aire Webster ~ aire
80 Tatum Thompson ~ tatum
80 Rocky Thirteen Barker ~ rocky barker; rocky
80 Brandon Jenner ~ brandon
100 Burt Jenner
100 Casey Jenner
''', dict='people', nope={'Kanye West': 'an EX-in-law!! not a Kardashian', 'Travis Scott': 'not married in!! (Stormi\'s dad tho)',
                          'Tristan Thompson': 'not married in!!', 'Lamar Odom': 'an ex!!', 'Hailey Bieber': 'close friends, not family!!',
                          'Kim Possible': 'lol. no.'}),
        own('louis', 'name a stadium, arena or theatre where 1D played a concert', "hmm... no 1D concert there that we know of!!", VENUES,
            nope={'Hollywood Bowl': 'never played there!!', 'Red Rocks': 'never played there!!',
                  'Glastonbury': 'never played it :(', 'Coachella': 'never played it as 1D!! (Harry did, 2022)',
                  'Old Trafford': "that's for football!! (they played the Etihad)", 'Anfield': 'never played there!!',
                  'Yankee Stadium': 'never played there!!', 'Dodger Stadium': 'never played there!! (Harry did tho)'}),
    ]

    SINGLES = [s['title'] for s in lib.CAT['songs'] if s['single']]
    FEAT = [s for s in lib.CAT['solo'] if s.get('feat')]
    D['2026-12-19'] = [
        songs_q('louis', 'name a 1D single', "that wasn't a single!!", SINGLES,
                top={'What Makes You Beautiful': 10, 'Story of My Life': 25, 'Best Song Ever': 25, 'Night Changes': 25,
                     'Drag Me Down': 25, 'Gotta Be You': 60, 'More Than This': 60, 'One Way or Another (Teenage Kicks)': 40},
                credit=lambda s: f"single, {s['single']} · {s['album']}",
                nope={'Fireproof': 'a free download, not a single!! (so close)'}),
        solo_q('zayn', 'name a solo song with a featured artist (by OR featuring one of the boys)', 'no featured artist on that one!!', FEAT,
               top={'Dusk Till Dawn': 10, "I Don't Wanna Live Forever": 25, 'Strip That Down': 25, 'For You': 40, 'Seeing Blind': 40,
                    'Back to You': 40, 'Polaroid': 40, 'Get Low': 40, 'Familiar': 40, 'Still Got Time': 40, 'A Whole New World': 40,
                    'Wrong': 40, 'Eyes Closed': 60}),
        own('harry', 'name an opening act on Love On Tour', "didn't open for Harry on Love On Tour!!", '''
10 Mitski
25 Wet Leg
25 Jessie Ware
25 Arlo Parks
40 Jenny Lewis
40 Wolf Alice
40 Blood Orange
40 Koffee
40 Inhaler
40 Orville Peck
60 Madison Cunningham
60 Madi Diaz
60 Gabriels
60 Ben Harper
60 Annie Mac
60 Mitch Rowland | Harry's own guitarist!!
80 Ny Oh | she plays in Harry's band!!
100 Kamila Govorčin ~ dj kamila; kamila govorcin
100 Anita B Queen
100 Ariza
100 Elin
100 Pauli the PSM
100 Yaffra
''', dict='people', nope={'Lizzo': 'she joined him on stage (Coachella 2022)!! not an opener',
                          'Shania Twain': 'a Coachella duet!! not an opener', 'Stevie Nicks': 'she joined him on stage!! not an opener',
                          'Lizzy McAlpine': "that's Niall's duet!!", 'Jack Harlow': 'nope!!'}),
        own('liam', 'name a member of Girls Aloud, the Spice Girls or the Pussycat Dolls', "not in Girls Aloud, the Spice Girls or the Pussycat Dolls!!", '''
10 Victoria Beckham ~ posh spice; posh; victoria adams | Spice Girls
25 Mel B ~ scary spice; scary; melanie brown | Spice Girls
25 Emma Bunton ~ baby spice; emma | Spice Girls
25 Geri Halliwell ~ ginger spice; ginger; geri; geri horner | Spice Girls
25 Mel C ~ sporty spice; sporty; melanie c; melanie chisholm | Spice Girls
25 Cheryl ~ cheryl cole; cheryl tweedy; cheryl fernandez-versini | Girls Aloud · an X Factor judge in 1D's year!!
25 Nicole Scherzinger ~ nicole | Pussycat Dolls · helped put 1D together at bootcamp!!
40 Nadine Coyle ~ nadine | Girls Aloud
40 Nicola Roberts ~ nicola | Girls Aloud
40 Kimberley Walsh ~ kimberley | Girls Aloud
40 Sarah Harding | Girls Aloud
60 Kimberly Wyatt | Pussycat Dolls
60 Ashley Roberts | Pussycat Dolls
60 Melody Thornton ~ melody | Pussycat Dolls
60 Jessica Sutta | Pussycat Dolls
80 Carmit Bachar ~ carmit | Pussycat Dolls
80 Robin Antin | founded the Pussycat Dolls
''', dict='people', nope={'Victoria': 'which one?? (try her last name!)', 'Mel': 'which Mel?? B or C!!',
                          'Perrie Edwards': "that's Little Mix!!", 'Jesy Nelson': "that's Little Mix!!",
                          'Beyoncé': "that's Destiny's Child!!", 'Kelly Rowland': "that's Destiny's Child!! (and an X Factor judge)"}),
        own('niall', "name an artist who's won the Grammy for Album of the Year", "never won Album of the Year!!", '''
10 Taylor Swift ~ taylor; fearless; 1989; folklore; midnights | Fearless (2010), 1989 (2016), Folklore (2021), Midnights (2024)
25 Harry Styles ~ harry; harrys house; harry's house | Harry's House (2023)!!
25 Adele ~ 21; 25 | 21 (2012), 25 (2017)
25 Billie Eilish ~ billie; when we all fall asleep where do we go | When We All Fall Asleep... (2020)
25 Michael Jackson ~ thriller | Thriller (1984)
25 The Beatles ~ sgt peppers lonely hearts club band; sgt pepper | Sgt. Pepper's (1968)
40 Beyoncé ~ beyonce; cowboy carter | Cowboy Carter (2025)
40 Bruno Mars ~ 24k magic | 24K Magic (2018)
40 Bad Bunny ~ debi tirar mas fotos | Debí Tirar Más Fotos (2026)
40 Kacey Musgraves ~ golden hour | Golden Hour (2019)
40 Jon Batiste ~ we are | We Are (2022)
40 Daft Punk ~ random access memories | Random Access Memories (2014)
40 Norah Jones ~ come away with me | Come Away with Me (2003)
40 Stevie Wonder ~ songs in the key of life; innervisions | 3 times in the '70s!!
40 Fleetwood Mac ~ rumours | Rumours (1978)
40 Whitney Houston ~ the bodyguard | The Bodyguard (1994)
40 Celine Dion ~ falling into you | Falling into You (1997)
40 Alanis Morissette ~ jagged little pill | Jagged Little Pill (1996)
40 Lauryn Hill ~ the miseducation of lauryn hill | The Miseducation of Lauryn Hill (1999)
40 U2 ~ the joshua tree; how to dismantle an atomic bomb | The Joshua Tree (1988), How to Dismantle an Atomic Bomb (2006)
40 George Michael ~ faith | Faith (1989)
60 Mumford & Sons ~ mumford and sons; babel | Babel (2013)
60 Arcade Fire ~ the suburbs | The Suburbs (2011)
60 Beck ~ morning phase | Morning Phase (2015)
60 OutKast ~ speakerboxxx the love below | Speakerboxxx/The Love Below (2004)
60 The Chicks ~ dixie chicks; taking the long way | Taking the Long Way (2007)
60 Santana ~ supernatural | Supernatural (2000)
60 Steely Dan ~ two against nature | Two Against Nature (2001)
60 Ray Charles ~ genius loves company | Genius Loves Company (2005)
60 Bob Dylan ~ time out of mind | Time Out of Mind (1998)
60 Eric Clapton ~ unplugged | Unplugged (1993)
60 Phil Collins ~ no jacket required | No Jacket Required (1986)
60 Paul Simon ~ graceland | Graceland (1987)
60 Simon & Garfunkel ~ simon and garfunkel; bridge over troubled water | Bridge over Troubled Water (1971)
60 Lionel Richie ~ cant slow down | Can't Slow Down (1985)
60 Billy Joel ~ 52nd street | 52nd Street (1980)
60 Frank Sinatra ~ sinatra | 3 times!!
60 Carole King ~ tapestry | Tapestry (1972)
60 John Lennon ~ yoko ono; john lennon and yoko ono; double fantasy | Double Fantasy, with Yoko Ono (1982)
60 Barbra Streisand ~ the barbra streisand album | The Barbra Streisand Album (1964)
60 Toto ~ toto iv | Toto IV (1983)
60 Bonnie Raitt ~ nick of time | Nick of Time (1990)
60 Natalie Cole ~ unforgettable with love | Unforgettable... with Love (1992)
60 Bee Gees ~ saturday night fever | the Saturday Night Fever soundtrack (1979)
80 Herbie Hancock ~ river the joni letters | River: The Joni Letters (2008)
80 Robert Plant ~ alison krauss; raising sand | Raising Sand, with Alison Krauss (2009)
80 Quincy Jones ~ back on the block | Back on the Block (1991)
80 Tony Bennett ~ mtv unplugged | MTV Unplugged (1995)
80 Christopher Cross | Christopher Cross (1981)
80 George Harrison ~ the concert for bangladesh | The Concert for Bangladesh (1973)
80 Glen Campbell ~ by the time i get to phoenix | By the Time I Get to Phoenix (1969)
80 Judy Garland ~ judy at carnegie hall | Judy at Carnegie Hall (1962)
80 Blood, Sweat & Tears ~ blood sweat and tears | Blood, Sweat & Tears (1970)
100 Henry Mancini ~ the music from peter gunn | The Music from Peter Gunn (1959)
100 Stan Getz ~ joao gilberto; getz gilberto | Getz/Gilberto (1965)
100 Bob Newhart ~ the button-down mind of bob newhart | a COMEDY album!! (1961)
100 Vaughn Meader ~ the first family | a comedy album!! (1963)
''', dict='people', nope={'Kendrick Lamar': 'never won Album of the Year (yet)!!', 'Kanye West': 'never won Album of the Year!!',
                          'Eminem': 'never won Album of the Year!!', 'Lady Gaga': 'nominated, never won Album of the Year!!',
                          'Rihanna': 'never won Album of the Year!!', 'Ariana Grande': 'never won Album of the Year!!',
                          'Olivia Rodrigo': 'nominated, never won Album of the Year!!', 'Ed Sheeran': 'never won Album of the Year!!',
                          'One Direction': '1D never got a Grammy nod :(', 'Drake': 'never won Album of the Year!!'}),
    ]
    return D


ENG_COUNTIES = '''
10 Yorkshire | Louis AND Zayn are Yorkshire lads!!
25 Kent
25 Essex
25 Surrey
25 Cornwall
25 Devon
40 Cheshire | HARRY'S county ♥ (Holmes Chapel)
40 South Yorkshire | LOUIS ♥ (Doncaster)
40 West Yorkshire | ZAYN ♥ (Bradford)
40 West Midlands | LIAM ♥ (Wolverhampton)
40 Greater London
40 Greater Manchester
40 Lancashire
40 Norfolk
40 Suffolk
40 Sussex
40 Hampshire
40 Dorset
40 Somerset
40 Merseyside
40 North Yorkshire
60 Worcestershire | Harry was born in Redditch!!
60 East Sussex
60 West Sussex
60 Oxfordshire
60 Cambridgeshire
60 Berkshire
60 Buckinghamshire
60 Hertfordshire
60 Bedfordshire
60 Gloucestershire
60 Wiltshire
60 Derbyshire
60 Nottinghamshire
60 Leicestershire
60 Lincolnshire
60 Staffordshire
60 Shropshire
60 Warwickshire
60 Northamptonshire
60 Northumberland
60 Cumbria
60 Durham ~ county durham; co durham
60 Isle of Wight
60 Tyne and Wear ~ tyne & wear
60 Bristol
80 Herefordshire
80 Rutland | the smallest one!!
80 East Riding of Yorkshire ~ east yorkshire
80 Middlesex | an old one, but it counts!!
80 Cumberland | an old one, but it counts!!
80 Westmorland | an old one, but it counts!!
80 Huntingdonshire | an old one, but it counts!!
'''

ED = '''
10 Shape of You
25 Perfect
25 Thinking Out Loud
25 Photograph
25 The A Team ~ a team
25 Castle on the Hill
25 Bad Habits
40 Shivers
40 Galway Girl
40 Happier
40 Lego House
40 Sing
40 Don't
40 Give Me Love
40 I See Fire
40 Supermarket Flowers
40 Dive
40 Kiss Me
40 Tenerife Sea
40 Afire Love
40 Eyes Closed
40 I Don't Care | with Justin Bieber
40 Beautiful People
40 South of the Border
40 Everything Has Changed | with Taylor Swift
40 Overpass Graffiti
40 2step ~ 2 step; two step
40 Merry Christmas | with Elton John
40 Azizam
40 Bloodstream
40 Drunk
40 Small Bump
40 You Need Me, I Don't Need You ~ you need me i dont need you
40 Celestial
60 Wake Me Up
60 U.N.I. ~ uni
60 Grade 8
60 This
60 The City
60 One
60 I'm a Mess
60 Nina
60 Runaway
60 The Man
60 All of the Stars
60 Take It Back
60 Eraser
60 New Man
60 Hearts Don't Break Around Here
60 What Do I Know?
60 How Would You Feel (Paean) ~ how would you feel
60 Barcelona
60 Nancy Mulligan
60 Bibia Be Ye Ye
60 Save Myself
60 Cross Me
60 Take Me Back to London
60 Best Part of Me
60 Antisocial
60 Remember the Name
60 Blow
60 Tides
60 First Times
60 The Joker and the Queen
60 Leave Your Life
60 Collide
60 Visiting Hours
60 Love in Slow Motion
60 Boat
60 Salt Water
60 Life Goes On
60 Old Phone
60 Sapphire
60 A Little More
60 Camera
60 End Game | Taylor Swift's, with Ed & Future
60 River | Eminem's, with Ed
60 Peru | with Fireboy DML
60 Lay It All on Me | with Rudimental
80 Little Bird
80 Gold Rush
80 Autumn Leaves
80 Sunburn
80 The Parting Glass
80 Shirtsleeves
80 Even My Dad Does Sometimes
80 English Rose
80 Feels
80 Put It All on Me
80 Nothing on You
80 I Don't Want Your Money
80 1000 Nights ~ one thousand nights
80 Way to Break My Heart
80 Stop the Rain
80 Sandman
80 Be Right Now
80 Afterglow
80 Dusty
80 End of Youth
80 Colourblind ~ colorblind
80 Curtains
80 Borderline
80 Spark
80 Vega
80 Sycamore
80 No Strings
80 The Hills of Aberfeldy
80 Magical
80 England
80 Amazing
80 Plastic Bag
80 American Town
80 That's on Me
80 Punchline
80 Opening
80 Symmetry
80 In Other Words
80 Slowly
80 Don't Look Down
80 The Vow
80 For Always
80 Heaven
80 Run | Taylor Swift's, with Ed
80 Fire on Fire
100 Touch and Go
100 Make It Rain
100 Penguins
100 One Life
100 Welcome to the World
100 Wildflowers
100 Stoned
100 Toughest
100 Moving
100 When Will I Be Alright
100 The Day I Was Born
100 Head > Heels ~ head over heels
100 Problems
100 War Game
100 Regrets
100 Skeletons
100 Technicolour
100 Spiral
100 I Don't Wanna Go to Bed
'''

XF_FINALISTS = '''
1|Steve Brookstein 1st; G4 2nd; Tabby Callaghan 3rd; Rowetta Satchell 4th; Cassie Compton 5th; Voices with Soul 6th; 2 to Go 7th; Verity Keays 8th; Roberta Howett 9th
2|Shayne Ward 1st; Andy Abraham 2nd; Journey South 3rd; Brenda Edwards 4th; Chico Slimani 5th; The Conway Sisters 6th; Nicholas Dorsett 7th; Maria Lawson 8th; Chenai Zinyuku 9th; Phillip Magee 10th; 4Tune 11th; Addictiv Ladies 12th
3|Leona Lewis 1st; Ray Quinn 2nd; Ben Mills 3rd; The MacDonald Brothers 4th; Eton Road 5th; Robert Allen 6th; Nikitta Angus 7th; Ashley McKenzie 8th; Kerry McGregor 9th; Dionne Mitchell 10th; 4Sure 11th; The Unconventionals 12th
4|Leon Jackson 1st; Rhydian Roberts 2nd; Same Difference 3rd; Niki Evans 4th; Hope 5th; Beverley Trotman 6th; Alisha Bennett 7th; Andy Williams 8th; Futureproof 9th; Emily Nakanda 10th; Daniel de Bourg 11th; Kimberley Southwick 12th
5|Alexandra Burke 1st; JLS 2nd; Eoghan Quigg 3rd; Diana Vickers 4th; Ruth Lorenzo 5th; Rachel Hylton 6th; Daniel Evans 7th; Laura White 8th; Austin Drage 9th; Scott Bruton 10th; Girlband 11th; Bad Lashes 12th
6|Joe McElderry 1st; Olly Murs 2nd; Stacey Solomon 3rd; Danyl Johnson 4th; Lloyd Daniels 5th; John & Edward 6th; Jamie Archer 7th; Lucie Jones 8th; Rachel Adedeji 9th; Miss Frank 10th; Rikki Loney 11th; Kandy Rain 12th
7|Matt Cardle 1st; Rebecca Ferguson 2nd; Cher Lloyd 4th; Mary Byrne 5th; Wagner 6th; Katie Waissel 7th; Paije Richardson 8th; Aiden Grimshaw 9th; Treyc Cohen 10th; Belle Amie 11th; John Adeleye 12th; Diva Fever 13th; Storm Lee 14th; F.Y.D. 15th; Nicolo Festa 16th
8|Little Mix 1st; Marcus Collins 2nd; Amelia Lily 3rd; Misha B 4th; Janet Devlin 5th; Craig Colton 6th; Kitty Brucknell 7th; Frankie Cocozza 8th; Johnny Robinson 9th; The Risk 10th; Sophie Habibis 11th; Sami Brookes 12th; Nu Vibe 13th; 2 Shoes 14th; James Michael 14th; Jonjo Kerr 14th
9|James Arthur 1st; Jahméne Douglas 2nd; Christopher Maloney 3rd; Union J 4th; Rylan Clark 5th; Ella Henderson 6th; District3 7th; Kye Sones 8th; Lucy Spraggan 9th; Jade Ellis 10th; MK1 11th; Melanie Masson 12th; Carolynne Poole 13th
10|Sam Bailey 1st; Nicholas McDonald 2nd; Luke Friend 3rd; Rough Copy 4th; Tamera Foster 5th; Hannah Barrett 6th; Sam Callahan 7th; Abi Alton 8th; Kingsland Road 9th; Miss Dynamix 10th; Shelley Smith 11th; Lorna Simpson 12th
11|Ben Haenow 1st; Fleur East 2nd; Andrea Faustini 3rd; Lauren Platt 4th; Stereo Kicks 5th; Stevi Ritchie 6th; Only The Young 7th; Jay James 8th; Paul Akister 9th; Lola Saunders 10th; Jack Walton 11th; Jake Quickenden 12th; Chloe Jasmine 13th; Stephanie Nala 14th; Overload Generation 15th; Blonde Electra 16th
12|Louisa Johnson 1st; Reggie 'n' Bollie 2nd; Ché Chesterman 3rd; Lauren Murray 4th; 4th Impact 5th; Anton Stephans 6th; Mason Noise 7th; Monica Michael 8th; Max Stone 9th; Seann Miley Moore 10th; Kiera Weathers 11th; Alien Uncovered 12th; Bupsi 13th
13|Matt Terry 1st; Saara Aalto 2nd; 5 After Midnight 3rd; Emily Middlemas 4th; Honey G 5th; Ryan Lawrie 6th; Sam Lavery 7th; Four of Diamonds 8th; Gifty Louise 9th; Relley C 10th; Freddy Parker 11th; Bratavio 12th; Brooks Way 13th
14|Rak-Su 1st; Grace Davies 2nd; Kevin Davy White 3rd; Lloyd Macey 4th; The Cutkelvins 5th; Matt Linnen 6th; Holly Tandy 7th; Rai-Elle Williams 8th; Sean & Conor Price 9th; Sam Black 10th; Alisah Bonaobra 11th; Jack & Joel 12th; Tracy Leanne Jefford 13th; Leon Mallett 14th; Talia Dean 15th; Spencer Sutherland 16th
15|Dalton Harris 1st; Scarlett Lee 2nd; Anthony Russell 3rd; Acacia & Aaliyah 4th; Brendan Murray 5th; Danny Tetley 6th; Shan Ako 7th; Bella Penfold 8th; Giovanni Spano 9th; Misunderstood 10th; Molly Scott 11th; United Vibe 12th; LMA Choir 13th; Janice Robinson 14th; Armstrong Martins 15th; Olatunji Yearwood 16th
'''
XF_PTS = {25: ['Little Mix', 'Olly Murs', 'Leona Lewis'],
          40: ['James Arthur', 'Alexandra Burke', 'JLS', 'Matt Cardle', 'Rebecca Ferguson', 'Cher Lloyd', 'Shayne Ward', 'Joe McElderry',
               'Fleur East', 'Rylan Clark', 'Stacey Solomon', 'John & Edward', 'Ella Henderson', 'Union J'],
          60: ['Steve Brookstein', 'Leon Jackson', 'Sam Bailey', 'Ben Haenow', 'Louisa Johnson', 'Matt Terry', 'Rak-Su', 'Dalton Harris',
               'Ray Quinn', 'Rhydian Roberts', 'Diana Vickers', 'Eoghan Quigg', 'Ruth Lorenzo', 'Lucie Jones', 'Lloyd Daniels',
               'Danyl Johnson', 'Marcus Collins', 'Amelia Lily', 'Misha B', 'Janet Devlin', 'Frankie Cocozza', 'Jahméne Douglas',
               'Christopher Maloney', 'Lucy Spraggan', 'Honey G', 'Saara Aalto', 'Andy Abraham', 'G4', 'Same Difference',
               'Jake Quickenden', 'Stereo Kicks', 'Reggie \'n\' Bollie', 'Andrea Faustini', 'Kitty Brucknell', 'Johnny Robinson',
               'District3', 'Luke Friend', 'Nicholas McDonald', 'Tamera Foster', 'Sam Callahan', 'Grace Davies']}
XF_AKA = {'John & Edward': ['jedward', 'john and edward'], 'Reggie \'n\' Bollie': ['reggie and bollie', 'reggie n bollie'],
          'Jahméne Douglas': ['jahmene douglas', 'jahmene'], 'Ché Chesterman': ['che chesterman'], 'Rylan Clark': ['rylan', 'rylan clark-neal'],
          'Honey G': ['honey g'], 'Misha B': ['misha b'], 'Frankie Cocozza': ['frankie cocozza'], 'Rak-Su': ['raksu', 'rak su'],
          'F.Y.D.': ['fyd'], '4th Impact': ['fourth impact']}
ORD = {1: 'won it!!', 2: 'runner-up', 3: '3rd'}


def xfactor():
    out = '''
10 Simon Cowell ~ simon; cowell | judge, and he signed 1D!!
25 Harry Styles ~ harry | 1D (2010)!!
25 Niall Horan ~ niall | 1D (2010)!!
25 Louis Tomlinson | 1D (2010), and a judge in 2018!!
25 Liam Payne ~ liam | 1D (2010), and solo in 2008!!
25 Zayn Malik ~ zayn | 1D (2010)!!
25 One Direction ~ 1d | 3rd in 2010 (lol)
25 Cheryl ~ cheryl cole; cheryl tweedy; cheryl fernandez-versini | judge in 1D's year!!
25 Louis Walsh | judge in 1D's year!!
25 Dermot O'Leary ~ dermot | host in 1D's year!!
40 Dannii Minogue ~ dannii; danni minogue | judge in 1D's year!!
40 Sharon Osbourne | judge
40 Gary Barlow | judge
40 Nicole Scherzinger | judge (and helped make 1D at bootcamp!!)
40 Tulisa ~ tulisa contostavlos | judge
40 Kelly Rowland | judge
40 Mel B ~ melanie brown; scary spice | judge
40 Rita Ora | judge
40 Robbie Williams | judge
40 Nick Grimshaw ~ grimmy | judge
40 Caroline Flack | host
60 Ayda Field | judge
60 Kate Thornton | host
60 Megan McKenna | won The X Factor: Celebrity (2019)
80 RLY ~ real like you | won The X Factor: The Band (2019)
'''
    ans = rows(out)
    have = {a['a'] for a in ans}
    pts_of = {n: p for p, ns in XF_PTS.items() for n in ns}
    for line in XF_FINALISTS.strip().splitlines():
        series, acts = line.split('|')
        series = int(series)
        for act in acts.split('; '):
            name, place = re.match(r'(.+) (\d+)(?:st|nd|rd|th)$', act).groups()
            place = int(place)
            if name in have:
                continue
            p = pts_of.get(name) or (60 if series == 7 else 100 if series <= 3 and place > 1 else 80)
            yr = 2003 + series
            where = ORD.get(place, f'{place}th')
            credit = f"{where} in 2010 (1D's year!!)" if series == 7 else f'{where} in {yr}'
            a = {'a': name, 'pts': p, 'credit': credit}
            if name in XF_AKA:
                a['aka'] = XF_AKA[name]
            ans.append(a)
            have.add(name)
    return ans


VENUES = '''
10 Wembley Stadium ~ wembley | 2014
25 Croke Park | Dublin, 2014
25 MetLife Stadium ~ metlife | New Jersey, 2014 and 2015
25 The O2 Arena ~ the o2; o2 arena; o2 london; the o2 london | London, 2013 and 2015
40 Madison Square Garden ~ msg | New York, 2012
40 Rose Bowl | Pasadena, 2014
40 Soldier Field | Chicago, 2014 and 2015
40 Gillette Stadium | Foxborough, 2014 and 2015
40 San Siro | Milan, 2014 — where they filmed the concert film!!
40 Manchester Arena ~ ao arena; manchester evening news arena | 2013 and 2015
40 Staples Center ~ crypto.com arena; cryptocom arena | Los Angeles, 2013
60 Stade de France | Paris, 2014
60 Amsterdam Arena ~ johan cruyff arena; amsterdam arena | 2014
60 Murrayfield Stadium ~ murrayfield | Edinburgh, 2014
60 Millennium Stadium ~ principality stadium | Cardiff, 2015
60 City of Manchester Stadium ~ etihad; etihad stadium manchester | Manchester, 2014
60 Stadium of Light | Sunderland, 2014
60 Rogers Centre | Toronto, 2014 and 2015
60 Ford Field | Detroit, 2014 and 2015
60 Lincoln Financial Field | Philadelphia, 2014 and 2015
60 AT&T Stadium ~ att stadium; cowboys stadium | Arlington, 2014
60 Georgia Dome | Atlanta, 2014
60 Superdome ~ mercedes-benz superdome; caesars superdome; louisiana superdome | New Orleans, 2014
60 Raymond James Stadium | Tampa, 2014
60 Hard Rock Stadium ~ sun life stadium | Miami, 2014
60 Nationals Park | Washington, 2014
60 CenturyLink Field ~ lumen field | Seattle, 2015
60 Arrowhead Stadium ~ arrowhead | Kansas City, 2015
60 Levi's Stadium ~ levis stadium | Santa Clara, 2015
60 Heinz Field ~ acrisure stadium | Pittsburgh, 2015
60 Lucas Oil Stadium | Indianapolis, 2015
60 M&T Bank Stadium | Baltimore, 2015
60 Friends Arena | Stockholm, 2013 and 2014
60 Hammersmith Apollo ~ eventim apollo; hammersmith | London, 2012
60 Beacon Theatre | New York, 2012
60 Saitama Super Arena | 2015
60 SSE Hydro ~ the hydro; ovo hydro | Glasgow, 2015
60 3Arena ~ the o2 dublin; o2 dublin; 3 arena | Dublin, 2013 and 2015
60 Odyssey Arena ~ sse arena belfast | Belfast, 2013 and 2015
60 Air Canada Centre ~ scotiabank arena | Toronto, 2013
60 Wells Fargo Center | Philadelphia, 2013
60 American Airlines Center | Dallas, 2013
60 Bridgestone Arena | Nashville, 2013
60 American Airlines Arena ~ kaseya center; ftx arena | Miami, 2013
60 Ziggo Dome | Amsterdam, 2013
60 Estadio Nacional | Lima AND Santiago!! (2014)
60 Echo Arena ~ echo arena liverpool; m&s bank arena | Liverpool
80 Ohio Stadium | Columbus, 2015
80 Miller Park ~ american family field | Milwaukee, 2015
80 FirstEnergy Stadium ~ cleveland browns stadium; huntington bank field | Cleveland, 2015
80 Ralph Wilson Stadium ~ highmark stadium | Buffalo, 2015
80 Olympic Stadium ~ montreal olympic stadium | Montreal, 2015
80 BC Place | Vancouver, 2015
80 Commonwealth Stadium | Edmonton, 2015
80 Investors Group Field ~ ig field; princess auto stadium | Winnipeg, 2015
80 Qualcomm Stadium ~ qualcomm | San Diego, 2015
80 TCF Bank Stadium ~ huntington bank stadium | Minneapolis, 2015
80 Nissan Stadium ~ lp field | Nashville, 2014
80 NRG Stadium ~ reliant stadium | Houston, 2014
80 Edward Jones Dome ~ the dome at americas center | St. Louis, 2014
80 State Farm Stadium ~ university of phoenix stadium | Glendale, 2014
80 Sun Bowl | El Paso, 2014
80 Alamodome | San Antonio, 2014
80 BOK Center | Tulsa, 2014
80 PNC Music Pavilion | Charlotte, 2014
80 Canadian Tire Centre | Ottawa, 2015
80 Osaka Dome ~ kyocera dome | 2015
80 Makuhari Messe | Chiba, 2013
80 National Stadium ~ singapore national stadium | Singapore, 2015
80 Etihad Stadium ~ marvel stadium; docklands stadium | Melbourne, 2015
80 Allianz Stadium ~ sydney football stadium | Sydney, 2015
80 Suncorp Stadium | Brisbane, 2015
80 FNB Stadium ~ soccer city | Johannesburg, 2015
80 Cape Town Stadium | 2015
80 Parken Stadium ~ parken | Copenhagen, 2014
80 Ullevaal Stadion ~ ullevaal | Oslo, 2015
80 Ullevi | Gothenburg, 2015
80 Ernst-Happel-Stadion ~ ernst happel stadion | Vienna, 2015
80 King Baudouin Stadium | Brussels, 2015
80 Stadio Olimpico di Torino ~ stadio olimpico grande torino | Turin, 2014
80 Estadi Olímpic Lluís Companys ~ estadi olimpic; olympic stadium barcelona | Barcelona, 2014
80 Vicente Calderón ~ estadio vicente calderon | Madrid, 2014
80 Estádio do Dragão ~ estadio do dragao | Porto, 2014
80 Esprit Arena ~ merkur spiel-arena | Düsseldorf, 2014
80 Estadio El Campín ~ el campin | Bogotá, 2014
80 Estadio Centenario | Montevideo, 2014
80 Morumbi ~ estadio do morumbi; estádio do morumbi | São Paulo, 2014
80 Foro Sol ~ estadio gnp seguros | Mexico City, 2013
80 Auditorio Nacional | Mexico City, 2012
80 O2 World Berlin ~ uber arena; mercedes-benz arena berlin | 2013
80 Sportpaleis | Antwerp, 2013
80 Bercy ~ palais omnisports de paris-bercy; accor arena | Paris, 2013
80 Mediolanum Forum ~ unipol forum | Milan, 2013
80 Verona Arena ~ arena di verona | 2013
80 Hallenstadion | Zürich, 2013
80 Olympiahalle | Munich, 2013
80 MEO Arena ~ altice arena | Lisbon, 2013
80 KFC Yum! Center ~ kfc yum center | Louisville, 2013
80 Nationwide Arena | Columbus, 2013
80 Philips Arena ~ state farm arena | Atlanta, 2013
80 PNC Arena | Raleigh, 2013
80 Verizon Center ~ capital one arena | Washington, 2013
80 Jones Beach Theater ~ jones beach | 2013
80 Bell Centre | Montreal, 2013
80 Hersheypark Stadium | Hershey, 2013
80 Consol Energy Center ~ ppg paints arena | Pittsburgh, 2013
80 The Palace of Auburn Hills ~ palace of auburn hills | 2013
80 Target Center | Minneapolis, 2013
80 Sprint Center ~ t-mobile center | Kansas City, 2013
80 Toyota Center | Houston, 2013
80 Pepsi Center ~ ball arena | Denver, 2013
80 Rogers Arena | Vancouver, 2013
80 SAP Center | San Jose, 2013
80 Oracle Arena | Oakland, 2013
80 Mandalay Bay Events Center ~ michelob ultra arena | Las Vegas, 2013
80 Rod Laver Arena | Melbourne, 2013
80 Allphones Arena ~ qudos bank arena | Sydney, 2013
80 Perth Arena | 2013
80 Vector Arena ~ spark arena | Auckland, 2013
80 Brisbane Entertainment Centre | 2013
80 Izod Center | New Jersey, 2012 and 2013
80 Allstate Arena | Chicago, 2012
80 Amway Center | Orlando, 2012
80 Gibson Amphitheatre | Los Angeles, 2012
80 Wolverhampton Civic Hall ~ wolverhampton civic | LIAM'S HOMETOWN ♥ (2011)
80 O2 Apollo Manchester ~ manchester apollo | 2011
80 National Indoor Arena ~ barclaycard arena; utilita arena birmingham | Birmingham, 2011 and 2015
80 Motorpoint Arena Cardiff ~ cardiff international arena; utilita arena cardiff | 2012 and 2013
80 Sheffield Arena ~ motorpoint arena sheffield; utilita arena sheffield | 2013 and 2015
80 Metro Radio Arena ~ utilita arena newcastle | Newcastle, 2013 and 2015
80 LG Arena ~ resorts world arena | Birmingham, 2013
80 Capital FM Arena ~ motorpoint arena nottingham | Nottingham, 2013
80 SECC ~ sec centre; scottish exhibition and conference centre | Glasgow, 2013
100 Clyde Auditorium ~ the armadillo | Glasgow, 2012
100 Watford Colosseum | 2011 — the very first UAN Tour show!!
100 Cliffs Pavilion | Westcliff-on-Sea, 2011
100 Bournemouth International Centre ~ bic | 2011
100 Plymouth Pavilions | 2011
100 Nottingham Royal Concert Hall | 2011
100 Brighton Centre | 2011
100 Newcastle City Hall | 2012
100 Blackpool Opera House | 2012
100 Sheffield City Hall | 2012
100 Waterfront Hall | Belfast, 2012
100 Hordern Pavilion | Sydney, 2012
100 Hisense Arena ~ john cain arena | Melbourne, 2012
100 Mohegan Sun Arena | Connecticut, 2012
100 Patriot Center ~ eaglebank arena | Virginia, 2012
100 Fox Theatre | Detroit, 2012
100 Viejas Arena | San Diego, 2012
100 Paramount Theatre | Oakland, 2012
100 Molson Canadian Amphitheatre ~ budweiser stage | Toronto, 2012
100 Gexa Energy Pavilion | Dallas, 2012
100 Galaxie Amnéville ~ galaxie amneville | Metz, 2013
100 Jyske Bank Boxen | Herning, 2013
100 Telenor Arena | Oslo, 2013
100 Forum Copenhagen | 2013
100 König Pilsener Arena ~ konig pilsener arena; rudolf weber-arena | Oberhausen, 2013
100 O2 World Hamburg ~ barclays arena | 2013
100 Palacio Vistalegre | Madrid, 2013
100 Maverik Center | Utah, 2013
100 Sleep Train Amphitheatre | Chula Vista, 2013
100 Adelaide Entertainment Centre | 2013
100 Stade de Suisse ~ wankdorf | Bern, 2014
100 José Amalfitani Stadium ~ estadio jose amalfitani; velez sarsfield stadium | Buenos Aires, 2014
100 Parque dos Atletas | Rio, 2014
100 CASA Arena Horsens | Denmark, 2015
100 The Sevens Stadium ~ the sevens | Dubai, 2015
100 Gelora Bung Karno Stadium ~ gelora bung karno | Jakarta, 2015
100 Rajamangala Stadium | Bangkok, 2015
100 AsiaWorld–Arena ~ asiaworld arena; asia world arena | Hong Kong, 2015
100 SM Mall of Asia Arena ~ mall of asia; moa arena; sm mall of asia concert grounds | Manila, 2015
100 AAMI Stadium ~ football park | Adelaide, 2015
100 Domain Stadium ~ subiaco oval | Perth, 2015
'''
