# Letter Bees

A phonics game for a young child on an iPad. It is separate from the Gatepass app and shares no code with it.

- **Picture words**: 165 photos in five levels, 3- to 7-letter words. Letters are tapped or dragged; each makes one sound, when it lands. Each letter placed is read together with the ones before it (c, ca, cat).
- **Spelling bee** (levels 6 and 7): 50 words with a spoken meaning and sentence, no photo, all 26 letters. Each letter says its name. The words are in `BEE1` and `BEE2`; clips are `w.`, `m.`, `s.` and the letter names `n.`.
- **Levels, stars, stickers**: The map is the home screen. Every level is open, and its circle fills with green as its words are finished. No Help earns 3 stars. Words that needed Help come back. Progress is kept in `localStorage` and in the artifact's `db` as `progress-1`.
- **Letter play**: up to eight letters in any order, always answered with something sensible. `read()` tries, in order: a recorded whole word (`w.`), the pronouncing dictionary (`say` in `index.json`, only words the rules get wrong), then the spelling rules (`smart()`: silent e, endings, syllables). Syllables without a clip are joined in the page from two pieces inside the vowel: `v.i.` + `0.i.nd` = "vind" (`join()`).
- **Your own words**: under the ? button. Photos go to the artifact's `assets` store, words and recordings to its `db` under the viewer's private `data/users/<id>`. This part works only on the published claude.ai page, not when served locally.

Run it: `cd phonics && python3 -m http.server 8000`, then open `http://localhost:8000`.

## Files

- `index.html`: the whole app, with no build step.
- `snd/*.mp3`: many short clips joined end to end, one file per starting sound. `snd/index.json` maps a clip key to `[file, byte offset, byte length]`.
  Keys: `k.a.t` = k+a+t, `k.a.` = "ka", `0.a.t` = "at", `c.k` = "kuh", `w.cat` = whole word, `p.well` = praise, `h.frog.3` = the blended start "fro" of a longer word.
  `join.mp3` holds the joining pieces and `dic*.mp3` the common words; both load quietly after the rest. Made by `tools/units.py`, `dic.py`, `recw.py`, `saymap.js`, `addpack11.py`. `fix.mp3` replaces short sounds that ended in a stray hiss (`tools/hissfix.py`).
  To add a level: add its words to a `B…` list and raise `TOP` in `index.html`, add photos and `w.` clips, `h.` clips where the start is a blend, and a `PARTS` entry for spellings the letter rules miss. Words with beats go in `SPLIT` or `SPLIT7`, with a `SAYS` entry where a beat is not read by the rules.
- `img/`, `credits.json`: photos from Open Images (CC BY 2.0) and their authors.
- `tools/`: the scripts that made the sounds (Kokoro voice, Apache 2.0) and picked the photos. They hold hard-coded scratch paths and are kept for reference.

## Public website version

`python3 tools/build_web.py OUT` makes a folder any static host can serve, at any address. It puts nothing online. From the same `index.html` it adds `window.SITE`, smaller WebP photos, the font, icons, `privacy.html` and `sw.js`.
With `SITE` set, own words, photos and recordings go to IndexedDB on the device instead of the Claude account, `sw.js` keeps every file for offline play, and a content policy blocks requests to other sites. `sw.js` lists a hash per file: after a rebuild only changed files are fetched, and the new version appears the next time the game is opened. `tools/site_test.js` checks all of this.
