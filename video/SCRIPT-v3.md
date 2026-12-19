# Demo video — script v3 (superseded by `SCRIPT-v4.md`)

> **Status: superseded.** The film that shipped is `video/bugbash-demo-v4.mp4`, cut to
> `SCRIPT-v4.md`. This file is kept as the record of what v3 said and why. One claim in
> it did not survive: shot 6's VO here reads *"three findings, no errors"* (shot list,
> shot 6; and the last row of the numbers table). That was true of the **one-file,
> reduced-profile** inspection only — the same source re-run under WebStorm's default
> profile reports 102 on that file, so v4 removed the line and narrates only what the
> repo holds. See `SCRIPT-v4.md` § "What changed from v3" and `AI_SHOWCASE.md` § 5.

Replaces `vo-cues.json` (v1, 1:26 → 13/25 blind review) and supersedes `SCRIPT-v2.md`
(the draft that blind review returned 15/25 on). **Picture 37.3 s.** Every cut is a
timecode inside footage that already exists, except shot 6 (WebStorm) and shot 7
(offline), which are new screen recordings.

## Division of labour — and why Astra is not the writer

| Role | Who | Why this role |
|---|---|---|
| Shot list, lines, timings | seek (local) | A writer who cannot scrub the footage invents timings the footage cannot fill. v1's worst line ("That is what a clean run still looks like") was written blind, and the board it sat over was still full of live bugs. |
| Blind judge of the written script | web Gemini (Neon) | Same channel that produced the 13/25. It scores; it does not author. |
| — | Astra (codex on air) | **Not reachable from this machine.** air's Paseo daemon answers on `100.109.35.47:6767` but returns `AUTH_REQUIRED` (no `PASEO_PASSWORD` here), ssh `22` is closed, and `3ede3d4` is not in this daemon's registry. Not used: a model that has not seen the frames is the wrong tool for this cut. |

## What the first review got right (fixed here), and what it got wrong

Verified against the source footage before writing a line. Two reviews exist, both
scoring the *text* against the same five criteria: v1's finished film 13/25, v2's
script 15/25. Both put Technological Implementation at 2/5 — that is the structural
weakness, and it is a repo problem, not a script problem (see the last section).

1. **Right — black open, AI B-roll, TTS, unedited 35 s round.** All four removed. No
   generated clip is used at all: 0 `gflow` frames remain in the film.
2. **Wrong — "the result-card line looks dishonest."** `raw/take-round.mp4` genuinely
   ends `PATCHED! 91 FIXED / 103 SPAWNED` and holds to the last frame (t=30.8→35.13,
   with `+1 BUG` crawling out at ≈31.6). No re-record needed: the v1 edit put the card
   up for ~2 s and narrated over it. v3 gives it 4.3 s and lands the gag.
3. **Wrong — "bring up the game's swat/split SFX."** `prototypes/bugbash-v6/index.html`
   has zero `AudioContext` / `new Audio`; the build is silent. v3 does not fake it.
   (If the booth game should have sound, that is a code change and a re-record — not a
   video edit. Open decision, see the end.)
4. **Right, and it caught my own error — "one tap clears five bugs."** The code caps
   the keycap chain at 5 (`collect()`, `for(let j=0;j<5&&bugs.length;j++)`), but that
   is a cap, not a guarantee: a Playwright probe of the live build measured **delta 2**,
   and OCR of the HUD shows the filmed pickup is also **not** 5 (`FIXED 35` at
   `R 12.2`, `47` at `R 15.7`, and the jump at ≈13.2 reads `+4`). The film now makes
   no count claim at all — a line saying "five" over frames showing four is the kind
   of small lie a judge uses to disbelieve the whole video.
5. **Right — four of my lines were unfilmable.** Measured words-per-second against each
   shot's duration: v2 had a 300 wpm line (18 words / 3.6 s) and two over 200 wpm. v3
   holds every line to 90–150 wpm, which is also what a human reads aloud at a stand.
6. **Right, and it changed the structure — the hook was at 12.6 s.** The most distinctive
   visual in the whole game (the Escape keycap blowing off) sat third. v3 opens on it
   cold at 0.0 (verified: `R 19.2–19.9` shows the cap launching, the burst landing at
   19.9, `FIXED 59` at that frame), and the result card — the only proof of a win —
   lands at 11.5 s, inside the first third.
7. **Right — v2 contradicted its own picture.** v2 said "no menu, no tutorial" while
   the frame it played over showed a cursor clicking `HARD`. v3 does not show the
   difficulty click at all (the round starts already in play at `R 2.9`), and the line
   no longer claims there is no menu — the menu is in the repo and the judge can see it.
8. **Right — v2 had 14 s of padding in a 48 s film.** The stats overlay (`30 s a round /
   1 file / 0 instructions / ~90 people an hour`) repeated what shots 1–5 already said,
   and the 8 s end card told viewers to "tap" a URL printed inside a video. Both cut.
   Nothing in v3 restates a fact the picture already showed with a counter on screen.

## Shot list

