"""Quizzes #16–#19: Thu 12/24 (Louis's birthday!!) – Sun 12/27."""
import re
from lib import own, songs_q, solo_q, solo_by, nwords
import lib


def days():
    D = {}
    LOUIS_L = [s['title'] for s in lib.CAT['songs'] if s['title'][0].upper() in 'LOUIS']
    D['2026-12-24'] = [
        solo_q('louis', 'name a Louis Tomlinson solo song (happy birthday Louis!!)', "that's not a Louis song!!",
               solo_by('Louis Tomlinson'),
               top={'Back to You': 10, 'Just Hold On': 25, 'Two of Us': 25, 'Miss You': 25, 'Walls': 40, 'Kill My Mind': 40,
                    'We Made It': 40, 'Bigger Than Me': 40, 'Silver Tongues': 40, 'Faith in the Future': 40, 'Out of My System': 40,
                    'Lucky Again': 40}),
        songs_q('harry', 'name a 1D song that starts with a letter in L·O·U·I·S', "{first} isn't in LOUIS!!", LOUIS_L,
                top={'Little Things': 10, 'Story of My Life': 25, 'Steal My Girl': 25, 'One Thing': 25, 'Over Again': 40, 'Strong': 40, 'Spaces': 40, 'Live While We\'re Young': 25, 'Same Mistakes': 40,
                     'Up All Night': 40, 'I Wish': 40, 'Infinity': 40, 'If I Could Fly': 40, 'Olivia': 40, 'Stockholm Syndrome': 40,
                     'Last First Kiss': 40}),
        own('niall', 'name a famous Louis (not Tomlinson!)', 'hmm... not a famous Louis we know!!', '''
10 Louis Armstrong | "What a Wonderful World"
25 Louis Walsh | the X Factor judge!! (and Westlife's manager)
25 Louis Theroux | "jiggle jiggle"!!
25 Louis Vuitton | the designer behind the bags
40 Louis XIV ~ louis 14; the sun king; king louis xiv | the Sun King
40 Louis Pasteur | pasteurisation!!
40 Louis Partridge | Enola Holmes
40 Louis Braille ~ braille | invented braille
40 Louis Spence | Pineapple Dance Studios!!
40 Louis Smith | Olympic gymnast (and Strictly winner)
60 Louis XVI ~ louis 16; king louis xvi | Marie Antoinette's husband
60 Louis Garrel | actor
60 Louis Gossett Jr. ~ louis gossett jr; louis gossett | won an Oscar
60 Louis Prima | "Jump, Jive an' Wail"
60 Louis van Gaal | football manager
60 Louis Saha | footballer
60 Louis Rees-Zammit ~ louis rees zammit | rugby & NFL
60 Louis Litt | Suits!!
60 Louis de Pointe du Lac ~ louis de pointe du lac | Interview with the Vampire
60 Louis the alligator | The Princess and the Frog!!
60 King Louie ~ louie | The Jungle Book
60 Louis Cole | musician
60 Louis the Child | DJ duo
60 Louis Bell | hitmaking producer
60 Louis Hynes | actor
60 Louis Zamperini | Unbroken
60 Louis Kahn | architect
60 Louis Daguerre | photography pioneer
80 Louis Sullivan | "form follows function"
80 Louis Malle | director
80 Louis Riel | Canadian history
80 Louis Leakey | palaeontologist
80 Louis de Funès ~ louis de funes | French comedy legend
80 Louis Jordan | jump blues
80 Louis IX ~ louis 9; saint louis | the saint (and the city's name)
80 Louis Ashbourne Serkis | actor
80 Louis Dunford | singer-songwriter
80 Louis Aragon | poet
80 Louis Bleriot ~ louis blériot | first to fly the Channel
80 Louis Chevrolet | the car guy!!
80 Louis Renault | the other car guy!!
100 Louis Cartier | jeweller
100 Louis Bacon | investor
''', dict='people',
            nope={'Louis Tomlinson': 'we said NOT Tomlinson!! ♥', 'Lewis Hamilton': "that's LEWIS!! (so close)",
                  'Lewis Capaldi': "that's LEWIS!! (so close)", 'Lois Lane': "that's LOIS!!", 'Lois Griffin': "that's LOIS!!",
                  'Louise Redknapp': 'LouisE!! (so close)', 'Louis': 'first AND last name pls!!'}),
        own('liam', 'name a member of The Beatles, Queen, Oasis or The Rolling Stones', 'not in any of those bands!!', '''
10 Paul McCartney ~ mccartney | The Beatles
25 John Lennon ~ lennon | The Beatles
25 Freddie Mercury ~ freddie | Queen
25 Mick Jagger ~ jagger | The Rolling Stones
25 Liam Gallagher | Oasis
25 Noel Gallagher | Oasis
25 Ringo Starr ~ ringo | The Beatles
25 George Harrison | The Beatles
40 Brian May | Queen
40 Keith Richards | The Rolling Stones
40 Roger Taylor | Queen
40 John Deacon | Queen
40 Charlie Watts | The Rolling Stones
40 Ronnie Wood | The Rolling Stones
60 Bill Wyman | The Rolling Stones
60 Brian Jones | The Rolling Stones (a founder)
60 Pete Best | The Beatles (the drummer before Ringo!!)
60 Paul Arthurs ~ bonehead | Oasis
60 Gem Archer | Oasis
60 Andy Bell | Oasis
80 Stuart Sutcliffe | The Beatles (the original bassist)
80 Mick Taylor | The Rolling Stones
80 Paul McGuigan ~ guigsy | Oasis
80 Tony McCarroll | Oasis (the first drummer)
80 Alan White | Oasis
80 Zak Starkey | Oasis (and Ringo's son!!)
80 Ian Stewart | The Rolling Stones (the sixth Stone)
100 Chris Sharrock | Oasis
100 Tim Staffell | before Queen was Queen (Smile)
''', dict='people', nope={'Adam Lambert': "he SINGS with Queen, but he's not a member!!",
                          'Yoko Ono': "John's wife!! not a Beatle", 'Gallagher': 'which one?? (Liam or Noel!)'}),
        own('zayn', 'name a Christmas movie', 'hmm... not a Christmas movie we know!!', '''
10 Home Alone
25 Elf
25 Love Actually
25 How the Grinch Stole Christmas ~ the grinch; grinch
25 The Polar Express ~ polar express
40 The Muppet Christmas Carol ~ muppet christmas carol
40 A Christmas Carol | every version counts!!
40 The Holiday
40 It's a Wonderful Life ~ its a wonderful life
40 Miracle on 34th Street
40 The Santa Clause ~ santa clause
40 Jingle All the Way
40 The Nightmare Before Christmas ~ nightmare before christmas
40 A Christmas Story ~ christmas story
40 National Lampoon's Christmas Vacation ~ christmas vacation; national lampoons christmas vacation
40 Home Alone 2: Lost in New York ~ home alone 2
40 Die Hard | the eternal debate... we'll allow it!!
60 Klaus
60 Arthur Christmas
60 Four Christmases
60 Last Christmas | named after the Wham! song
60 Scrooged
60 Bad Santa
60 Gremlins
60 The Princess Switch
60 Noelle
60 Fred Claus
60 The Night Before
60 Office Christmas Party
60 Spirited
60 Red One
60 The Christmas Chronicles
60 Happiest Season
60 Christmas with the Kranks
60 The Family Stone
60 White Christmas
60 Nativity! ~ nativity
60 The Snowman
60 Violent Night
60 A Christmas Prince
80 Deck the Halls
80 Krampus
80 A Bad Moms Christmas
80 Love Hard
80 Single All the Way
80 Surviving Christmas
80 Holiday Inn
80 Get Santa
80 Jack Frost
80 The Holdovers
80 Rise of the Guardians
80 Santa Claus: The Movie ~ santa claus the movie
80 Holidate
80 Let It Snow
80 A Castle for Christmas
80 Jingle Jangle: A Christmas Journey ~ jingle jangle
80 Mickey's Once Upon a Christmas
80 The Grinch (2018) ~ the grinch 2018
100 Carol
100 Joyeux Noël ~ joyeux noel
100 Black Christmas
100 Ernest Saves Christmas
100 Prancer
100 Christmas Inheritance
100 8-Bit Christmas ~ 8 bit christmas
100 The Star
100 Anna and the Apocalypse
100 Christmas in Connecticut
100 The Bishop's Wife ~ the bishops wife
100 Meet Me in St. Louis ~ meet me in st louis
100 Mixed Nuts
100 Babes in Toyland
''', nope={'Frozen': "it's WINTER, not Christmas!!", 'The Lion King': 'not Christmassy!!', 'Titanic': 'lol no',
           'Harry Potter': 'Christmassy vibes... but no!!', "Harry Potter and the Philosopher's Stone": 'Christmassy vibes... but no!!',
           'One Direction: This Is Us': 'lol, a 1D movie, not a Christmas one!!'}),
    ]

    LOVEHEART = [s for s in lib.CAT['solo'] if re.search(r"\b(love|heart)", s['title'].lower())]
    LOVE1D = [s['title'] for s in lib.CAT['songs'] if re.search(r"\b(love|heart)", s['title'].lower())]
    D['2026-12-25'] = [
        own('liam', 'name a Christmas song (merry christmas!!)', 'hmm... is that a Christmas song??', XMAS, dict='songs',
            dictLine="that's {by}, but not a Christmas song!!",
            nope={'Let It Go': "Frozen isn't Christmas!! (we checked)", 'Night Changes': 'cosy, but not Christmas!!',
                  'Stay Another Day': "not REALLY about Christmas (it's about a breakup!!)"}),
        solo_q('harry', 'name a song by 1D or one of the boys with "love" or "heart" in the title', 'no "love" or "heart" in that one!!',
               LOVEHEART, pool='all', extra_1d=LOVE1D,
               top={'Love of My Life': 40, 'Adore You': 40, 'Heartbreak Weather': 40, 'Lover of Mine': 40, 'Loved You First': 40},
               top1d={'Where Do Broken Hearts Go': 10, 'Heart Attack': 40, 'Half a Heart': 100, 'Love You Goodbye': 40}),
        own('zayn', 'name a famous Taylor (first OR last name!)', 'hmm... not a famous Taylor we know!!', '''
10 Taylor Swift | Harry's ex!! (Style, anyone?)
25 Taylor Lautner | Twilight (and Taylor Swift's ex too lol)
25 Elizabeth Taylor ~ liz taylor
40 James Taylor
40 Taylor Hawkins | Foo Fighters
40 Taylor Momsen | Gossip Girl
40 Aaron Taylor-Johnson ~ aaron taylor johnson
40 Roger Taylor | Queen's drummer
40 Chuck Taylor ~ chuck taylors | the Converse!!
40 Taylor Tomlinson | the comedian (no relation to Louis!!)
60 Taylor Kinney | Chicago Fire
60 Taylor Russell | Bones and All
60 Taylor Sheridan | Yellowstone
60 Taylor Kitsch | Friday Night Lights
60 Taylor Schilling | Orange Is the New Black
60 Taylor Hill | model
60 Taylor Fritz | tennis
60 Taylor Hanson | Hanson ("MMMBop"!!)
60 Taylor Jenkins Reid | Daisy Jones & the Six
60 Corey Taylor | Slipknot
60 Sam Taylor-Johnson ~ sam taylor johnson | directed Fifty Shades
60 Katie Taylor | Irish boxing legend!! (very Niall)
80 Taylor Zakhar Perez | The Kissing Booth
80 Taylor Dayne | "Tell It to My Heart"
80 Taylor Townsend | tennis
80 Taylor Frankie Paul | The Secret Lives of Mormon Wives
80 Mick Taylor | The Rolling Stones
80 Lili Taylor | actor
80 Holland Taylor | actor
80 Christine Taylor | actor
80 Zachary Taylor | 12th US president!!
80 Phil Taylor | darts legend
80 Roger Taylor (Duran Duran) ~ roger taylor duran duran | the OTHER Roger Taylor
80 John Taylor | Duran Duran
80 Andy Taylor | Duran Duran
100 Taylor Harwood-Bellis ~ taylor harwood bellis | footballer
100 Niki Taylor | model
''', dict='people', nope={'Taylor': 'first AND last name pls!!'}),
        own('niall', 'name a famous guitarist', 'not a famous guitarist we know!!', GUITARISTS, dict='people',
            nope={'Louis Tomlinson': 'nope!! (sorry Louis)', 'Liam Payne': 'nope!!', 'Ringo Starr': 'drummer!!',
                  'Josh Devine': "1D's DRUMMER!!", 'Paul McCartney': "bass!! (mostly)", 'Freddie Mercury': 'piano & vocals!!'}),
        own('louis', 'name a TV talent show', 'hmm... not a talent show we know!!', '''
10 The X Factor ~ x factor; the x factor uk; x factor uk | where 1D was born!!
25 American Idol
25 Britain's Got Talent ~ bgt; britains got talent
25 The Voice ~ the voice uk; the voice us; voice | Niall was a coach!!
25 America's Got Talent ~ agt; americas got talent
40 Strictly Come Dancing ~ strictly
40 Dancing with the Stars ~ dwts
40 Pop Idol
40 The X Factor USA ~ x factor usa; x factor us | where Fifth Harmony formed
40 So You Think You Can Dance ~ sytycd
40 The Masked Singer ~ masked singer
40 Dancing on Ice
40 Eurovision ~ eurovision song contest | a contest, but we'll allow it!!
40 RuPaul's Drag Race ~ drag race; rupauls drag race
60 Popstars | where Girls Aloud formed (Popstars: The Rivals)
60 Fame Academy
60 Star Search
60 Making the Band
60 The Voice Kids
60 Australia's Got Talent ~ australias got talent
60 Australian Idol
60 Indian Idol
60 Stars in Their Eyes
60 The Sing-Off ~ the sing off; sing off
60 Produce 101
60 Star Academy
60 Operación Triunfo ~ operacion triunfo
60 Idols
60 Got Talent
80 Boy Band | the 2017 ABC show!!
80 Rising Star
80 The Four
80 Canadian Idol
80 Got to Dance
80 Over the Rainbow
80 Any Dream Will Do
80 How Do You Solve a Problem Like Maria? ~ how do you solve a problem like maria
80 Opportunity Knocks
80 New Faces
80 The Greatest Dancer
80 All Together Now
80 The Glee Project
80 Boys Planet
80 Deutschland sucht den Superstar ~ dsds
80 La Voz
80 Asia's Got Talent ~ asias got talent
80 Popstar to Operastar
80 Junior Eurovision
80 The X Factor: Celebrity ~ x factor celebrity
80 The X Factor: The Band ~ x factor the band
100 Superstar | the 2012 Jesus Christ Superstar search
100 Pop Stars: The Rivals ~ popstars the rivals
''', nope={'The Great British Bake Off': 'a BAKING show!! (talent, but not that kind)', 'Bake Off': 'a BAKING show!!',
           'MasterChef': 'a cooking show!!', 'Love Island': 'not a talent show lol', 'Big Brother': 'not a talent show lol',
           "I'm a Celebrity": 'not a talent show!!', 'The Apprentice': 'not a talent show!!'}),
    ]

    FOUR = [s['title'] for s in lib.CAT['songs'] if s['album'] == 'Four']
    ONEWORD = [s for s in lib.CAT['solo'] if nwords(s['title']) == 1]
    D['2026-12-26'] = [
        songs_q('niall', 'name a song from Four', "that's on {album}!!", FOUR,
                top={'Night Changes': 10, 'Steal My Girl': 25, 'Ready to Run': 40, 'Fireproof': 40, 'Where Do Broken Hearts Go': 40,
                     '18': 40, 'Girl Almighty': 40, 'Fool\'s Gold': 40, 'Clouds': 40, 'Stockholm Syndrome': 40, 'No Control': 40,
                     'Spaces': 40, 'Change Your Ticket': 40}),
        solo_q('harry', 'name a one-word solo song title (any of the boys)', 'more than one word in that one!!', ONEWORD,
               top={'Pillowtalk': 10, 'Golden': 25, 'Falling': 25, 'Kiwi': 25, 'Grapejuice': 40,
                    'Cinema': 40, 'Satellite': 40, 'Matilda': 40, 'Daylight': 40, 'Boyfriends': 40, 'Woman': 40, 'Carolina': 40,
                    'Daydreaming': 40, 'Walls': 40, 'Heaven': 40, 'Flicker': 40, 'Aperture': 40},
               nope={'Night Changes': "that's 1D!! (and 2 words)", 'Fireproof': "that's 1D!! solo songs only",
                     'Clouds': "that's 1D!! solo songs only", 'Spaces': "that's 1D!! solo songs only",
                     'Infinity': "that's 1D!! solo songs only", 'Olivia': "that's 1D!! solo songs only"}),
        own('louis', 'name a word that rhymes with "Fire"', "doesn't rhyme with fire!!", FIRE,
            nope={**{w: 'that just has FIRE in it, cheeky!!' for w in
                     ['Bonfire', 'Campfire', 'Wildfire', 'Gunfire', 'Ceasefire', 'Crossfire', 'Spitfire', 'Misfire', 'Backfire',
                      'Hellfire', 'Fireproof', 'Firefly', 'Firework', 'Fireman', 'Fireplace']},
                'Fire': 'lol, a different word pls!!'}),
        own('zayn', 'name a member of BTS or Blackpink', 'not in BTS or Blackpink!!', '''
10 Lisa ~ lalisa; lalisa manoban | Blackpink
25 Jungkook ~ jung kook; jeon jungkook | BTS
25 Rosé ~ rose; roseanne park; rosie | Blackpink ("APT."!!)
25 Jennie ~ jennie kim | Blackpink
25 Jimin ~ park jimin | BTS
25 V ~ taehyung; kim taehyung | BTS
40 Jisoo ~ kim jisoo | Blackpink
40 RM ~ namjoon; kim namjoon; rap monster | BTS (the leader)
40 Jin ~ seokjin; kim seokjin | BTS
40 Suga ~ yoongi; min yoongi; agust d | BTS
40 J-Hope ~ j hope; jhope; hoseok; jung hoseok | BTS
''', dict='people', nope={'Psy': "Gangnam Style!! not BTS", 'Jackson Wang': "GOT7!!", 'G-Dragon': 'BIGBANG!!',
                          'BTS': 'a member pls!!', 'Blackpink': 'a member pls!!', 'Twice': "that's another group!!",
                          'Stray Kids': "that's another group!!", 'NewJeans': "that's another group!!"}),
        own('liam', 'name someone who did Carpool Karaoke with James Corden', 'no Carpool Karaoke with them!!', '''
10 One Direction ~ 1d | 2015!! all four of them
25 Harry Styles ~ harry | 2017 AND 2019
25 Adele | 2016 and 2023
25 Justin Bieber ~ bieber | three times!! (2015, 2015, 2020)
40 Niall Horan ~ niall | 2020!!
40 Mariah Carey ~ mariah | 2015, the very first one
40 Michelle Obama | 2016
40 Paul McCartney ~ macca | 2018, a trip around Liverpool!!
40 Ariana Grande ~ ariana | 2018
40 BTS | 2020
40 Blackpink | 2023
40 Selena Gomez | 2016
40 Lady Gaga ~ gaga | 2016
40 Britney Spears ~ britney | 2016
40 Ed Sheeran | 2017
40 Billie Eilish ~ billie | 2019
40 Bruno Mars | 2016
40 Katy Perry | 2017
40 Miley Cyrus | 2017
40 Shawn Mendes | 2018
40 Elton John | 2016
60 Sia | 2016
60 Jennifer Lopez ~ j lo; jlo | 2016
60 Gwen Stefani | 2016
60 Demi Lovato | 2016, with Nick Jonas
60 Nick Jonas | 2016, with Demi
60 Jonas Brothers | 2019
60 Chris Martin | 2016
60 Kanye West ~ kanye; ye | 2019 ("Airpool Karaoke")
60 Celine Dion | 2019
60 Cardi B | 2018
60 Lizzo | 2022
60 Bad Bunny | 2023
60 Lil Nas X | 2023
60 Nicki Minaj | 2022
60 Camila Cabello | 2021 and 2022
60 Pink ~ p!nk | 2017
60 Kelly Clarkson | 2017
60 Sam Smith | 2017
60 Usher | 2017
60 Foo Fighters | 2017
60 Migos | 2018
60 Barbra Streisand | 2018
60 Michael Bublé ~ michael buble | 2018
60 Christina Aguilera | 2018
60 Adam Levine | 2018
60 Madonna | 2016
60 Red Hot Chili Peppers ~ rhcp | 2016
60 Stevie Wonder | 2015
60 Rod Stewart | 2015
60 Iggy Azalea | 2015
60 Jennifer Hudson | 2015
60 Jason Derulo | 2015
60 Carrie Underwood | 2015
60 Lin-Manuel Miranda ~ lin manuel miranda | 2016
60 Meghan Trainor | 2020
60 Chance the Rapper | 2019
60 Take That | 2017
60 Friends ~ the cast of friends; friends cast | 2021, the whole cast!!
80 Diddy | 2023
80 George Michael | 2017 (from a 2011 Red Nose Day recording)
80 Stephen Curry | 2017
80 Idina Menzel | 2021
80 Billy Porter | 2021
80 Fifth Harmony | 2017, crashing Sam Smith's ride
80 Missy Elliott | 2016, with Michelle Obama!!
80 George Clooney | 2016, with Gwen
80 Julia Roberts | 2016, with Gwen
80 Melissa McCarthy | 2018, with Christina
100 Dr. Phil ~ dr phil | 2020, with Meghan Trainor
100 ASAP Rocky ~ a$ap rocky | 2015, with Rod Stewart
100 Audra McDonald | 2016, with Lin-Manuel
100 Jesse Tyler Ferguson | 2016, with Lin-Manuel
100 Jane Krakowski | 2016, with Lin-Manuel
''', dict='people', nope={'James Corden': "he's the DRIVER lol"}),
    ]

    IME = [s['title'] for s in lib.CAT['songs'] if set(re.findall(r"[a-z']+", s['title'].lower())) & {'i', 'me', 'my', "i'm", "i've", "i'll", "i'd"}]
    D['2026-12-27'] = [
        songs_q('louis', 'name a 1D song with "I", "me" or "my" in the title', 'no I, me or my in that one!!', IME,
                top={'Story of My Life': 10, 'Steal My Girl': 25, 'You & I': 25, 'If I Could Fly': 40, 'I Wish': 40,
                     'Change My Mind': 40, 'Tell Me a Lie': 40, 'I Want to Write You a Song': 40, 'I Would': 40,
                     'Drag Me Down': 25}),
        own('zayn', 'name a Disney song', 'hmm... is that from a Disney movie??', DISNEY, dict='songs',
            dictLine="that's {by}, not Disney!!",
            nope={'All Star': "that's Shrek!! (DreamWorks, not Disney)", "I'm a Believer": "that's Shrek!! (DreamWorks)",
                  'Once Upon a December': "Anastasia's not Disney!! (it's Fox)", 'Journey to the Past': "Anastasia's not Disney!!",
                  'My Heart Will Go On': 'Titanic!! not Disney', 'The Greatest Show': "Greatest Showman's not Disney!!",
                  'This Is Me': "Greatest Showman's not Disney!!", "Can't Stop the Feeling!": "Trolls is DreamWorks!!"}),
        own('harry', 'name a Marvel superhero', 'not a Marvel hero!!', MARVEL, dict='people',
            nope={'Batman': "that's DC!!", 'Superman': "that's DC!!", 'Wonder Woman': "that's DC!!", 'The Flash': "that's DC!!",
                  'Flash': "that's DC!!", 'Aquaman': "that's DC!!", 'Green Lantern': "that's DC!!", 'Robin': "that's DC!!",
                  'Supergirl': "that's DC!!", 'Cyborg': "that's DC!!", 'Shazam': "that's DC!!", 'Harley Quinn': "that's DC!!",
                  'Thanos': 'VILLAIN!!', 'Magneto': 'villain!! (mostly)', 'Joker': "DC and a villain lol", 'Ultron': 'VILLAIN!!',
                  'Red Skull': 'VILLAIN!!', 'Green Goblin': 'VILLAIN!!', 'Kang': 'VILLAIN!!', 'Galactus': 'VILLAIN!!'}),
        own('liam', 'name an award show where Harry won something (solo!)', "Harry hasn't won there (solo)!!", '''
10 Grammy Awards ~ grammys; the grammys; grammy | 2021 and 2023 (Album of the Year!!)
25 Brit Awards ~ brits; the brits; brit awards; brit | 2018, 2021, 2023
25 MTV Video Music Awards ~ vmas; vma; the vmas; mtv vmas | 2021 and 2022
25 American Music Awards ~ amas; ama; the amas | 2020 and 2022
40 Billboard Music Awards ~ bbmas; billboard awards | 2020
40 iHeartRadio Music Awards ~ iheartradio awards; iheart awards | 2018–2023
40 People's Choice Awards ~ peoples choice; pcas | 2018, 2019, 2022
40 Teen Choice Awards ~ teen choice; tcas | 2017 and 2018
40 Nickelodeon Kids' Choice Awards ~ kids choice awards; kcas; kids choice | 2023
40 MTV Europe Music Awards ~ emas; mtv emas; ema | 2022
60 ARIA Music Awards ~ arias; aria awards | 2017, 2020, 2022
60 Juno Awards ~ junos | 2021 and 2023
60 Ivor Novello Awards ~ ivors; ivor novellos | 2021 and 2023
60 Global Awards | 2020, 2021, 2023
80 The Fashion Awards ~ british fashion awards; fashion awards | 2013
80 BMI Pop Awards ~ bmi awards | 2018, 2022, 2023
80 iHeartRadio Titanium Awards ~ titanium awards | 2020–2022
80 Music Week Awards | 2020
80 MTV Millennial Awards ~ mtv miaw; miaw | 2021
80 Los 40 Music Awards ~ los 40 | 2022
80 NRJ Music Awards ~ nrj awards | 2022
80 Webby Awards ~ webbys | 2023
80 Pollstar Awards | 2021 and 2023
80 Variety Hitmakers ~ variety hitmakers awards; variety's hitmakers awards | 2020
80 Silver Clef Awards ~ silver clef | 2018
80 UK Music Video Awards ~ ukmva; uk mvas | 2022
80 NME Awards ~ nme | 2013 and 2014 (back in the 1D days)
100 Swiss Music Awards | 2023
100 APRA Music Awards ~ apra awards | 2023
100 British Arrows | 2023
100 Clio Awards ~ clios | 2020
100 D&AD Awards ~ d&ad; d and ad awards | 2023
100 Gaffa Awards ~ gaffa | 2021 and 2023
100 Hits FM Music Awards | 2022
100 MTV Video Music Awards Japan ~ mtv vmaj; vmaj | 2022
100 Music Producers Guild Awards ~ mpg awards | 2023
100 MVPA Awards | 2020 and 2022
100 Premios MUSA | 2022
100 Premios Odeón ~ premios odeon | 2023
100 Qmusic Top 40 Awards ~ qmusic awards | 2023
100 RTHK International Pop Poll Awards ~ rthk awards | 2022
100 TIFF Tribute Awards ~ tiff tribute | 2022, with the My Policeman cast
100 Žebřík Music Awards ~ zebrik; zebrik music awards | 2021 and 2023
''', dict='awards', nope={'BBC Music Awards': 'nominated (2017), never won!!', 'Mercury Prize': 'nominated (2022), didn\'t win!!',
                          'Academy Awards': 'no Oscar (yet)!!', 'Oscars': 'no Oscar (yet)!!', 'Emmy Awards': 'no Emmy!!',
                          'Golden Globe Awards': 'no Golden Globe!!', "Critics' Choice Movie Awards": 'nominated (2017)!!',
                          'Golden Globes': 'no Golden Globe!!', 'Emmys': 'no Emmy!!'}),
        own('niall', 'name a TV presenter or talk show host', 'hmm... not a TV presenter we know!!', PRESENTERS, dict='people',
            nope={'Simon Cowell': "a JUDGE, not a presenter!!", 'Louis Walsh': 'a JUDGE, not a presenter!!',
                  'Cheryl': 'a JUDGE, not a presenter!!', 'Sharon Osbourne': 'mostly a judge!!'}),
    ]
    return D


