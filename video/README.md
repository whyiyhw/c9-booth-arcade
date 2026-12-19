# Demo video

**`bugbash-demo.mp4` is v1 (1:26). It scored 13/25 in blind review and is superseded.**

| File | Status |
|---|---|
| `SCRIPT-v2.md` | 48 s draft — blind review 15/25, kept as the record of what was rejected |
| `SCRIPT-v3.md` | 37.3 s draft — blind review 15/25, kept for the defect trail |
| **`SCRIPT-v4.md`** | **35.3 s, built.** Fixes every finding v3's review confirmed, documents the one it got wrong. `bugbash-demo-v4.mp4` is the cut — see "Measured (v4)" below. |

**`video/*.mp4` and `video/raw/*.mp4` are git-ignored**, so none of the finished films or
the raw captures are in this repository — only the scripts, the VO cues, and the build
script are. Rebuilding needs the captures back; `rec_all.js` is committed so they can be
re-made.

## v1 — what is in it, and where each second comes from

| Time | Shot | Source |
|---|---|---|
| 0:00 | Macro beetle crawling on keycaps | `gflow video t2v`, Veo 3.1 Lite, native audio |
| 0:04 | Title card | Playwright render, 1920×1080 |
| 0:09 | Idle / attract loop | **real capture** of `prototypes/bugbash-v6` |
| 0:17 | "FIX ONE. GET TWO." | Playwright render |
| 0:20 | One full HARD round, through to the result card | **real capture**, real mouse swatting |
| 0:55 | The eruption | `gflow video t2v`, Veo 3.1 Lite |
| 1:01 | Phone portrait 390×844 | **real capture** |
| 1:14 | Keyboard ticking | `gflow video t2v`, Veo 3.1 Lite |
| 1:18 | "Built with WebStorm" | Playwright render |
| 1:23 | End card with repo URL | Playwright render |

Narration is 10 cues, each its own render, timed from `vo/cues.json`.

## Rebuild (v4 — the current cut)

```sh
python3 build-v4.py
```

Writes `bugbash-demo-v4.mp4`. 35.3 s, 1920×1080, H.264 + AAC. Inputs:

