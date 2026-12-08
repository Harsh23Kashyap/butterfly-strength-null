# Exposure ledger

What was seen before the seal, and on which data.

| Date | What ran | Data seen | Outcome seen |
|---|---|---|---|
| 2026-12-06 | Burst and prefix count | ML100k, all 100,000 records (timestamps only) | 49,282 bursts; 18,696 edges in the first 9,600 |
| 2026-12-06 | scripts/baseline.py | ML100k snapshots N_b = 480 to 9,600 (development slice) | r_s per snapshot, both units, and a 50-permutation strength-shuffle null per snapshot |
| 2026-12-06 | Delta variants probe | ML100k N_b = 960, 4,800, 9,600 | r_s under signed and degree readings |
| 2026-12-06 | Discriminating-power calculation | results/baseline.json | null sd and observed minus null difference, development slice |

Not seen before the seal: any snapshot with N_b above 9,600. The evaluation cohort (N_b = 10,560 to 19,200) is cumulative, so its graphs contain every development edge; this overlap is stated in PROTOCOL.md.