XMAS = '''
10 All I Want for Christmas Is You | Mariah Carey
25 Last Christmas | Wham!
25 Jingle Bells
25 Silent Night
25 Rockin' Around the Christmas Tree ~ rocking around the christmas tree | Brenda Lee
25 Jingle Bell Rock | Bobby Helms
25 Rudolph the Red-Nosed Reindeer ~ rudolph the red nosed reindeer; rudolph
25 We Wish You a Merry Christmas
40 Santa Claus Is Coming to Town ~ santa claus is comin to town | 1D sang it with Jimmy Fallon on classroom instruments (2014)!!
40 Let It Snow! Let It Snow! Let It Snow! ~ let it snow; let it snow let it snow let it snow | LIAM covered it (2019)!!
40 White Christmas | Bing Crosby
40 Feliz Navidad | José Feliciano
40 Fairytale of New York | The Pogues & Kirsty MacColl
40 Mistletoe | Justin Bieber
40 Santa Tell Me | Ariana Grande
40 Underneath the Tree | Kelly Clarkson
40 Have Yourself a Merry Little Christmas
40 It's Beginning to Look a Lot Like Christmas ~ its beginning to look a lot like christmas
40 Winter Wonderland
40 Frosty the Snowman
40 Deck the Halls
40 O Holy Night
40 Joy to the World
40 Little Drummer Boy ~ the little drummer boy
40 Carol of the Bells
40 Sleigh Ride
40 Baby, It's Cold Outside ~ baby its cold outside
40 A Holly Jolly Christmas ~ holly jolly christmas
40 It's the Most Wonderful Time of the Year ~ most wonderful time of the year
40 The Christmas Song ~ chestnuts roasting on an open fire
40 Santa Baby
40 The Twelve Days of Christmas ~ twelve days of christmas; 12 days of christmas
60 Merry Christmas Everyone | Shakin' Stevens
60 Driving Home for Christmas | Chris Rea
60 Step into Christmas | Elton John
60 Merry Xmas Everybody | Slade
60 Wonderful Christmastime | Paul McCartney
60 Happy Xmas (War Is Over) ~ happy xmas; happy christmas war is over | John & Yoko
60 Blue Christmas | Elvis
60 Christmas (Baby Please Come Home) ~ christmas baby please come home | Darlene Love
60 Run Rudolph Run | Chuck Berry
60 Here Comes Santa Claus
60 I'll Be Home for Christmas ~ ill be home for christmas
60 Silver Bells
60 Hark! The Herald Angels Sing ~ hark the herald angels sing
60 O Come, All Ye Faithful ~ o come all ye faithful
60 The First Noel ~ the first nowell
60 Away in a Manger
60 Do You Hear What I Hear?
60 God Rest Ye Merry Gentlemen
60 Mistletoe and Wine | Cliff Richard
60 Christmas Lights | Coldplay
60 Christmas Tree Farm | Taylor Swift
60 Snowman | Sia
60 My Only Wish (This Year) ~ my only wish | Britney Spears
60 Merry Christmas | Ed Sheeran & Elton John
60 You're a Mean One, Mr. Grinch ~ youre a mean one mr grinch
60 This Christmas | Donny Hathaway
80 Do They Know It's Christmas? ~ do they know its christmas; band aid | 1D sang the OPENING LINE on Band Aid 30 (2014)!!
80 Mary's Boy Child ~ marys boy child | Boney M.
80 Lonely This Christmas | Mud
80 Ding Dong Merrily on High
80 In the Bleak Midwinter
80 Once in Royal David's City
80 Good King Wenceslas
80 Grown-Up Christmas List ~ grown up christmas list
80 Cozy Little Christmas | Katy Perry
80 Santa's Coming for Us | Sia
80 8 Days of Christmas | Destiny's Child
80 Oh Santa! ~ oh santa | Mariah Carey
80 Text Me Merry Christmas | Straight No Chaser & Kristen Bell
80 Mele Kalikimaka
80 Someday at Christmas | Stevie Wonder
80 Thank God It's Christmas | Queen
80 2000 Miles | The Pretenders
80 Please Come Home for Christmas | the Eagles
80 Merry Christmas Darling | the Carpenters
80 Little Saint Nick | the Beach Boys
80 Christmas Time Is Here | Charlie Brown!!
100 All I Want (For Christmas) | LIAM!! (2019, on LP1)
100 Naughty List | LIAM with Dixie D'Amelio (2020)!!
100 Christmas Saves the Year | twenty one pilots
100 Wombling Merry Christmas | The Wombles
100 Christmas Wrapping | The Waitresses
100 What Christmas Means to Me | Stevie Wonder
'''

