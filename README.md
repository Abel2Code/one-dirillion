# 1D daily game

**The Official Unofficial One Dirillion Super Fan Game**: a daily One Direction trivia game made for Vivian, where rarer answers score more. When she does well it flashes "that's what makes you VIVIAN". Fan project.

## Play it

It's a static site: no build step and no backend. The level files are fetched, so it needs to be served over http rather than opened from disk:

    python3 -m http.server 8777        # then open http://127.0.0.1:8777/

Any static host works the same way (GitHub Pages, Netlify, Cloudflare Pages…): upload the folder as it is.

For testing, two URL options:

- `?today=2026-12-10` pretends it's that day, so you can play any quiz before it comes out.
- `?reset` forgets all saved progress in this browser.

## How it plays

- One quiz a day, five questions, one hosted by each boy. Quiz #1 is Wed Dec 9 2026 and the last, #23, is Thu Dec 31 2026. Before a quiz's day the shrine says when it drops. After the last day in `levels/index.json`, the newest quiz stays up.
- **Guessing**: 30 seconds a question and unlimited guesses. A wrong guess is rejected: the box shakes, the host falls over, the question's joke line shows with a red "nope! keep guessing!!" badge, and it costs nothing but time. The first right answer locks in and scores 10 / 25 / 40 / 60 / 80 / 100. When the clock hits zero, whatever is in the box is submitted, and only an empty or wrong box scores 0.
- **Matching** (`game/match.js`), all in the browser:
  - **No list while typing.** A guess that is a title or alias (case, accents, punctuation and word order aside) counts as typed. Anything else may get **one** reasonable match, and only ever a right answer, Krillion-style: the box changes to it, a note shows `“tay” → “Taylor Swift”`, and submitting again confirms it, or she keeps typing. What counts as a reasonable match:
    - the start of a title that fits only one thing, at least 3 letters and a third of the title ("lond", "los ang")
    - a whole later word of 5+ letters that's in only one title ("swift", "edwards", "beautiful")
    - every word started ("makes beauti")
    - extra words around the title ("thats what makes you beautiful", "thats what makes you beau")
    - a close typo
    - Vague guesses get nothing and she needs to type more: starts like "one" or "little", a word in lots of titles ("music" on the award-show question), a last name two people share ("hadid").
  - **Only right answers are ever proposed.** Wrong entries still compete, though: other songs, the question's decoys, and its list in `levels/dictionary.json` (world cities, every country, famous people, other award shows, famous non-1D songs). If a guess is closer to a wrong one, nothing is proposed and it's just rejected, so "shake it of" doesn't get steered onto a 1D song. A wrong title typed in full still gets its own line: "shake it off" → "that's Taylor Swift, not 1D!!".
  - Matching normalises case, accents, punctuation, `&` → and and a leading "the", and knows the hand-written aliases (`nyc`, `wmyb`, `5sos`, `tpwk`…).
  - A close typo means the number of typos allowed grows with length:
    - up to 3 letters: exact only
    - up to 7 letters: 1 typo, and not in the first letter
    - up to 12 letters: 2 typos
    - longer: 3 typos
  - When the clock runs out there's no time to confirm, so whatever is in the box counts if it's a title, a close typo, the whole title inside a longer guess, or a half-typed answer that can only be one thing (at least 4 letters, at least half the title).
  - It's kept strict on purpose. It only ever snaps to something in the question's pool, so a random word can't turn into 100 points.
- **Streak mode**: after 2+ answers, an average of 60+ switches to the sunburst and flashes VIVIAN. Dropping below 60 switches back.
- **Saving**: progress lives in `localStorage`, saved at the start of every question and after every answer. A refresh mid-question doesn't reset the clock. A finished day shows its recap instead of replaying. « prev | next » on the shrine moves through every quiz day. Days that haven't come yet are locked until their day, with a countdown on the shrine. To let them be played early instead ("sneak peek!! click 2 play the dec 10 quiz early"), set `PLAY_AHEAD = true` at the top of `game/game.js`.
- **The end**: after the last answer the results open by themselves (with one more VIVIAN first on a 60+ day). They list her five answers and a rarest answer for each question. Tapping a question opens every accepted answer to it, rarest first and colour-coded by rank, with her answer highlighted, a filter chip per rank (with counts) and a search box. There's also a "copy my score" button ("send my score" on phones, through the share sheet), in Wordle style:

      ♥ One Dirillion #1 ♥
      💛💛🩶💚💙
      275 pts

