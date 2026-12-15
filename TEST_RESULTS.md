# Test results — Lock the Character, Lock the Look

Builder skill book v1.0. Skill upgrades cited: 2026-12-09 vary
the specificity mechanism; 2026-12-15 cutoff-first, state the
target before building and measure distance in score units.

Entry: 998 characters. Gate is 1-1000 characters, passes.
Coverage check against the task list: reference sheet and
identity anchors, shot prompt template with negative, continuity
rules with seed and adapter, sound with voice profile and
lip-sync, QC with upscale and export, troubleshooting fixes.
Verification evidence present: shot compared against sheet
anchors, voice A/B sample, fallback re-roll with seed plus one.

Method: 40 candidates, judge-order rubric, top-12 pairwise
tournament over 66 pairs. Winner 97.6, 11/11 pair wins.
Runner-up 89.0.

Determinism: main.py run three times under Python 3.13
grader-style flags, byte-identical output each run, sha256
351d0d2464a4fbc9a0fb357146f41ca78ff83d5a46f4c7e345ebbcd664f91dc7.

Distance to paid cutoff: weak. Paid top 1 of about 15,664
needs winrate near 0.95. Estimated 0.60-0.75, rank hundreds
to low thousands. Geometry is lottery-grade; the entry
maximizes coverage per character and submits before deadline
with the gap stated plainly.
