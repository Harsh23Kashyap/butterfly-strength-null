# Paper selection

Checked 2026-12-06. Quick depth: candidates were screened in order and the first one that passed the feasibility gate was taken. Gate: CPU-only Apple laptop, free tools, code installable with pip or npm (a reimplementation on a pip library such as networkx counts when no author code exists), public data, a primary experiment that runs in about 15 minutes per run on a CPU (30 minutes with its clean rerun), a deterministic measured quantity preferred, and no wall-clock timing study. Four candidates were screened; candidates 1 to 3 failed and candidate 4 passed.

## Candidate 1: Low-Latency Sliding Window Connectivity

- Venue and year: arXiv preprint 2410.00884, v2 (2025-01-06), first posted 2024-10-01.
- Authors: Chao Zhang (University of Waterloo), Angela Bonifati (Lyon 1 University, CNRS and IUF), M. Tamer Özsu (University of Waterloo); Özsu is author 3 of 3. Affiliations read from the arXiv source main.tex.
- Open access: https://arxiv.org/abs/2410.00884v2
- Code: https://github.com/chaozhang-cs/lswc. Java with Maven (`mvn clean package`). No LICENSE file (raw.githubusercontent.com returned 404 for LICENSE and LICENSE.md on 2026-12-06).
- Data: a tarball on Google Drive linked from the README; license not stated.
- Gate: authorship pass; access pass; artifact fail (Java build, no license, so the code could only be used privately); compute fit fail (the README's benchmark command sets `-Xmx750g`); the headline results are index update latency and throughput, which are wall-clock timing measures. Result: fail.

## Candidate 2: Transient Concepts in Streaming Graphs

- Venue and year: arXiv preprint 2506.17451, v1 (2025-06-20).
- Authors: Aida Sheshbolouki, M. Tamer Özsu (University of Waterloo); Özsu is author 2 of 2.
- Open access: https://arxiv.org/abs/2506.17451v1
- Code: none linked in the paper source; the evaluation section says "All algorithms are implemented in Java (OpenJDK 17.0.12)".
- Data: not checked further after the artifact failure.
- Gate: authorship pass; access pass; artifact fail (no released code); the headline result is how many milliseconds ahead a drift signal fires, which is a timing measure. Result: fail.

## Candidate 3: TRL-Bench: Standardizing Cross-Paradigm Representation-Level Evaluation of Tabular Encoders

- Venue and year: arXiv preprint 2606.09323, v2; the repository README states NeurIPS 2026, Track on Evaluations and Datasets.
- Authors: 13 authors from CUHK Shenzhen, University of Waterloo, HKU, University of Sydney and Université Lyon 1; Özsu (University of Waterloo) is author 12 of 13; corresponding author Tianshu Yu.
- Open access: https://arxiv.org/abs/2606.09323v2
- Code: https://github.com/LOGO-CUHKSZ/TRL-Bench (default branch, commit 2b659c89f412e882364088a2fe46ec5237d0ca34), Apache License 2.0 (LICENSE read), pip installable.
- Data: Hugging Face logo-lab/trl-ctbench (CC BY-SA 4.0), logo-lab/trl-rbench (CC BY 4.0), logo-lab/trl-dlte (CC BY-SA 4.0), not gated.
- Gate: authorship pass; access pass; artifact pass; data pass; compute fit fail. The repository's docs/USAGE.md says a single cell runs "on one GPU (tens of minutes)" and lists "CPU memory: 32GB+ per job"; the paper reports about 1,200 L40S GPU-hours for the full benchmark. A conservative CPU estimate for even one encoder cell exceeds 15 minutes, and stored embeddings are pickle files. The paper is also outside his central area and he is a late co-author. Result: fail.

## Candidate 4: Scale-Invariant Strength Assortativity of Streaming Butterflies

- Venue and year: arXiv preprint 2111.12217, v1 (2021-11-24); the arXiv comment says "Submitted for publication". No published version was verified.
- Authors: Aida Sheshbolouki (University of Waterloo), M. Tamer Özsu (University of Waterloo); Özsu is author 2 of 2. Affiliations and emails read from the PDF author block.
- Open access: https://arxiv.org/abs/2111.12217v1 (41 pages).
- Code: none released; the paper says "We have implemented all algorithms in Java (OpenJDK version 11.0.11)". The measured quantity (Section 3.1, Equations 1 to 4) is fully specified, so it can be reimplemented in Python on numpy, scipy and networkx from pip. No third-party code is needed.
- Data: seven public user-item rating streams (KONECT and Netzschleuder). MovieLens 100k (943 users, 1,682 items, 100,000 ratings) is downloadable from https://files.grouplens.org/datasets/movielens/ml-100k.zip (HTTP 200 on 2026-12-06; GroupLens terms permit research use and forbid redistribution, so the file stays in the shared cache and is fetched by a script). Ciao (72,665 edges, the whole stream analysed in the paper) is a second option; its source and license still need to be confirmed at the design stage.
- Gate: authorship pass; access pass; artifact pass through reimplementation of a fully specified metric; data pass for MovieLens 100k; compute fit pass (the paper's ML100k analysis covers a prefix of 9,600 bursts with 18,696 edges and 6,492,834 butterflies at the 20th snapshot, Table 2, which a sparse-matrix butterfly count should handle on a laptop CPU in minutes; this is an estimate, unrun); scale pass (the claim is that the measure holds at every snapshot size, so a 20-snapshot prefix is the paper's own scale); the measured quantity, the strength assortativity localization factor, is deterministic and not a timing. Result: pass.

## Substance scores (candidate 4)

- Scientific value (30): 18. A new mixing measure for bipartite streams and an empirical regularity, checked on seven streams; no released code, so an independent recomputation adds information.
- Centrality (25): 18. Streaming graph analytics is one of his core areas; he is senior author of a two-author paper.
- Headroom (20): 14. Open questions a small study can test: whether the 0.15 to 0.2 band holds under the ambiguous counting choices, and how it compares with a degree-preserving null model.
- Scale invariance (15): 13. The claim is stated per snapshot and the ML100k prefix is small.
- Application and fit (10): 7. Deterministic, CPU-only, pip tools, one public dataset.
- Total: 70 of 100.

## Chosen paper

Chosen paper: Scale-Invariant Strength Assortativity of Streaming Butterflies (arXiv 2111.12217v1). It is the first of four screened candidates to pass the gate; candidates 1 and 2 have no usable code and report timing results, and candidate 3 does not fit a CPU in the time box. The result to reproduce is Section 4.1, Figures 3 and 4: the localization factor r_s = F1 minus 0.5 lies between 0.15 and 0.2 at almost all 20 burst-based snapshots, starting with MovieLens 100k.
