# Demo video — script v4 (shootable)

Third blind-review pass (Neon, same channel that scored v1's film 13/25 and v2's draft
15/25) returned **15/25 flat** on v3 and named five concrete defects. Four were real and
are fixed here; one was wrong and is documented as wrong. **Picture 35.3 s.**

## What changed from v3

| Review finding | Verdict | Fix |
|---|---|---|
| "Cutting in at `R 19.9` starts after the keycap has already launched" | **Right.** Red-pixel probe of the frame: the centre burst peaks at 19.8–20.1, and 18.8–19.5 is the cap still seated. | In-point moved to `R 19.2`. |
| "The win card is placed before the panic countdown — chronological inversion" | **Right, and it was mine.** The card is the *end* of the round; the panic is *before* it. | Shots reordered: panic (15.8–19.5), then card (19.5–23.8). |
| "Never says what problem or for whom — no Cloud9, no booth, no attendees" | **Right.** The rubric's Presentation line asks for exactly that, and v3 spent its words on timestamps instead. | Booth framing moved into shot 1; "walk up, click, survive" in shot 2; "convention Wi-Fi dies" in shot 7. |
| "`just tap` implies touch, but every remaining capture is a desktop browser" | **Right.** | Says "click". Honest about the device that was actually filmed (a laptop at a stand is the Category 3 target device). |
| "Shot 5's `one HTML file, no network` is unsupported by the panic footage, and repeats shot 7" | **Right.** | Shot 5 now only describes what is on screen (the board failing). The offline claim exists once, over the offline recording. |
| "End card is 6 s of dead air" | **Right.** | Cut to 4.5 s. |
| "The VO claims nineteen seconds while the clock reads 11 — contradiction" | **Wrong, but it exposed a real gap.** `timer = max(0, 30 - age)`, so the big number counts **time left**: at `age = 19` it reads `11`. The two are the same instant, not a contradiction. What was actually missing is that v3 never said the round is 30 seconds, so a judge had to do the subtraction. | Shot 1 now says "thirty-second game"; the shot list records that the clock counts down. |

## Shot list

`R` = `raw/take-round.mp4` (35.1 s, 1280×720@30) · `W` = WebStorm screen recording · `O` = offline screen recording.

| # | In | Out | Dur | Picture | VO | wpm |
|---|---|---|---|---|---|---|
| 1 | 0.0 | 4.0 | 4.0 | `R 19.2–23.2` — cold, no fade: the orange ESC keycap launches off the board, burst, bugs pouring out. Title `BUG BASH — FIX ONE. GET TWO.` + `CLOUD9 × JETBRAINS · CATEGORY 3` at 1.6 | "Bug Bash: a thirty-second game for a Cloud9 booth." | 150 |
| 2 | 4.0 | 8.0 | 4.0 | `R 2.9–6.9` — already in play (the `HARD` click at 0.85 is not shown): first swat, split, `FIXED 7 → 19` (OCR both ends) | "Fix one bug, two spawn. Walk up, click, survive." | 135 |
| 3 | 8.0 | 11.3 | 3.3 | `R 12.2–15.5` — keycap pickup, chain reaction, `FIXED 35 → 47` | "Keycap bug: one click chains the board." | 127 |
| 4 | 11.3 | 15.0 | 3.7 | `R 24.0–27.7` — red panic tint, clock `07 → 04` (OCR of the countdown at `R 24.0 / 25.0 / 26.0 / 27.0` reads 07 / 06 / 05 / 04), board failing | "The last ten seconds, the board starts failing." | 130 |
| 5 | 15.0 | 19.3 | 4.3 | `R 30.8–35.13` (last frame) — `PATCHED! 91 FIXED / 103 SPAWNED` holds; `+1 BUG` crawls out at ≈31.6 and stays | "Ninety-one fixed. One bug still gets away." | 98 |
| 6 | 19.3 | 26.8 | 7.5 | `W` = `raw/take-webstorm.mp4` **25.6–33.1**, cropped to the WebStorm window and pushed in 1.00× → 1.18×: the repo open in WebStorm with `prototypes/bugbash-v6/index.html` in the editor, and the results panel already holding `89 warnings / 565 weak warnings / 11 grammar errors / 91 typos / 16 style suggestions` | "Built in WebStorm. The repo carries the project config and its inspection output." | 104 |
| 7 | 26.8 | 30.8 | 4.0 | `O` — Wi-Fi off (menu bar, on camera), then the game running from `file://` | "Convention Wi-Fi dies. This is one file, offline." | 120 |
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
| "three findings, no errors" | **Removed from the film.** The IDE's own whole-project run shows `89 warnings / 565 weak warnings / 11 grammar errors / 91 typos / 16 style suggestions`, and `docs/ide/webstorm-inspection-bugbash-v6.txt` holds 3 lines only because that run was scoped to one file. Narrating "three findings" over a panel that says 89 is the exact kind of claim a judge checks. The line now asserts only what the repo does hold: the project config and the inspection output. |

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
  (measured: I −16.0 LUFS, LRA 3.3 LU, peak −1.3 dB).
- No third-party music, no generated ambience, no AI-generated footage.

## The ceiling is not in this script

Two independent reviews, three passes, and the score moved 13 → 15 → 15. Every point that
stayed lost is **Technological Implementation at 2/5**, and no edit can lift it: one
`Inspect Code` run on a 528-line file is what it is. The lift has to come from the repo —
`.idea/` committed, inspection output published, and a real account of what the AI agent
and the IDE actually changed while the game was built. That is a repo task, and it is
worth more than another rewrite of 35 seconds of English.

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

`video/raw/take-webstorm.mp4` (34.0 s, 2560×1440@30) exists and passes the checks:
no black frames (mean luma 109–123 across the take), one clean cut at 15.3 s, the game
source on screen with `const screenCanvas = document.querySelector('canvas')` legible,
`Code → Inspect Code` invoked, and the results panel filling with
`Inspection Results 'Project Default' profile 89 warnings 565 weak warnings 11 grammar
errors 91 typos 16 style suggestions`.

**That is why the VO line changed.** The earlier line ("three findings, no errors") was
true of a *one-file* run and false of what the panel shows. The take is real; the number
in it is 89, not 3.

**One defect in the take, and how shot 6 handles it.** Measured frame-by-frame over all
1020 frames of the crop, the take is a *near-static* recording: the only real UI events are
at **16.03 s** (the `All Classes / Project Files` search dialog opens) and **19.20 s** (it
closes). Everything else — including the window finally used (25.6–33.1) — is the editor
caret blinking (3 pixels at x=972..993, y=386). The first cut used 18.4–25.9 and was
therefore 224 frames of dead picture, diff 0.00; a judge reads that as a stalled render.

Shot 6 is now **`25.6–33.1` + a 1.00× → 1.18× push-in** (mean per-frame diff 2.78 over the
shot, never 0.00), so the frame moves although the UI does not. The alternative — taking
the 16.0–19.2 dialog window — was rejected: the dialog covers the code, and the consolidated
`Inspection Results` line does not exist as one readable string until after 23 s.

Two things the take does **not** contain, and must not be claimed:

- The `AirPrompt-*.md` / `JetBrains AI Assistant` plugin banner was dismissed before
  rolling, so nothing on screen implies the AI plugin did the work.
- The panel was already populated from an earlier run when recording started, so the
  take shows a *re-run*, not first-time discovery. A judge cannot tell, but the description
  should say the inspection is re-runnable, which it is (`Code → Inspect Code`).
