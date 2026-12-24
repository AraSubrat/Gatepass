# Letter box

A phonics game for a young child on an iPad. It is separate from the Gatepass app and shares no code with it.

- **Picture words**: 32 photos. Each letter placed is read together with the ones before it (c, ca, cat).
- **Letter play**: up to eight letters in any order, read as they are spelled.
- **Your own words**: under the ? button. Photos go to the artifact's `assets` store, words and recordings to its `db` under the viewer's private `data/users/<id>`. This part works only on the published claude.ai page, not when served locally.

Run it: `cd phonics && python3 -m http.server 8000`, then open `http://localhost:8000`.

## Files

- `index.html`: the whole app, with no build step.
- `snd/*.mp3`: many short clips joined end to end, one file per starting sound. `snd/index.json` maps a clip key to `[file, byte offset, byte length]`.
  Keys: `k.a.t` = k+a+t, `k.a.` = "ka", `0.a.t` = "at", `c.k` = "kuh", `w.cat` = whole word, `p.well` = praise.
- `img/`, `credits.json`: photos from Open Images (CC BY 2.0) and their authors.
- `tools/`: the scripts that made the sounds (Kokoro voice, Apache 2.0) and picked the photos. They hold hard-coded scratch paths and are kept for reference.
