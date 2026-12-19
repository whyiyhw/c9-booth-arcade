# AI_SHOWCASE — what the agents actually did, and what they did not

This is the bonus write-up for the Cloud9 × JetBrains hackathon's "Best AI-Powered
Workflow Story" category. It describes the real build of BUG BASH: which AI agents
touched this repository, what each of them contributed, and — the part most write-ups
of this kind leave out — **which claim we could not make, and why we removed it instead
of stretching it.**

Everything below is checkable against files in this repository. Where a number comes
from an artefact that is *not* committed, it says so.

---

## 1. The toolchain, stated plainly

| Tool | Version | How it was used | Verifiable from the repo? |
|---|---|---|---|
| **WebStorm** | 2026.3.2, build `WS-263.9005.87` | The repository was opened, navigated and inspected in WebStorm. Its project configuration is committed. | **Yes** — `.idea/` (4 files), `docs/ide/*.txt` |
| WebStorm offline inspection (`inspect.sh`) | bundled with 2026.3.2 | `Analyze → Inspect Code` run over the whole repository, twice per profile — whole repo, then the shipping file alone — under a reduced profile on 12-17 and the default profile on 12-18. § 5 explains why the two disagree. | **Yes** — `docs/ide/webstorm-inspection-20261217.txt` (796 lines), `docs/ide/webstorm-inspection-bugbash-v6.txt` (3 lines), and the two `…-20261218-default-profile.txt` dumps (1,851 and 132 lines) |
| Google Flow (`gflow` CLI) | 0.119.0 | Concept art and key art for the prototypes | **Yes** — `prototypes/art/` (10 JPGs), provenance in `EXPERIMENTS.md` § 5.1 |
| **Junie** | — | **Not used.** See § 4. | — |