GUITARISTS = '''
10 Jimi Hendrix ~ hendrix
25 Eric Clapton
25 Jimmy Page
25 Slash
25 Eddie Van Halen
25 Brian May | Queen
25 Niall Horan ~ niall | NIALL!! ♥
40 Keith Richards
40 Ed Sheeran
40 John Mayer
40 Carlos Santana ~ santana
40 B.B. King ~ bb king
40 Chuck Berry
40 Kurt Cobain
40 Jack White
40 Prince
40 Stevie Ray Vaughan
40 David Gilmour
40 Pete Townshend
40 George Harrison
40 Angus Young
40 The Edge
40 Noel Gallagher
60 Johnny Marr
60 Mark Knopfler
60 Jeff Beck
60 Tony Iommi
60 Kirk Hammett
60 James Hetfield
60 Joe Satriani
60 Steve Vai
60 Dimebag Darrell
60 Randy Rhoads
60 Duane Allman
60 Les Paul
60 Django Reinhardt
60 Chet Atkins
60 Nile Rodgers
60 Tom Morello
60 John Frusciante
60 Jonny Greenwood
60 Mitch Rowland | Harry's guitarist!!
60 Lindsey Buckingham
60 Joni Mitchell
60 Bonnie Raitt
60 St. Vincent ~ st vincent
60 Orianthi
60 Billie Joe Armstrong
60 Matt Bellamy
60 Alex Turner
60 Ritchie Blackmore
60 Ace Frehley
60 Joe Perry
60 Richie Sambora
60 Muddy Waters
60 Robert Johnson
60 Buddy Guy
60 John Lee Hooker
60 Jerry Garcia
60 Neil Young
60 Bruce Springsteen
60 Keith Urban
60 Brad Paisley
60 Peter Frampton
80 Dan Richards | 1D's own guitarist!!
80 Sister Rosetta Tharpe
80 Andrés Segovia ~ andres segovia
80 Paco de Lucía ~ paco de lucia
80 Nita Strauss
80 Yngwie Malmsteen
80 Zakk Wylde
80 Synyster Gates
80 Mike Campbell
80 Dave Navarro
80 Josh Klinghoffer
80 Brian Setzer
80 Albert King
80 Freddie King
80 Wes Montgomery
80 Pat Metheny
80 Glen Campbell
80 Gary Moore
80 Rory Gallagher | Irish legend!!
100 Albert Collins
100 Tim Henson
100 Ichika Nito
100 Marcus King
'''

