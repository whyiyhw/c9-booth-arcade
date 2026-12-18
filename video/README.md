# Demo video

`bugbash-demo.mp4` — 1:26, 1920×1080, H.264 + AAC. Under the 3-minute cap the rules
require, and it shows the build running on the device it was built for.

## What is in it, and where each second comes from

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

## Rebuild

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

`gflow audio generate` (ElevenLabs sound effects) needs `ELEVENLABS_API_KEY`; there is
none on this machine — verified in `~/.dsh/.env`, `~/.config`, the macOS keychain and
the environment. `gflow voice tts` needs `GFLOW_CLI_GEMINI_TTS_API_KEY` or the optional
`tts` extra, neither present. So:

- **Music bed**: synthesised locally with ffmpeg (`lavfi` sine + brown noise + slow
  tremolo), then attenuated 14 dB so it sits under the voice.
- **Narration**: macOS `say -v Samantha`, loudness-normalised to −16 LUFS.
- **Effect audio**: comes free with each Veo clip (its own generated ambience).

Every one of those choices is written down here so nobody has to guess later which
parts are generated and which are synthesised.

## Measured

| Check | Result |
|---|---|
| Duration | 86.0 s (cap is 180 s) |
| Container | H.264 1920×1080 30 fps, AAC 48 kHz stereo |
| Mean / peak volume | −22.1 dB / −4.2 dB |
| Digital-silence seconds | none |
| Every cut | verified non-uniform (no black or flat frames) |
