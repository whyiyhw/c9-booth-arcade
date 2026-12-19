# Demo video — script v4 (built)

Third blind-review pass (Neon, same channel that scored v1's film 13/25 and v2's draft
15/25) returned **15/25 flat** on v3 and named five concrete defects. Four were real and
are fixed here; one was wrong and is documented as wrong. **Picture 35.3 s.**

## What changed from v3

| Review finding | Verdict | Fix |
|---|---|---|
| "Cutting in at `R 19.9` starts after the keycap has already launched" | **Right.** Red-pixel probe of the frame: the centre burst peaks at 19.8–20.1, and 18.8–19.5 is the cap still seated. | In-point moved to `R 19.2`. |
| "The win card is placed before the panic countdown — chronological inversion" | **Right, and it was mine.** The card is the *end* of the round; the panic is *before* it. | Shots reordered: panic first, then card — final timings 11.3–15.0 and 15.0–19.3. |
| "Never says what problem or for whom — no Cloud9, no booth, no attendees" | **Right.** The rubric's Presentation line asks for exactly that, and v3 spent its words on timestamps instead. | Booth framing moved into shot 1; "walk up, click, survive" in shot 2; "convention Wi-Fi dies" in shot 7. |
| "`just tap` implies touch, but every remaining capture is a desktop browser" | **Right.** | Says "click". Honest about the device that was actually filmed (a laptop at a stand is the Category 3 target device). |
| "Shot 5's `one HTML file, no network` is unsupported by the panic footage, and repeats shot 7" | **Right.** | Shot 5 now only describes what is on screen (the board failing). The offline claim exists once, over the offline card — a still, not a recording (see "Still needs a human" item 2). |
| "End card is 6 s of dead air" | **Right.** | Cut to 4.5 s. |
| "The VO claims nineteen seconds while the clock reads 11 — contradiction" | **Wrong, but it exposed a real gap.** `timer = max(0, 30 - age)`, so the big number counts **time left**: at `age = 19` it reads `11`. The two are the same instant, not a contradiction. What was actually missing is that v3 never said the round is 30 seconds, so a judge had to do the subtraction. | Shot 1 now says "thirty-second game"; the shot list records that the clock counts down. |

## Shot list

`R` = `raw/take-round.mp4` (35.1 s, 1280×720@30) · `W` = WebStorm screen recording
(`raw/take-webstorm-v5.mp4`, 49.97 s, 1920×1080@30; the older 2560×1440
`raw/take-webstorm.mp4` is superseded) · `O` = the offline card. **Shot 7 is a still, not a recording** —
see "Still needs a human" item 2.

| # | In | Out | Dur | Picture | VO | wpm |
|---|---|---|---|---|---|---|
| 1 | 0.0 | 4.0 | 4.0 | `R 19.2–23.2` — cold, no fade: the orange ESC keycap launches off the board, burst, bugs pouring out. Title `BUG BASH — FIX ONE. GET TWO.` + `CLOUD9 × JETBRAINS · CATEGORY 3` at 1.6 | "Bug Bash: a thirty-second game for a Cloud9 booth." | 150 |
| 2 | 4.0 | 8.0 | 4.0 | `R 2.9–6.9` — already in play (the `HARD` click at 0.85 is not shown): first swat, split, `FIXED 7 → 19` (OCR both ends) | "Fix one bug, two spawn. Walk up, click, survive." | 135 |
| 3 | 8.0 | 11.3 | 3.3 | `R 12.2–15.5` — keycap pickup, chain reaction, `FIXED 35 → 47` | "Keycap bug: one click chains the board." | 127 |
| 4 | 11.3 | 15.0 | 3.7 | `R 24.0–27.7` — red panic tint, clock `07 → 04` (OCR of the countdown at `R 24.0 / 25.0 / 26.0 / 27.0` reads 07 / 06 / 05 / 04), board failing | "The last ten seconds, the board starts failing." | 130 |
| 5 | 15.0 | 19.3 | 4.3 | `R 30.8–35.13` (last frame) — `PATCHED! 91 FIXED / 103 SPAWNED` holds; `+1 BUG` crawls out at ≈31.6 and stays | "Ninety-one fixed. One bug still gets away." | 98 |
| 6 | 19.3 | 26.8 | 7.5 | `W` = `raw/take-webstorm-v5.mp4` **27.3–34.8**, cropped to the WebStorm client area `(0,29) 1843×1050` and pushed in 1.00× → 1.16×: the repo open in WebStorm with `prototypes/bugbash-v6/index.html` in the editor, and the results panel holding `88 warnings / 569 weak warnings / 26 grammar errors / 129 typos / 26 style suggestions`. The one UI event of the take — the CSS row turning blue and the right pane filling — lands at film 21.03 | "Built in WebStorm. The repo carries the project config and its inspection output." | 104 |
| 7 | 26.8 | 30.8 | 4.0 | `O` = `card-offline.png`, a still: `ONE FILE. NO INSTALL.` / `file:// — zero network` / `no build step · no dependencies · no server · works with the Wi-Fi dead`. **The real Wi-Fi-off screen recording does not exist and is not faked** | "Convention Wi-Fi dies. This is one file, offline." | 120 |
| 8 | 30.8 | 35.3 | 4.5 | End card on paper: repo URL, `MIT`, Pages URL | "Public repo, MIT. It runs on any laptop at the stand." | 147 |