FIRE = '''
10 Liar
25 Higher
25 Tire ~ tyre
25 Wire
25 Choir
25 Desire
40 Hire
40 Admire
40 Inspire
40 Retire
40 Entire
40 Empire
40 Vampire | Olivia Rodrigo!!
40 Flyer ~ flier
40 Dryer ~ drier
40 Buyer
40 Expire
40 Require
40 Dire
40 Fryer ~ air fryer; frier
60 Acquire
60 Aspire
60 Attire
60 Sapphire | Ed Sheeran (2025)!!
60 Umpire
60 Conspire
60 Perspire
60 Transpire
60 Crier
60 Prior
60 Friar
60 Briar
60 Pyre
60 Lyre
60 Mire
60 Sire
60 Spire
60 Squire
60 Shire
60 Satire
60 Mariah | as in Carey!!
60 Messiah
60 Haywire
60 Live wire
60 Ire
80 Pariah
80 Jeremiah
80 Isaiah
80 Josiah
80 Quagmire
80 Tripwire
80 Hotwire
80 Barbed wire
80 Supplier
80 Shyer
80 Slyer
80 Dyer
100 Zachariah
100 Obadiah
100 Uriah
100 Hezekiah
100 Nehemiah
100 Occupier
100 Spryer
100 Wryer
100 Gyre
100 Byre
'''

