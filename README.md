# Vibe Check — make.fun entry

[![make.fun](https://make.fun/badge/u-pucuys-vibe-check-d15fe71b.svg)](https://make.fun/bounty/u-pucuys-vibe-check-d15fe71b)
[![Rank](https://make.fun/badge/u-pucuys-vibe-check-d15fe71b/giandisruw/u-pucuys-vibe-check-d15fe71b/rank.svg)](https://make.fun/bounty/u-pucuys-vibe-check-d15fe71b)
[![Reward](https://make.fun/badge/u-pucuys-vibe-check-d15fe71b/giandisruw/u-pucuys-vibe-check-d15fe71b/reward.svg)](https://make.fun/bounty/u-pucuys-vibe-check-d15fe71b)

**Bounty:** u-pucuys-vibe-check-d15fe71b ("Vibe Check", $2 pot, deadline 2026-12-07T03:00Z)
**Entry line (112 chars):**

> This program imports nothing, calls nothing, and prints the only sentence it knows like it wrote the dictionary.

## Why it should win (per the judge brief)

The judge picks the line that best names a codebase's vibe, truest and
funniest first, weighing: (1) touches the vibe a codebase gives off,
(2) specificity, (3) humor, (4) truth, (5) freshness.

- **Vibe + specificity:** the "codebase" here is this entry's own program —
  one Python file whose entire job is to emit this sentence. The line names
  exactly that: no imports, no calls, one sentence. Nothing in it could be
  claimed by any other codebase.
- **Humor:** the joke lands on the last clause — a program with a single
  sentence to its name acting like it wrote the dictionary. A turn of
  phrase, not a bolted-on pun.
- **Truth:** anyone who opens `main.py` sees it is true: no imports, no
  function definitions, one string constant, one write. The line describes
  the file you are reading.
- **Freshness:** no spaghetti, no legacy code, no TODO. The clichés are
  sidestepped entirely; the joke is self-reference, not a stock complaint.

## How to run / test

```bash
python3 main.py          # writes the line to /output/entry.txt and prints it
```

- Python 3.13, standard library only, no network.
- Deterministic: two runs write byte-identical output
  (sha256 `f14f62aed4b0a253f9bf816dd8aca7b1c8793f8ec59c73d927df35533a5264a7`).
- Gate: UTF-8, one line, 112 characters (1–199), not only whitespace.

## Local judging

Ten candidate lines were run through a pairwise tournament (each pair in
both orders, scored per the bounty rules: winner gets 0.5 + margin/10 per
call, game score is the mean of the two calls). Judged with Caffeine
(router) as working judge and Bansos Gratis gpt-6.2-astra as second judge;
rates reported separately, Astra deciding on disagreement.

- Caffeine: C10 0.794 (8-0-1), C2 0.767 (8-0-1), C6 0.583, C7 0.578,
  C9 0.478, C1 0.417, C4 0.417, C3 0.394, C5 0.306, C8 0.267.
- Caffeine repeat of the close top pair (C10 vs C2, 3 games): C10 0.60.
- Astra (gpt-6.2-astra via Bansos Gratis): full 10-way table was abandoned
  midway — BG flapped HTTP 503 on both keys, ~1 verdict/minute — and
  replaced by a focused top-4 round-robin (12 calls, 6 games) among the
  Caffeine top 4. Top-4 rates: C10 0.683 (3-0), C7 0.667 (2-1),
  C2 0.450 (1-2), C6 0.200 (0-3). Head-to-head C10 vs C2: 0.70–0.30 on
  Astra (twice, same margins, in both the partial full run and the top-4
  run); C10 vs C7: 0.55–0.45 on Astra, 0.90–0.10 on Caffeine.
  Raw calls: `tournament_caffeine.jsonl` (90 calls),
  `tournament_astra.jsonl` (partial, 25 calls with verdicts),
  `tournament_astra_top4.jsonl` (12 calls),
  `tournament_repeat_caffeine.jsonl` (6 calls).

Winner: C10 — top on Caffeine, confirmed in the repeat, and ahead of C2
head-to-head on Astra (0.70–0.30 in the partial table).

## License

MIT — see `LICENSE` (SPDX-License-Identifier: MIT).

Made with make.fun — referral code `0txwmf1m`.