No AI-generated footage. No phone segment. No third-party music.

## Numbers in the film, and where each comes from

| Claim | Evidence |
|---|---|
| `PATCHED! 91 FIXED / 103 SPAWNED` | OCR of `R 30.8` (`FIXED 91 SPAWNED 102`) and `R 35.1` (`91 / 103`) |
| the clock reads `11` when the cap launches | countdown runs 30→0 from `age`; `erupted` fires at `age>=19` |
| `FIXED 7 → 19`, `35 → 47` | `tesseract` on the HUD crops at those timecodes |
| "two spawn" | `hit(i)`: `if(b.l) for(let d of [-1,1]) spawn(...)` — one kill, two children |
| "one click chains the board" | `collect()` walks up to 5 nearest bugs; **no count is claimed**, because the filmed pickup is not a fixed number |
| "one file, offline" | `prototypes/bugbash-v6/index.html`, 528 lines, no imports, no assets; README "Offline" row records `file://` with zero external requests |
| "three findings, no errors" | **Removed from the film.** The IDE's own whole-project run shows `88 warnings / 569 weak warnings / 26 grammar errors / 129 typos / 26 style suggestions` on screen (12-19 re-record; the first take showed 89 / 565 / 11 / 91 / 16 — the panel is the live result list and it moves as the repo's Markdown is edited, which is why no number here is quoted in the VO), and `docs/ide/webstorm-inspection-bugbash-v6.txt` holds 3 lines only because that run was scoped to one file. Narrating "three findings" over a panel that says 88 is the exact kind of claim a judge checks. The line now asserts only what the repo does hold: the project config and the inspection output. |

## Audio

- **Voice: Edge TTS, `en-US-AndrewMultilingualNeural`**, one file per line in `vo/l1.mp3` … `vo/l8.mp3`.
  Generated with `gflow voice tts --provider edge` — keyless, and the only TTS path that works
  on this machine (`--provider gemini` wants `GFLOW_CLI_GEMINI_TTS_API_KEY`, an AI Studio key,
  which is empty here; a Google One AI Pro subscription covers Flow credits, not that key).
  The `edge-tts` dependency is not in this gflow install, so the lines were made from a
  throwaway venv (`uv venv` + `pip install edge-tts`); `vo/lines.txt` holds the exact text.
- **Timing.** Each line is delayed to its shot's start + 0.10 s. Two lines are longer than their
  shot and would have collided with the next one: L1 4.056 s into 4.00 s, L7 4.152 s into 4.00 s.
  Those two get `atempo` 1.014 / 1.038 — inaudible, and it stops the overlap. The build prints
  every line's duration against its window, so this cannot silently regress.
- **Bed**: `bed-quiet.wav`, synthesised locally with ffmpeg (`lavfi` sine + brown noise + slow
  tremolo), under shots 6–8 only, at −4 dB on top of what the file already is.
  Silence under gameplay is deliberate — the build has no audio engine (zero `AudioContext`
  in `index.html`), and faking it is worse than admitting it.
- **Loudness**: whole track normalised to **−16.0 LUFS** integrated, then `alimiter=0.95`
  (measured on the 12-19 cut: I −16.0 LUFS, LRA 2.9 LU, peak −1.3 dB).
- No third-party music, no generated ambience, no AI-generated footage.

## The ceiling is not in this script

Two independent reviews, three passes, and the score moved 13 → 15 → 15. Every point that
stayed lost is **Technological Implementation at 2/5**, and no edit can lift it: one
`Inspect Code` run on a 528-line file is what it is. The lift has to come from the repo —
`.idea/` committed, inspection output published, and a real account of what the AI agent
and the IDE actually changed while the game was built. That is a repo task, and it is
worth more than another rewrite of 35 seconds of English.