DISNEY = '''
10 Let It Go | Frozen
25 A Whole New World | Aladdin · ZAYN sang it (2019, with Zhavia Ward)!!
25 Hakuna Matata | The Lion King
25 Under the Sea | The Little Mermaid
25 Circle of Life | The Lion King
25 How Far I'll Go ~ how far ill go | Moana
25 We Don't Talk About Bruno ~ we dont talk about bruno | Encanto
25 Part of Your World | The Little Mermaid
25 Be Our Guest | Beauty and the Beast
25 Can You Feel the Love Tonight | The Lion King
25 Do You Want to Build a Snowman? ~ do you want to build a snowman | Frozen
40 You've Got a Friend in Me ~ youve got a friend in me | Toy Story
40 I Just Can't Wait to Be King ~ i just cant wait to be king | The Lion King
40 Beauty and the Beast ~ tale as old as time | Beauty and the Beast
40 Colors of the Wind | Pocahontas
40 Reflection | Mulan
40 I'll Make a Man Out of You ~ ill make a man out of you | Mulan
40 Friend Like Me | Aladdin
40 Prince Ali | Aladdin
40 The Bare Necessities ~ bare necessities | The Jungle Book
40 Supercalifragilisticexpialidocious | Mary Poppins
40 A Spoonful of Sugar ~ spoonful of sugar | Mary Poppins
40 Bibbidi-Bobbidi-Boo ~ bibbidi bobbidi boo | Cinderella
40 When You Wish Upon a Star | Pinocchio
40 Whistle While You Work | Snow White
40 Heigh-Ho ~ heigh ho | Snow White
40 Kiss the Girl | The Little Mermaid
40 Poor Unfortunate Souls | The Little Mermaid
40 Go the Distance | Hercules
40 You'll Be in My Heart ~ youll be in my heart | Tarzan
40 I See the Light | Tangled
40 For the First Time in Forever | Frozen
40 Love Is an Open Door | Frozen
40 Into the Unknown | Frozen 2
40 You're Welcome ~ youre welcome | Moana
40 Surface Pressure | Encanto
40 Remember Me | Coco
40 Try Everything | Zootopia
40 Be Prepared | The Lion King
40 Once Upon a Dream | Sleeping Beauty
40 It's a Small World ~ its a small world | the theme parks!!
40 Life Is a Highway | Cars
40 Breaking Free | High School Musical
40 We're All in This Together ~ were all in this together | High School Musical
40 Get'cha Head in the Game ~ getcha head in the game | High School Musical
40 Start of Something New | High School Musical
40 The Best of Both Worlds ~ best of both worlds | Hannah Montana
40 The Climb | Hannah Montana: The Movie
60 I Wan'na Be Like You ~ i wanna be like you | The Jungle Book
60 Chim Chim Cher-ee ~ chim chim cheree | Mary Poppins
60 A Dream Is a Wish Your Heart Makes | Cinderella
60 Someday My Prince Will Come | Snow White
60 Gaston | Beauty and the Beast
60 Belle | Beauty and the Beast
60 I Won't Say (I'm in Love) ~ i wont say im in love; i wont say | Hercules
60 Zero to Hero | Hercules
60 Almost There | The Princess and the Frog
60 When Will My Life Begin | Tangled
60 Mother Knows Best | Tangled
60 Show Yourself | Frozen 2
60 In Summer | Frozen
60 Lost in the Woods | Frozen 2
60 Shiny | Moana
60 We Know the Way | Moana
60 What Else Can I Do? ~ what else can i do | Encanto
60 The Family Madrigal | Encanto
60 This Wish | Wish
60 Un Poco Loco | Coco
60 Cruella De Vil | 101 Dalmatians
60 Out There | The Hunchback of Notre Dame
60 Hellfire | The Hunchback of Notre Dame
60 Just Around the Riverbend | Pocahontas
60 Everybody Wants to Be a Cat | The Aristocats
60 Feed the Birds | Mary Poppins
60 Let's Go Fly a Kite ~ lets go fly a kite | Mary Poppins
60 I've Got No Strings ~ ive got no strings | Pinocchio
60 Yo Ho (A Pirate's Life for Me) ~ yo ho; a pirates life for me | Pirates of the Caribbean (the ride!!)
60 When She Loved Me | Toy Story 2
60 Hawaiian Roller Coaster Ride | Lilo & Stitch
60 Bop to the Top | High School Musical
60 What Time Is It | High School Musical 2
60 Fabulous | High School Musical 2
60 Gotta Go My Own Way | High School Musical 2
60 Nobody's Perfect ~ nobodys perfect | Hannah Montana
60 Rotten to the Core | Descendants
80 Something There | Beauty and the Beast
80 Two Worlds | Tarzan
80 Strangers Like Me | Tarzan
80 Son of Man | Tarzan
80 Friends on the Other Side | The Princess and the Frog
80 Fixer Upper | Frozen
80 Dos Oruguitas | Encanto
80 Waiting on a Miracle | Encanto
80 God Help the Outcasts | The Hunchback of Notre Dame
80 Topsy Turvy | The Hunchback of Notre Dame
80 He Lives in You | The Lion King II
80 The Siamese Cat Song ~ siamese cat song | Lady and the Tramp
80 Oo-De-Lally ~ oo de lally | Robin Hood
80 Bella Notte | Lady and the Tramp
80 Step in Time | Mary Poppins
80 Baby Mine | Dumbo
80 Pink Elephants on Parade | Dumbo
80 Real Gone | Cars
80 Strange Things | Toy Story
80 He Mele No Lilo | Lilo & Stitch
80 He Could Be the One | Hannah Montana
80 Ways to Be Wicked | Descendants 2
100 Savages | Pocahontas
100 Shadowland | The Lion King (Broadway)
100 Little April Shower | Bambi
100 Grim Grinning Ghosts | the Haunted Mansion
100 I'm Still Here ~ im still here | Treasure Planet
100 Trashin' the Camp ~ trashin the camp | Tarzan
'''

