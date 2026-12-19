# Demo video — script v2 (superseded by `SCRIPT-v4.md`)

> **Status: superseded twice** (v3, then v4 — the film that shipped is
> `video/bugbash-demo-v4.mp4`). Kept as the record of what v2 said and why it was
> rejected. Two claims in it are wrong against the committed evidence and were dropped
> in v3/v4: *"one tap clears five"* (the code caps the chain at 5 but the filmed pickup
> varies — see `SCRIPT-v3.md` item 4), and *"three inspections"* / *"three findings, no
> errors"* (true only of a one-file, reduced-profile run; the default profile reports 102
> on that file — see `AI_SHOWCASE.md` § 5).

Supersedes `vo-cues.json` (v1, 1:26, graded 13/25 by external blind review).
Target: **~48 s**, 1920×1080, English VO, no third-party audio.

## Who wrote what, and why

| Step | Who | Why |
|---|---|---|
| Shot list + VO lines | seek (local) | Every cut is keyed to a timecode in `raw/` that was checked frame by frame. A writer who cannot see the frames invents timings the footage cannot fill. |
| Blind read of the finished text | web Gemini | Same channel that produced the 13/25. It acts as judge, not author. |

## What the review got right, and what it got wrong

Verified against the source footage before writing a line:

1. **The round is a WIN, not a fake.** `take-round.mp4` ends `PATCHED! 91 FIXED / 103 SPAWNED`
   (frames at t=30.7–35.0). The reviewer's "result-card credibility gap" is a **cut problem**:
   the old edit left 0:49 on screen for ~4 s and put the card up for only ~2 s under a
   voice-over. No re-recording needed — only a different edit with a 4 s hold on the card.
2. **"Bring up the game's swat/split/ESC-pop SFX" is not possible as-is.** `prototypes/bugbash-v6/index.html`
   contains zero `AudioContext` / `new Audio`. The build is silent. Either the game gets sound
   (a code change, and a booth arguably wants it) or the video stays voice-only. Not smuggled in.
3. **The phone segment is cut, not fixed.** It was a 390×844 Playwright viewport, and the reviewer
   read it as such. The rules ask for footage *on the device it was built for* — for Category 3
   that is the booth browser, and a desktop capture **is** that device. A phone clip only
   re-introduces doubt unless it is shot on a real phone by a real hand.

## Shot list

`A` = `raw/take-attract.mp4` (8.3 s) · `R` = `raw/take-round.mp4` (35.1 s) · `W` = new WebStorm screen recording

| # | In | Out | Dur | Picture (exact source timecode) | VO line | Words |
|---|---|---|---|---|---|---|
| 1 | 0.0 | 3.4 | 3.4 | `A 0.0–3.4` attract screen, cold open (no fade from black), corner title `BUG BASH — FIX ONE. GET TWO.` | "At a booth, nobody reads instructions." | 6 |
| 2 | 3.4 | 9.0 | 5.6 | `R 1.0–6.6` tap HARD → play → first swat → split, counter climbs `FIXED 2 → 14`, `SPAWNED 5 → 35` | "So: no menu, no tutorial. You tap the beetle and the clock starts." | 13 |
| 3 | 9.0 | 12.6 | 3.6 | `R 12.2–15.8` frost keycap pickup → five-kill chain (`FIXED 36 → 44` in one tap) | "Every bug you fix splits into two smaller ones. Pick up a keycap and one tap clears five." | 19 |
| 4 | 12.6 | 18.2 | 5.6 | `R 18.4–24.0` ESC keycap blows off, red burst, bugs pour out of the exposed socket | "At nineteen seconds the Escape key blows off, and the board comes apart." | 13 |
| 5 | 18.2 | 21.6 | 3.4 | `R 26.4–29.8` red panic tint, timer `05 → 01` | "Thirty seconds. One HTML file. No network." | 7 |
| 6 | 21.6 | 26.4 | 4.8 | `R 30.6–35.1` card lands and **holds**: `PATCHED! 91 FIXED / 103 SPAWNED`, then the `+1 BUG` gag crawls out at t≈31.3 | "Ninety-one fixed, a hundred and three spawned. And the bug you missed is still crawling out." | 16 |
| 7 | 26.4 | 34.0 | 7.6 | `W` real WebStorm recording: project open, `Analyze → Inspect Code`, the 3 findings in `prototypes/bugbash-v6/index.html`, jump to line 341, one line of comment on why it stays | "Built in WebStorm. Three inspections on the whole game — the comma and bitwise warnings are the tricks that keep it at sixty frames, so they stayed, with a note." | 28 |
| 8 | 34.0 | 40.0 | 6.0 | `A` attract loop full-frame + typographic overlay: `30 s a round` / `1 file` / `0 instructions` / `~90 people an hour` | "Thirty seconds a round, zero onboarding: a booth line keeps moving." | 11 |
| 9 | 40.0 | 48.0 | 8.0 | end card: repo URL, license, QR code to the Pages build, `playable offline` | "Public repo, MIT. It is a link — tap it." | 8 |

Picture cut at 48.0 s. Cap is 180 s; padding is what lost Presentation points, not brevity.

## Numbers used, and where each comes from

| Claim in VO | Source |
|---|---|
| `91 FIXED / 103 SPAWNED` | read off the frames at `R 30.7–35.0` |
| "nineteen seconds" | `prototypes/bugbash-v6/index.html`, `if(age>=19&&!erupted)` |
| "one tap clears five" | `collect()`, `for(let j=0;j<5&&bugs.length;j++)` |
| "sixty frames" | `README.md` measured table, all three difficulties |
| "one HTML file, no network" | single 528-line `index.html`, zero external requests (README "Offline" row) |
| "three inspections" | `docs/ide/webstorm-inspection-bugbash-v6.txt` — 3 lines, all deliberate |
| "~90 people an hour" | **arithmetic, not measured**: 30 s round + ~10 s turnover = 40 s → 90/h. Mark it as an estimate in the submission text, or measure it on the night. |

## Still needs a human

1. **VO.** Lines are written at 130–150 wpm, one clause each, so any human can read them at a
   stand without a re-take loop. macOS `say` remains a placeholder only — it cost Presentation points.
2. **Phone footage (optional).** Only if shot on a real phone with a real hand, ≥5 s. Otherwise
   the mobile claim is dropped from the video and lives in the written description.
3. **WebStorm on screen for ~8 s.** The screen recorder works (`avfoundation`, 1920×1080 verified),
   but the IDE window has to be visible and undisturbed while `Analyze → Inspect Code` runs.

## Audio

- Voice: single pass, −16 LUFS, one line per cut so a re-timed line never re-renders the film.
- Bed: the existing locally synthesised `bed-quiet.wav` (sine + brown noise, −14 dB under voice).
  No third-party music, no generated-clip ambience — both were flagged as licensing/consistency risk.
- Game SFX: **absent** (see item 2 above). Do not fake them.