- `raw/take-round.mp4` — the Playwright capture of one HARD round (1280×720@30)
- `raw/take-webstorm-v5.mp4` — the WebStorm screen recording (49.97 s, 1920×1080@30),
  cropped to the WebStorm client area `1843×1050 @ (0,29)` so the menu bar, wallpaper and
  Dock never enter the frame. The 2560×1440 `raw/take-webstorm.mp4` it replaces is
  superseded (Snipaste's hover tooltip was in its top-right corner)
- `/tmp/v4cards/` — `title-tag.png`, `card-offline.png`, `card-end.png`, rendered by
  `v4cards.js` (committed; needs Playwright, set `PLAYWRIGHT_MODULE` if it is not installed
  here): `PLAYWRIGHT_MODULE=… node v4cards.js`
- `/tmp/bbart/bed-quiet.wav` — not committed, see the audio note below

No gflow footage, no AI clips, no third-party audio.

| # | In | Out | Source |
|---|---|---|---|
| 1 | 0.0 | 4.0 | `R 19.2–23.2` + title tag |
| 2 | 4.0 | 8.0 | `R 2.9–6.9` |
| 3 | 8.0 | 11.3 | `R 12.2–15.5` |
| 4 | 11.3 | 15.0 | `R 24.0–27.7` |
| 5 | 15.0 | 19.3 | `R 30.8–35.13` |
| 6 | 19.3 | 26.8 | `W 27.3–34.8`, cropped, push-in 1.00× → 1.16× |
| 7 | 26.8 | 30.8 | `card-offline.png` (still — the real Wi-Fi-off capture is still missing) |
| 8 | 30.8 | 35.3 | `card-end.png` |

Shot 6 needs the push: the current take (v5) has exactly one real UI event, at 29.00 s
(the CSS row turns blue and the right pane fills); everything else is the caret blinking.
The cut puts that event at film 21.03 and falls back on the push-in. Measured per-frame
diff over the 7.5 s shot: mean 1.59; after the 0.25 s fade-in the minimum is 0.42 (the two
0.00 diffs are inside the fade itself). The superseded 2560×1440
take was the same story with its two events at 16.03 s and 19.20 s (mean diff 2.78);
it was replaced because of the Snipaste tooltip, not because of the picture.

Audio: 8 Edge-TTS lines at each shot's start, `bed-quiet.wav` under shots 6–8, whole track at
−16.0 LUFS with `alimiter=0.95` (measured on the 12-19 cut: I −16.0 LUFS, LRA 2.9 LU, peak −1.3 dB).
`vo/l1.mp3` … `vo/l8.mp3` **are committed** (the cut depends on them, and they are small),
together with `vo/lines.txt`; the "gflow's audio path" note below says how they were made.
`bed-quiet.wav` is **not** committed — `build-v4.py` reads it from `/tmp/bbart/`, and its
ffmpeg `lavfi` recipe is in the note below.

## Rebuild (v1 — superseded)

```sh
python3 build.py
```

Inputs it expects (none are committed — the repo holds the shipping game, not the
video pipeline's intermediates):

- `raw/` — the three Playwright screen recordings. Re-make them with
  `rec_all.js` (same folder, kept alongside so the capture is reproducible).
- `/tmp/bbart/` — the gflow Veo clips, the music bed, and the rendered title cards.
- `/tmp/bbart/vo/` — the narration cues and `cues.json`.

## What could not be done with gflow's audio path

Two separate blockers, and only one of them still stands:

- **Music**: gflow has no music generation at all — `gflow audio generate` is ElevenLabs
  *sound effects* (needs `ELEVENLABS_API_KEY`, empty on this machine). There is no Lyria
  command, so nothing on this machine can make a score. The bed stays synthesised locally
  with ffmpeg (`lavfi` sine + brown noise + slow tremolo).
  **The exact ffmpeg invocation was not saved** — `bed-quiet.wav` is 86.0 s of 48 kHz
  s16 stereo sitting in `/tmp/bbart/`, and its recipe exists only as that one-line
  description. Re-generating it means re-deriving the command, not re-running one.
- **Gemini TTS**: `gflow voice tts --provider gemini` needs `GFLOW_CLI_GEMINI_TTS_API_KEY`,
  a Google AI Studio key. A Google One AI Pro subscription pays for Flow *credits* (1020
  currently) and gives access to the 30 Gemini voices in `gflow character voices` —
  `Achernar`, `Charon`, `Fenrir`, … — but it does not authenticate that endpoint.
- **Edge TTS worked** and is what the film uses: `gflow voice tts --provider edge` is keyless.
  It needs the `gflow-cli[tts]` extra, which this install lacks; rather than mutate the
  install, the lines were generated from a throwaway venv:
  `uv venv /tmp/ttsvenv && uv pip install --python /tmp/ttsvenv/bin/python edge-tts`.
  30 s per line, ~2 minutes for all eight.
- **Effect audio**: nothing to use. The v1 Veo clips carry their own ambience, but v4 uses
  zero generated footage, so there is none in this cut.

Every one of those choices is written down here so nobody has to guess later which
parts are generated and which are synthesised.

## Measured (v4)

| Check | Result |
|---|---|
| Duration | 35.33 s (cap is 180 s) |
| Container | H.264 1920×1080 30 fps, AAC 48 kHz stereo, `+faststart` |
| Loudness | I **−16.0 LUFS**, LRA 2.9 LU, peak **−1.3 dB** |
| No black frames | `blackdetect d=0.15 pix_th=0.10` → none |
| Browser/desktop leak | per-second OCR, t=1…35: `Inbox/YouTube/BUTLER/Gemini/Gmail/Chrome/Run inspection/Snipaste/hotkey` → 0 hits |
| Shot 6 moves | per-frame diff mean 1.59, min 0.42 (was 2.78 on the superseded 2560×1440 take) |
| Every VO line lands | measured per shot on the 12-19 cut: −20.2 / −20.6 / −20.1 / −20.2 / −20.0 / −19.9 / −17.6 / −18.8 dB, all inside their window; line 6 (5.5 s) ends by 24.9 s, leaving the rest of shot 6 to the bed |

## Measured (v1 — superseded)

| Check | Result |
|---|---|
| Duration | 86.0 s (cap is 180 s) |
| Container | H.264 1920×1080 30 fps, AAC 48 kHz stereo |
| Mean / peak volume | −22.1 dB / −4.2 dB |
| Digital-silence seconds | none |
| Every cut | verified non-uniform (no black or flat frames) |