MARVEL = '''
10 Spider-Man ~ spiderman; spider man; peter parker
10 Iron Man ~ ironman; tony stark
25 Captain America ~ cap; steve rogers
25 Thor
25 Hulk ~ the hulk; bruce banner; the incredible hulk
25 Black Widow ~ natasha romanoff
25 Wolverine ~ logan
25 Black Panther ~ tchalla; t'challa
25 Deadpool
40 Doctor Strange ~ dr strange; dr. strange
40 Captain Marvel ~ carol danvers
40 Hawkeye ~ clint barton
40 Ant-Man ~ antman; ant man; scott lang
40 Scarlet Witch ~ wanda; wanda maximoff
40 Vision
40 Star-Lord ~ starlord; star lord; peter quill
40 Groot ~ i am groot
40 Rocket ~ rocket raccoon
40 Gamora
40 Storm
40 Professor X ~ charles xavier; professor xavier
40 Falcon ~ the falcon; sam wilson
40 Winter Soldier ~ bucky; bucky barnes
40 Daredevil
40 Nick Fury
40 Miles Morales
40 Loki | more of a villain, but we'll allow it!!
60 Drax ~ drax the destroyer
60 Cyclops
60 Jean Grey
60 Rogue
60 Gambit
60 Beast
60 Nightcrawler
60 War Machine
60 Shang-Chi ~ shang chi
60 Ms. Marvel ~ ms marvel; kamala khan
60 She-Hulk ~ she hulk
60 Moon Knight
60 Punisher ~ the punisher
60 Luke Cage
60 Jessica Jones
60 Iron Fist
60 Blade
60 Ghost Rider
60 Silver Surfer
60 Mister Fantastic ~ mr fantastic; reed richards
60 Invisible Woman ~ sue storm
60 Human Torch ~ johnny storm
60 The Thing ~ thing; ben grimm
60 Wasp ~ the wasp
60 Quicksilver
60 Mantis
60 Nebula
60 Okoye
60 Shuri
60 Valkyrie
60 Kate Bishop
60 Yelena Belova ~ yelena
60 Spider-Gwen ~ spider gwen; ghost-spider; gwen stacy
60 Venom | antihero... we'll allow it
80 Sersi | Eternals
80 Ikaris | Eternals
80 Thena | Eternals
80 Kingo | Eternals
80 Makkari | Eternals
80 Druig | Eternals
80 Phastos | Eternals
80 Gilgamesh | Eternals
80 Ajak | Eternals
80 Sprite | Eternals
80 America Chavez
80 Squirrel Girl
80 Colossus
80 Kitty Pryde ~ shadowcat
80 Psylocke
80 Emma Frost
80 Cable
80 Domino
80 Jubilee
80 Iceman
80 Angel
80 Adam Warlock
80 Sentry
80 Hercules
80 Black Bolt
80 Namor
80 Echo
80 Wonder Man
80 Wiccan
80 Ironheart
80 Red Hulk
100 Eros ~ starfox | HARRY!! (Eternals, 2021)
100 Pip the Troll ~ pip | Eros's sidekick, in Harry's scene!!
100 Havok
100 Polaris
100 Dazzler
100 Moondragon
100 Captain Britain
100 Medusa
100 White Tiger
100 Cloak
100 Dagger
100 Hulkling
100 Speed
100 Crystal
'''