**As of 2026-12-18 that repo task is done, and the film was not re-cut for it.**
`.idea/` is committed (4 files), four inspection dumps are in `docs/ide/` (both runs,
both profiles — including the one whose `[ERROR]` count contradicts the other), and
`AI_SHOWCASE.md` records which agent did which job, why one of them was told not to
propose anything, and which claim was removed rather than stretched. Whether that lifts
2/5 to 3/5 is the reviewers' call, not this document's.

## Still needs a human

1. ~~The voice.~~ **Done** — Edge TTS, `en-US-AndrewMultilingualNeural`, 8 lines in `vo/`.
   Both earlier reviews docked Presentation for `say -v Samantha`; this is a different voice
   on a different engine, but it is still synthetic and a judge may still hear it. A human
   pass remains the better answer if there is time.
2. **Wi-Fi off on camera** (`O`, shot 7) — not recorded. This machine's default route is
   `en1` (Wi-Fi, 192.168.31.253), and the agent bridge, the model providers and Tailscale
   all ride that interface. Turning Wi-Fi off mid-session kills the recording session itself.
   Record this last, or drop the shot and keep the offline claim in the written description.
3. **Optional booth proof.** 5 s of a real person at a real stand would lift Potential
   Impact more than any line here. Without it the film claims only what it shows.

## Shot 6 — recorded, and what it actually shows

**Current take (12-19 re-record): `video/raw/take-webstorm-v5.mp4`** — 49.97 s, 1920×1080@30,
1500 frames. The earlier 2560×1440 take (`raw/take-webstorm.mp4`) is superseded: the display
had dropped to 1920×1080 and Snipaste's hover tooltip sat in the top-right corner of every
frame of the old take. For the re-record Snipaste was quit, WebStorm re-activated and the
recording restarted.

The frame is cropped to the WebStorm client area `(0, 29) 1843×1050` (menu bar, wallpaper
sliver and the right-hand Dock never enter the shot) and pushed in **1.00× → 1.16×**. The
on-screen results panel reads, before and after the UI event:

`Inspection Results 'Project Default' profile 88 warnings 569 weak warnings 26 grammar errors 129 typos 26 style suggestions`

with the tree `CSS 37 warnings 28 weak warnings` · `JavaScript and TypeScript 51 warnings
540 weak warnings` · `Proofreading 26 grammar errors 129 typos 26 style suggestions`.

**What moves in it.** Measured on all 500 frames decoded at 10 fps, exactly one frame-to-frame
change clears 0.15: `t = 29.00` (diff 1.66). At full 30 fps the event is two frames
(`29.000`, `29.033`): the **CSS row turns blue** (bg → `72,106,192`) and the right pane fills
with `Probable bugs / Unused selector`. Shot 6 uses **`27.3–34.8`**, so that event lands at
film **21.03**; the remaining 5.8 s are still, carried by the push-in and the editor caret
(3 px at x=972..993, y=386). Measured per-frame diff over the 7.5 s shot: mean **1.59**;
after the 0.25 s fade-in the minimum is **0.42** — the only two 0.00 diffs are inside the
fade itself, where the frame is still mostly paper.

**Why the VO says what it says.** The earlier line ("three findings, no errors") was true of
a *one-file* run and false of what the panel shows; the number in it is 88, not 3 — and it
was 89 in the first take, because the panel is the IDE's live result list and shifts as the
repo's Markdown is edited. That is exactly why the VO quotes no count and says only *"the
repo carries the project config and its inspection output."*

**The superseded take, for the record.** `raw/take-webstorm.mp4` (34.0 s, 2560×1440@30):
near-static over all 1020 frames, two real UI events — `16.03 s` the search dialog opens,
`19.20 s` it closes — panel then reading `89 / 565 / 11 / 91 / 16`. Its cut was `25.6–33.1`
with 1.00× → 1.18× (mean diff 2.78). It was replaced because of the visible Snipaste
tooltip in the top-right of the frame, not because the picture was wrong.

Two things neither take contains, and must not be claimed:

- The `AirPrompt-*.md` / `JetBrains AI Assistant` plugin banner was dismissed before
  rolling, so nothing on screen implies the AI plugin did the work.
- The panel was already populated from an earlier run when recording started, so the
  take shows a *re-run*, not first-time discovery. A judge cannot tell, but the description
  should say the inspection is re-runnable, which it is (`Code → Inspect Code`).
