# Dataset registry

REGULENS-EoA-SYNTH v1: 120 fictional applications, 474 document records, fixed seed 26261. PDF and raster documents contain explicit fictional markings and SYN institution/reference IDs. Train/development 60, validation 20, test 40. Templates 0/1/2 vs 3 vs 4/5, institutions, content hashes and reference IDs do not cross splits. A signed pair/issuer-key split test is not applicable because no PDF signature corpus or learned issuer model is used.

Manifest: generated/manifest.json, with JSONL and file checksums. Determinism and split-integrity tests ran. Ground truth is procedural scenario logic, not human-reviewed legal determinations. Twenty scenario families include missing/substituted evidence, dates, IDs, contextual intake changes, paid ledger without receipt, digital/scanned/unreadable inputs, outages/mismatches, duplicates, revision text and prompt injection. The master spec's entire 36-family stress matrix is not implemented.

FUNSD: publisher https://guillaumejaume.github.io/FUNSD/ ; dataset card https://huggingface.co/datasets/nielsr/funsd . Current card metadata was downloaded and hashed; image terms/source restrictions need review. No images acquired, no training or evaluation. The first sandbox attempt failed DNS; an allowed-network metadata retry succeeded. See acquisition/funsd.json.

SROIE: publisher repack https://github.com/jsdnrs/ICDAR2019-SROIE ; card https://huggingface.co/datasets/jsdnrs/ICDAR2019-SROIE . Publisher states CC-BY-4.0. Current card downloaded and hashed; no samples acquired or evaluated, no license accepted automatically. Receipts differ from institutional forms. See acquisition/sroie.json. A bounded sample fetch requires explicit --accept-license and a permitted network session.

No external benchmark images are in the distributed assets. Dataset-card copies stay in ignored data/external. DocTamper, DocLayNet, DocVQA, XFUND, MIDV and RVL-CDIP were not downloaded. No terms were bypassed, no large corpus download or training was started.

All product demonstration inputs and contact sheets are generated synthetic records. The government handbook is regulatory-source research, not a labeled document benchmark. No claim of public confidential AICTE submissions is made.