## Files

- `index.html`, `game/game.js`, `game/game.css`: the game. The screen is drawn at a fixed size (desktop 960×600, phone 390×844) and scaled to fit the window. On a phone, the game uses the part of the screen above the keyboard.
- `game/match.js`: answer matching. Pure functions, shared by the game and the tests.
- `lib/rig.js`, `lib/rig.css`: the dancing stick figures, shared by the game and the prototypes.
- `levels/index.json`: the list of quiz days.
- `levels/YYYY-MM-DD.json`: one file per day, 5 questions each, one hosted by each boy. Each question has:
  - Every correct answer with its points. An answer can carry `aka` spellings and a `credit` line shown after she answers.
  - A `why` line for wrong guesses, which can use `{album}`, `{single}`, `{words}`, `{first}`, `{artist}` or `{year}` from the catalog.
  - `nope` lines for specific wrong guesses.
  - A `pool`:
    - `"songs"` or `"solo"`: guesses are matched against the whole song catalog. A solo song given for a 1D question (or the reverse) gets its own line.
    - `"all"`: 1D and solo songs both count. Each answer names who sang it in `by` (`"1D"` or the artist).
    - `"own"`: guesses are matched against the question's answers plus its `decoys`.
- `levels/dictionary.json`: the suggestion lists (cities, countries, people, awards, songs with their artists). A question uses one through `"dict"`. Names here are wrong guesses with a gentle line: "hmm... not on our list :(", or "that's Taylor Swift, not 1D!!" for songs. A question can set its own line for these with `dictLine` (`{by}` and `{title}` fill in), e.g. "that's {by}, not Oasis!!". Anything that is also an answer to that question, or a spelling of one, is skipped automatically.
- `levels/catalog.json`: every 1D song (91, including deluxe / ultimate / yearbook / Japanese / Target edition tracks) and every solo album track and single through 2026. Each has album, year, edition, single year and aliases; solo songs can also carry `released` (when a single came out, if not the album year) and `feat`.
- `tools/make_levels.py`: the one-off generator that wrote the catalog and the first three days. It's kept as the record of where every answer came from (English Wikipedia album, discography, tour, X Factor series 7, member and awards pages, read 2026-12-08). The JSON files are the source of truth now; re-running the generator overwrites hand edits.
- `tools/make_december.py` and `tools/december/`: the same for quizzes #4–#23 (Dec 12–31) and the extended solo catalog. `d1.py`…`d5.py` hold four days each, `solo.py` the added solo albums, `lib.py` the helpers. Sources: English Wikipedia (album, discography, tour, X Factor, Coachella, Grammy, Carpool Karaoke, awards and member pages, read 2026-12-11), plus my own lists for the general-knowledge questions (flowers, golf terms, rhymes, Christmas songs and films, Disney songs, Marvel heroes, presenters, guitarists and so on). Running `python3 tools/make_december.py` rewrites those days.
- `tools/test_match.js`: matcher tests against the real levels (`node tools/test_match.js`).
- `public/heads/`: drop transparent PNG cut-outs of the heads here. Use `harry.png`, or several per person as `harry-1.png`, `harry-2.png`…, and the same for `niall`, `louis`, `liam` and `zayn`. They replace the paper placeholders, and extra cut-outs feed the "new cut-out" gag.
- `design/`: the prototypes, frozen as approved. `flow.html` is the chosen flow; `directions.html` holds the four original directions.

## Adding a day

1. Copy a day file to `levels/<date>.json`, set `quiz` and `date`, and write five questions (one per boy as `host`).
2. Add the date to `levels/index.json`.
3. Run `node tools/test_match.js`. It checks that every answer and alias in every day matches itself and that junk words never score.

Rarity points are estimates of how well known each answer is. There's no crowd to count, since Vivian is the only player.