Two things this table deliberately does not say: that WebStorm wrote the code (it
didn't — agents did, in files WebStorm then inspected), and that Junie participated
(it did not).

## 2. The agents, and the division of labour

Three agents with three different jobs. The split is the interesting part, because
each was given the task it is bad at *less* of.

| Agent | Where it ran | Job | Why it got that job |
|---|---|---|---|
| **Astra** (`codex/gpt-6.3-astra`) | a second machine, reached over the network | **Proposed the game.** Its own hypothesis: a mechanical keyboard being eaten alive; every bug you kill splits into two smaller ones. | The human's instruction was explicitly *"do not give him ideas, let him think of something himself."* Astra wrote the concept and the first playable slice without a direction from anyone else. |
| **seek** (a local CLI agent) | the build machine | **Everything around the game**: deployment, re-testing Astra's builds, pixel measurement, art generation, and the blind-review harness. It was told *not* to propose directions. | Its weakness is invention; its strength is running the same check 200 times and reporting the exact number. |
| **web Gemini (Neon)** | a browser bridge, via `web-gemini` | **Judged, never authored.** It scored the demo-video scripts against the contest's five criteria, three separate times. | A model that has not seen the frames is a poor writer and a useful judge. It was given the text and nothing else. |

The first two roles exist because of a failure. Before Astra took over, `seek` had
proposed **seven directions in a row and the human rejected all seven** — an
auto-oscillator rhythm game, a billiards-style ricochet, a single-button timing game,
an overclock diver, a graze-and-dash shooter, a ticket-desk sim, and a chain-fire
fireworks toy. All seven are in `EXPERIMENTS.md` with their measured numbers and the
reason each was killed. The eighth direction was the one that survived, and it was the
one an agent other than `seek` came up with.

That is the honest lesson: **the agent that invented was not the agent that built, and
the agent that judged was not either.** Making one model do all three is what produced
seven dead prototypes.

## 3. The loop that produced the shipping build

Eight commits, 2026-12-15 → 2026-12-18. The method, as it actually ran:

1. **Astra writes a slice; `seek` measures it.** Not "looks good" — numbers. Frame rate
   from Chrome headless, console error count, and for one prototype a *pixel* audit: the
   dividing line was sampled in three regions and its brightness percentiles computed.
   That audit is why the line is bright now: its p90 was 47.5 (i.e. effectively not drawn),
   it is now p50 = 234, p90 = p99 = 255.
2. **The measurement found bugs the eye did not.** Five real defects in the TAB WARS
   prototype were caught by automation, including one where the win condition was
   hard-coded to one faction — a player who pushed the other faction to total victory
   was told they lost. A human playtester would have called that "feels unfair." The
   script called it a bug and named the line.
3. **Dead directions were killed by their own data, not by taste.** The fireworks
   prototype died because of a controlled experiment: the same nine seeds laid out at
   five different spacings. Score fell monotonically with spacing — 11,394 / 11,394 /
   8,737 / 35 / 35 — meaning "pack them as densely as possible" was the only axis. The
   direction's own stated kill-signal had fired. It was retired before a human ever
   played it.

## 4. The claim we removed

An empty `.junie/` directory existed in this repository for three days. The team's own
compliance audit (`docs/COMPETITION-GAPS.md`) had flagged JetBrains usage as the weakest
criterion, and an empty directory looks like evidence of intent.

**It is not evidence of anything.** Git does not commit empty directories — the directory
was not in the repository at all, and no judge would ever have seen it. Junie was never
installed on this machine and never ran a task here. So the directory was deleted on
2026-12-18 rather than left in place, and `docs/COMPETITION-GAPS.md` was rewritten to
record the actual situation instead of the aspirational one.

The same discipline applied to the demo video. Three blind reviews were run on it; the
first draft scored 13/25 and the reviewers' first note was that the AI-generated B-roll
and the text-to-speech weakened it. Both were removed — **the finished film now contains
zero generated footage**, and `SCRIPT-v3.md` records the removal with the reviewer's
wording. The voice is still synthetic (Edge TTS), and the script says so rather than
implying a human recorded it.

## 5. The inspection evidence — and the number in it that did not reproduce

This is the least flattering section of this document, which is why it is the longest.

Two pairs of WebStorm `inspect.sh` output are committed under `docs/ide/` — the same two
scopes run twice, once per profile:

| File | Run | Profile | Findings |
|---|---|---|---|
| `webstorm-inspection-20261217.txt` | 2026-12-17, whole repo | reduced | **665** |
| `webstorm-inspection-bugbash-v6.txt` | 2026-12-17, shipped file only | reduced | **3** |
| `webstorm-inspection-20261218-default-profile.txt` | 2026-12-18, whole repo | default | **1,709** |
| `webstorm-inspection-bugbash-v6-20261218-default-profile.txt` | 2026-12-18, shipped file only | default | **102** |

"reduced" is an inference, not a recorded profile name: the header of each dump lists the
`Inspection ID`s that ran, and the 12-17 pair's list is missing `JSUnusedGlobalSymbols` and
`CssUnresolvedCustomProperty`, both of which the 12-18 pair contains. Two inspections were
off. That is all the profile difference is.

**The 12-17 run reported zero `[ERROR]`. The identical source tree, re-run on 12-18 under
the default profile, reports 101.** That is the first thing a curious judge would have
found, and it is better to hand it over than have it found.

Why it happens: `CssUnresolvedCustomProperty` is documented as resolving CSS custom
properties **across files**, and the pages that use them here keep `:root` declarations and
their `var(--…)` uses in the *same* file — a shape the inspection evidently does not follow
within one file. The evidence for that reading, rather than for "the variables are
missing": it reports `Cannot resolve --ink custom property` at the very line that reads
`color: var(--ink)`, while `--ink` is declared twenty-one lines above it
(`prototypes/breakpoint/index.html` lines 10 and 31). I cannot prove from the dump alone
which resolution the inspection applied, so the claim is scoped to what is checkable:
**every one of the 101 sits on a line that references a variable the same file declares.**

All 101 errors are that one class, and they are in exact 1:1 correspondence with the
`var(--…)` occurrences in the repository. `var(--…)` appears **79 + 11 + 11 = 101 times**,
in exactly three files, and **nowhere else** (the other twelve HTML pages in the repo use
literal colours):

| File | `[ERROR]` lines | `var(--…)` occurrences | What they are |
|---|---|---|---|
| `prototypes/breakpoint/index.html` | 79 | 79 | all `CssUnresolvedCustomProperty` |
| `prototypes/index.html` | 11 | 11 | all `CssUnresolvedCustomProperty` |
| `index.html` (repo root) | 11 | 11 | all `CssUnresolvedCustomProperty` |

That the two counts match exactly is the whole argument: **not one error exists that is
not a `var(--…)` on a line whose variable is declared in the same file.** Four lines in
`breakpoint` carry a second occurrence on the same line (the corner crops at 56–59 each
write `var(--ink)` twice), which is why 79 occurrences sit on 75 distinct lines.

Verified against the source, not assumed:

- `prototypes/breakpoint/index.html` declares `--ink` at line **10** and uses
  `var(--ink)` at line 31. The inspection calls line 31 an unresolvable reference.
- The shipped file's 102 reports break down as **95 JS "unused symbol" warnings, and all
  95 are false positives** — 95 distinct symbols, each of which appears **at least twice**
  in the 528-line file, i.e. a declaration plus at least one reference. (`screenCanvas` is
  the easy example: declared at line 22, then used 6 times at lines 141, 160, 330, 332
  and 375 — the very lines that size the canvas and set its cursor.) Then **4 CSS
  "selector never used" warnings for `#levels`** (declared at lines 5, 6, 14, 15; used in
  the markup at line 18 and in the JS at lines 172, 179, 313, 337, 362, 417), and **3 real
  findings.**

  Why the JS inspection misses them I cannot prove from the output alone — the dump gives
  the `Inspection ID` (`JSUnusedGlobalSymbols`) but not the resolution it applied to a
  `<script>` block inside an HTML file. So the claim is scoped to what is checkable: **each
  of the 95 is referenced in the same file, at least once beyond its declaration.** The
  occurrence check is a one-liner and it prints nothing:

```sh
grep -oE 'Unused (constant|local variable|function) [A-Za-z_$]+' \
  docs/ide/webstorm-inspection-bugbash-v6-20261218-default-profile.txt | awk '{print $NF}' |
  sort -u | while read s; do
    n=$(grep -o "$s" prototypes/bugbash-v6/index.html | wc -l)
    [ "$n" -ge 2 ] || echo "$s appears only $n times"
  done
```

One more caveat, because it affects reproducibility: the inspection also covers this
repository's Markdown, so the total drifts by ~10 every time the docs are edited. Three
runs on 12-18 gave **1,709 / 1,719 / 1,719 findings** depending on what the `.md` files
looked like at that moment (only the 1,709 one is committed). The committed dumps are
**snapshots**, not a golden output — re-running today will not reproduce them
byte-for-byte, only approximately. The 101 errors and the 102-per-shipped-file will.

The three real findings on the shipping build, all deliberate:

| Line | Finding | Decision |
|---|---|---|
| 35 | `colour` — British spelling in a comment | cosmetic, kept |
| 156 | Comma expression in a single-line render loop | intentional loop packing; the file is one 528-line self-contained HTML page and byte size is a constraint at a booth |
| 341 | `e.buttons & 1` bitwise test | required by the Pointer Events spec to detect the primary button |

So the honest claim is **not** "0 errors, 3 findings." It is: *the inspection output is
committed for both runs and both profiles, the two runs disagree because two inspections
were off in the first one, and of the 102 reports on the shipping build, 99 are false
positives that can be checked against the source in a minute and 3 are deliberate.*

Which is also why the demo video's narration says *"the repo carries the project config
and its inspection output"* rather than *"three findings, no errors."* An earlier draft
said the latter. It was true of the **one-file, reduced-profile** run and false of the
whole-project one. The panel that appears on camera — in the current 12-19 re-record of
shot 6 (`raw/take-webstorm-v5.mp4`) — reads
`88 warnings / 569 weak warnings / 26 grammar errors / 129 typos / 26 style suggestions`;
the earlier take read `89 / 565 / 11 / 91 / 16`, and the committed 12-17 dump holds
`90 / 564 / 5 / 0 / 6`. The panel is the IDE's live result list, so it moves as the repo's
Markdown is edited; none of these is the same run as the dumps — which is exactly the
point: the dump is the CLI's plain output of a different run, and the 12-18 numbers
(810 / 762) are neither. Narrating a bare "three findings, no errors" over any of these is
the failure mode this section exists to avoid.

## 6. What a reviewer can re-run

```sh
# the whole-repo inspection, reproducing the 12-18 numbers
/Applications/WebStorm.app/Contents/bin/inspect.sh . "Project Default" /tmp/ide-out -format plain

# the shipped file alone
/Applications/WebStorm.app/Contents/bin/inspect.sh . "Project Default" /tmp/ide-v6 -d prototypes/bugbash-v6 -format plain

# the disagreement between the two committed runs
grep -c '\[ERROR\]' docs/ide/webstorm-inspection-20261217.txt                        # → 0
grep -c '\[ERROR\]' docs/ide/webstorm-inspection-20261218-default-profile.txt       # → 101

# the four dumps' finding counts quoted in the table above
grep -cE '  \[(WARNING|WEAK WARNING|ERROR|STYLE_SUGGESTION|GRAMMAR_ERROR)\]' \
  docs/ide/webstorm-inspection-20261217.txt                                         # → 665
grep -cE '  \[(WARNING|WEAK WARNING|ERROR|STYLE_SUGGESTION|GRAMMAR_ERROR)\]' \
  docs/ide/webstorm-inspection-20261218-default-profile.txt                         # → 1709

# that the 101 are false positives: declared here, reported unresolved there
sed -n '10p;31p' prototypes/breakpoint/index.html
# and that every error line carries a var(--…), with no undeclared variable anywhere
grep -o 'var(--[a-zA-Z0-9-]*' prototypes/breakpoint/index.html | sed 's/var(--//' |
  sort -u | while read v; do grep -q -- "--$v:" prototypes/breakpoint/index.html ||
  echo "undeclared: $v"; done                                                    # → prints nothing

# that the shipped file's "unused" reports are false positives
grep -c 'screenCanvas' prototypes/bugbash-v6/index.html                             # → 6, not 0
grep -n  'id="levels"' prototypes/bugbash-v6/index.html
grep -c  'bugbash-v6/index.html' docs/ide/webstorm-inspection-bugbash-v6-20261218-default-profile.txt
                                                                                    # → 102

# the shipping build is one file with no external references
grep -c 'http://' prototypes/bugbash-v6/index.html                                  # → 0
grep -c 'AudioContext' prototypes/bugbash-v6/index.html                             # → 0
```

The zero-`AudioContext` result is not a boast. The game is silent, the script says the
game is silent, and the demo video's audio notes say the gameplay sections are silent
on purpose — fabricating swat sounds over a build that has no audio engine was judged
worse than admitting the build has none.

## 7. Honest gaps

- **Junie never ran here.** It is free at the "Lite" tier with any JetBrains account,
  but its CLI authentication needs a browser login that this workflow could not perform
  unattended. `EXPERIMENTS.md` and `docs/COMPETITION-GAPS.md` both state this.
- **JetBrains Air was not used.** "air" in these documents is the *name of the second
  machine* Astra ran on, not the Air product. There is no `.air/` directory because
  there was no Air session.
- **One local-only measurement.** WebStorm's own task timer recorded 75.4 minutes of
  active work in this project. That figure lives in `.idea/workspace.xml`, which is
  correctly git-ignored as machine-local state and is therefore **not** in the
  repository — a judge cannot verify it, so it is cited here as context rather than as
  evidence.
- **The `.idea/` folder is configuration, not a transcript.** It proves the project was
  opened and configured in WebStorm. It does not prove every line was typed there. The
  narrative above is the honest version of what happened; the artefacts are what they
  are.