`R` = `raw/take-round.mp4` (35.1 s, 1280×720@30) · `W` = new WebStorm screen recording
· `O` = new offline screen recording. (`raw/take-attract.mp4` is dropped: an attract loop
says "here is a menu" and the film's job in the first 4 s is to say "here is a fight".)

| # | In | Out | Dur | Picture | VO | wpm |
|---|---|---|---|---|---|---|
| 1 | 0.0 | 4.0 | 4.0 | `R 19.9–23.9` — **cold open, no fade**: red ESC keycap blowing off, burst, bugs pouring from the exposed socket. Corner title `BUG BASH — FIX ONE. GET TWO.` appears at 2.0 | "Bug Bash. At nineteen seconds, the Escape key blows off." | 150 |
| 2 | 4.0 | 8.0 | 4.0 | `R 2.9–6.9` — already in play (the `HARD` click at 0.85 is **not shown**): first swat, the split, `FIXED 7 → 19` (OCR of the HUD at both ends of the shot) | "Fix one bug, two spawn. No tutorial, just tap." | 120 |
| 3 | 8.0 | 11.5 | 3.5 | `R 12.2–15.7` — keycap pickup, chain reaction across the board; the counter climbs `FIXED 35 → 47` across the shot (OCR of the HUD at both ends) | "Keycap bug: one tap chains across the board." | 137 |
| 4 | 11.5 | 15.8 | 4.3 | `R 30.8–35.13` (last frame) — `PATCHED! 91 FIXED / 103 SPAWNED` holds; `+1 BUG` crawls out at ≈31.6 and stays in frame | "Ninety-one fixed. And one bug still gets away." | 111 |
| 5 | 15.8 | 19.8 | 4.0 | `R 26.0–30.0` — red panic tint, clock `05→01`, board visibly failing | "The board starts failing. One HTML file, no network." | 135 |
| 6 | 19.8 | 27.3 | 7.5 | `W` — real WebStorm: project open, `Analyze → Inspect Code` runs, the three findings listed, one of them clicked open in the editor | "Built in WebStorm. Its inspection report is in the repo — three findings, no errors." | 120 |
| 7 | 27.3 | 31.3 | 4.0 | `O` — Wi-Fi switched off on camera, then `file://` dragged into the browser and the game running | "No install, no Wi-Fi. Open the file and it runs." | 150 |
| 8 | 31.3 | 37.3 | 6.0 | End card on paper: repo URL, `MIT`, Pages URL, `one file · 0 dependencies` | "Public repo, MIT. The link is in the description." | 90 |

Picture ends at **37.3 s**.

No AI-generated footage, no music from any third party, no phone segment.

## Numbers in the film, and where each comes from

| Claim | Source, checked |
|---|---|
| `PATCHED! 91 FIXED / 103 SPAWNED` | read off the frames at `R 30.8–35.1` |
| "nineteen seconds" | `if(age>=19&&!erupted)` in `index.html`. The film never explains the offset; the clock counting down from 30 shows `11` in the frame where the cap launches, which is the same instant. |
| "one tap chains across the board" | `collect()` walks the nearest bugs, up to 5 (`for(let j=0;j<5&&bugs.length;j++)`). The film claims no count, because the filmed pickup varies: OCR of the HUD reads `FIXED 35` at `R 12.2` and `47` at `R 15.7`. |
| "one HTML file" | `prototypes/bugbash-v6/index.html`, 528 lines, no assets, no imports |
| "no network" | README "Offline" row: opened as `file://`, zero external requests |
| "three findings, no errors" | `docs/ide/webstorm-inspection-bugbash-v6.txt` — exactly 3 lines, 2 `WARNING` + 1 `STYLE_SUGGESTION`, 0 errors |
| "no tutorial" | idle screen has one tap target and no text instructions |

Not in the film because it is not measured: booth throughput (`~90 people an hour`),
and any fps number for the phone. The 60 fps figure stays in the written description,
where it can be cited with its measurement method.

## Audio

- **Voice**: one pass, human, ~‑16 LUFS. Lines are 6–14 words so any reader can hold
  them; a re-timed line re-renders only that cue (`build.py` mixes from a cue table).
- **Bed**: the locally synthesised `bed-quiet.wav` only during shots 6–8, at ‑14 dB.
  Nothing under the gameplay — silence over a silent game is honest; a synth hum
  pretending to be arcade noise is not.
- No third-party music, no generated-clip ambience.

## Still needs a human

1. **The voice.** macOS `say` is a placeholder; it lost Presentation points twice.
2. **Booth-side proof, if it exists by January.** A 5 s clip of a real person tapping a
   real screen at a stand would lift Potential Impact more than anything in this cut.
   Without it, the film claims only what it shows.
3. **JetBrains depth is still the weakest criterion (2/5 in both reviews).** Seven
   seconds of `Inspect Code` proves the file was opened in WebStorm, not that it was
   *built* there. The honest fix is more evidence, not more runtime: the `.idea/` folder,
   the inspection output, and a `AI_SHOWCASE.md` describing what Junie/AI actually
   changed. That is a repo task, not a video task.