PRESENTERS = '''
10 Ant & Dec ~ ant and dec; ant mcpartlin; declan donnelly; ant; dec
25 Holly Willoughby
25 Dermot O'Leary ~ dermot oleary | hosted The X Factor in 1D's year!!
25 Graham Norton
25 James Corden | Carpool Karaoke!!
25 Jimmy Fallon
25 Ellen DeGeneres ~ ellen
25 Oprah Winfrey ~ oprah
25 Jimmy Kimmel
25 Ryan Seacrest
25 Claudia Winkleman
25 David Attenborough
25 Jeremy Clarkson
40 Jonathan Ross
40 Piers Morgan
40 Davina McCall
40 Tess Daly
40 Bruce Forsyth
40 Alan Carr | Chatty Man!!
40 Rylan Clark | X Factor 2012!!
40 Stacey Solomon
40 Fearne Cotton
40 Nick Grimshaw | Harry's bestie!!
40 Greg James
40 Zoe Ball
40 Maya Jama
40 Emma Willis
40 Vernon Kay
40 Paddy McGuinness
40 Keith Lemon
40 Gary Lineker
40 Richard Hammond
40 James May
40 Lorraine Kelly
40 Gordon Ramsay
40 Michael McIntyre
40 Alison Hammond
40 Cat Deeley
40 Steve Harvey
40 Nick Cannon
40 Tyra Banks
40 Kelly Ripa
40 Kelly Clarkson
40 Drew Barrymore
40 Jay Leno
40 David Letterman
40 Conan O'Brien ~ conan obrien; conan
40 Stephen Colbert
40 Trevor Noah
40 Steve Irwin
40 Bear Grylls
40 Louis Theroux
40 Phillip Schofield
60 Caroline Flack | The Xtra Factor & Love Island
60 Konnie Huq | hosted The Xtra Factor in 2010!!
60 Olly Murs | The Xtra Factor
60 Reggie Yates
60 Chris Moyles
60 Laura Whitmore
60 Gok Wan
60 Clare Balding
60 Alan Titchmarsh
60 Susanna Reid
60 Ben Shephard
60 Kate Garraway
60 Eamonn Holmes
60 Ruth Langsford
60 Richard Madeley
60 Terry Wogan
60 Noel Edmonds
60 Cilla Black
60 Chris Evans | the broadcaster!!
60 Jamie Oliver
60 Noel Fielding
60 Sandi Toksvig
60 Mel Giedroyc
60 Sue Perkins
60 Romesh Ranganathan
60 Joel Dommett
60 Roman Kemp
60 Emma Bunton
60 Myleene Klass
60 Jeff Probst
60 Michael Strahan
60 Hoda Kotb
60 Savannah Guthrie
60 Al Roker
60 Robin Roberts
60 Wendy Williams
60 Andy Cohen
60 Carson Daly | The Voice!!
60 Bob Barker
60 Drew Carey
60 Pat Sajak
60 Vanna White
60 Alex Trebek
60 Ken Jennings
60 Seth Meyers
60 John Oliver
60 Jon Stewart
60 Craig Ferguson
60 Chelsea Handler
60 Tom Bergeron
60 Patrick Kielty | The Late Late Show (Ireland)!!
60 Stacey Dooley
60 Ross Kemp
60 Kirstie Allsopp
60 Phil Spencer
60 Nick Knowles
60 Dale Winton
60 Bradley Walsh
60 Jeremy Kyle
60 Jeremy Paxman
60 Fiona Bruce
60 Dick Clark
80 Ryan Tubridy | The Late Late Show (Ireland)!!
80 Gay Byrne
80 Angela Scanlon
80 Amanda Byram
80 Judy Finnigan
80 Karl Stefanovic
80 David Koch ~ kochie
80 Kirsty Young
80 Sarah Beeny
80 Dick and Dom ~ dick & dom
80 Steve Backshall
80 Chris Packham
80 Michaela Strachan
80 Anneka Rice
100 Kathryn Thomas
100 Josie Gibson
'''
