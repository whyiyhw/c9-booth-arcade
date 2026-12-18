# BUG BASH — Cloud9 x JetBrains: Sky's The Limit Hackathon 2026

> **Category 3 (Event Mini Game)** entry — a 30-second booth mini-game you can learn by
> touching it once.

**One-liner:** A mechanical keyboard is being eaten alive. You swat the bugs. Every bug you
kill **splits into two smaller ones.**

```
FIX ONE. GET TWO.
```

## Play it

| | |
|---|---|
| **Live demo** | https://whyiyhw.github.io/c9-booth-arcade/ |
| **Single file** | [`prototypes/bugbash-v6/index.html`](prototypes/bugbash-v6/index.html) — 23 KB, zero dependencies, works offline via `file://` |
| **Prototype index** | [`prototypes/index.html`](prototypes/index.html) — all versions side by side |

The game is a **single self-contained HTML file**: no CDN, no external fonts, no images on
disk, no network calls. Everything — the photoreal beetles, the keyboard, the swatter — is
drawn with Canvas 2D at runtime.

## How it plays

1. **Idle screen is the poster.** Ivory keycaps, a glowing orange `ESC`, one iridescent beetle
   taking up half the frame. No instructions.
2. **First touch starts it.** Tap the beetle and you are in. Or pick a difficulty.
3. **30 seconds.** Swat bugs. Each kill splits into two smaller, faster ones. Level-0 bugs
   die for good, so you *can* save the keyboard — or drown in your own fixes.
4. **At 19 s the ESC key blows off** and 14–22 bugs crawl out from under the circuit board.
5. **Result screen:** `PATCHED!` or `INFESTED!`, plus `N FIXED / M SPAWNED`. On a win, one
   extra bug crawls out of the victory card one second later. **You fixed 111. The screen says 112.**

### Difficulty

Three tiers, picked on the idle screen. Tapping the beetle directly starts **NORMAL**, so the
game still works if nobody reads the buttons.

| | Speed | Bite damage | Eruption bugs |
|---|---:|---:|---:|
| NORMAL | 100% | 100% | 14 |
| HARD | 118% | 135% | 18 |
| INSANE | 140% | 175% | 22 |

Every round resets to NORMAL, so a booth machine can never get stuck on the hard tier.

## Controls

- **Mouse:** the cursor becomes an orange flyswatter. Click to slam, hold and sweep to hit up
  to three bugs in one stroke, click falling power-ups to use them. Standing still never
  auto-hits.
- **Touch:** your finger *is* the swatter. Tap bugs directly.
- **Keyboard:** none required.

## Special bugs

| Bug | Behaviour | Drop |
|---|---|---|
| **Bolt** (gold) | sudden dashes | ⚡ chain — clears up to 5 nearest bugs in sequence |
| **Frost** (ice) | spirals with fluttering wings | ❄ freeze — the whole field stops for 2.6 s |

## Build with JetBrains

Built in **WebStorm 2026.3** on macOS. The `.idea/` project configuration is committed
alongside the source as evidence (JetBrains project files, module + VCS mappings, read
straight from the repo).

A full **offline inspection** run through WebStorm's own `inspect` CLI is checked in under
[`docs/ide/`](docs/ide/):

- [`webstorm-inspection-20261217.txt`](docs/ide/webstorm-inspection-20261217.txt) — whole repo
- [`webstorm-inspection-bugbash-v6.txt`](docs/ide/webstorm-inspection-bugbash-v6.txt) — this build only

Three findings on the shipping build, all deliberate:

| Line | Finding | Decision |
|---|---|---|
| 35 | British `-our` spelling in a comment (`colour`) | cosmetic, kept |
| 156 | Comma expression in a single-line render loop | intentional loop packing for byte size |
| 341 | Bitwise `e.buttons & 1` | required by the Pointer Events spec to test the primary button |

## Verification

All numbers below were measured with Playwright against Chrome headless at 1280×800, and are
reproducible from the checked-in file.

| Check | NORMAL | HARD | INSANE |
|---|---|---|---|
| One tap then hands off | LOSE `1/24` | LOSE `1/30` | LOSE `1/37` |
| Hold without moving | LOSE | LOSE | LOSE |
| Active pursuit (~2 Hz) | WIN `144/145` | WIN `150/151` | WIN `150/151` |
| Frame rate | 60 fps | 60 fps | 60 fps |
| Console / page errors | 0 | 0 | 0 |

- **Phone:** 390×844 and 360×740 — `scrollWidth == clientWidth`, difficulty buttons ≥ 56 px tall.
- **Phone landscape:** 844×390 and 740×360 — no overflow.
- **Offline:** opened as `file://`, zero external requests, zero page errors.
- **Booth abuse:** 200 rapid stray taps — no crash, swat budget resets, no stuck freeze state.
- **Long-press across rounds:** holding through the result screen back to idle and releasing
  does **not** start a new round.
- **Memory:** 100 s idle — JS heap flat at 9.54 MB.

## Repository layout

```
prototypes/
  bugbash-v6/     shipping build (30 s, three difficulties)
  bugbash-v5/     previous build: special bugs + drops
  bugbash-v3/     first flyswatter build
  bugbash-v2/     result-screen punchline
  bugbash/        original build
  tabwars-astra/  the TAB WARS prototype we moved away from
  tabwars/        earlier TAB WARS slice
  overclock/  graze/  rig09/  bloom/  breakpoint/
                  earlier explorations, kept for the write-up
  index.html      prototype index
  shots/          automated screenshots used by the index
  art/            generated key art
docs/
  BLINDTEST-BUG-BASH.md    blind-test record sheet
  COMPETITION-GAPS.md      submission compliance audit
  ide/                     WebStorm inspection output
EXPERIMENTS.md            eight rounds of hypothesis + measured results
JAM.md                    one-page submission facts
HANDOFF-ASTRA.md          the hand-off that moved the build to a second machine
```

## Licence

MIT — see [LICENSE](LICENSE).
