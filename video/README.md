# Demo video

**`bugbash-demo.mp4` is v1 (1:26). It scored 13/25 in blind review and is superseded.**

| File | Status |
|---|---|
| `SCRIPT-v2.md` | 48 s draft — blind review 15/25, kept as the record of what was rejected |
| `SCRIPT-v3.md` | 37.3 s draft — blind review 15/25, kept for the defect trail |
| **`SCRIPT-v4.md`** | **35.3 s, shootable.** Fixes every finding v3's review confirmed, documents the one it got wrong. This is the cut to build. |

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
- `raw/take-webstorm.mp4` — the WebStorm screen recording (2560×1440@30), cropped to
  `1400×1000 @ (495,235)` so no browser tab or desktop can leak into the frame
- `/tmp/v4cards/` — `title-tag.png`, `card-offline.png`, `card-end.png`

No gflow footage, no AI clips, no third-party audio.

| # | In | Out | Source |
|---|---|---|---|
| 1 | 0.0 | 4.0 | `R 19.2–23.2` + title tag |
| 2 | 4.0 | 8.0 | `R 2.9–6.9` |
| 3 | 8.0 | 11.3 | `R 12.2–15.5` |
| 4 | 11.3 | 15.0 | `R 24.0–27.7` |
| 5 | 15.0 | 19.3 | `R 30.8–35.13` |
| 6 | 19.3 | 26.8 | `W 25.6–33.1`, cropped, push-in 1.00× → 1.18× |
| 7 | 26.8 | 30.8 | `card-offline.png` (still — the real Wi-Fi-off capture is still missing) |
| 8 | 30.8 | 35.3 | `card-end.png` |

Shot 6 needs the push: the take is near-static (the only real UI events are at 16.03 s and
19.20 s; everything else is the caret blinking, 3 px). Without it the shot measures 0.00
per-frame diff and reads as a stalled render. With it, 2.78.

Audio: 8 Edge-TTS lines at each shot's start, `bed-quiet.wav` under shots 6–8, whole track at
−16.0 LUFS with `alimiter=0.95` (measured I −16.0 LUFS, LRA 3.3 LU, peak −1.3 dB).
`vo/l1.mp3` … `vo/l8.mp3` are generated, not committed — see `vo/lines.txt` for the exact text
and the "gflow's audio path" note below for how they were made.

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
| Loudness | I **−16.0 LUFS**, LRA 3.3 LU, peak **−1.3 dB** |
| No black frames | `blackdetect d=0.15 pix_th=0.10` → none |
| Browser/desktop leak | per-second OCR, t=1…35: `Inbox/YouTube/BUTLER/Gemini/Gmail/Chrome/Run inspection` → 0 hits |
| Shot 6 moves | per-frame diff mean 2.78 (was 0.00 without the push-in) |
| Every VO line lands | measured per shot: −20.2 / −20.6 / −20.1 / −20.3 / −20.0 / −19.9 / −17.6 / −18.7 dB, all inside their window |

## Measured (v1 — superseded)

| Check | Result |
|---|---|
| Duration | 86.0 s (cap is 180 s) |
| Container | H.264 1920×1080 30 fps, AAC 48 kHz stereo |
| Mean / peak volume | −22.1 dB / −4.2 dB |
| Digital-silence seconds | none |
| Every cut | verified non-uniform (no black or flat frames) |
