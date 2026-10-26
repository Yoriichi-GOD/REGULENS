# Private GitHub repository scope

Authorized by the owner on 26 October 2026: create a private GitHub repository and push REGULENS from its canonical Codex scratch folder. This authorizes source backup; no deployment or change of visibility is included.

Repository: https://github.com/Yoriichi-GOD/REGULENS

## Included

- Backend, frontend source, dependency lockfiles, simulation policies, scripts and local launcher/container configuration.
- User-supplied Pixel Noir art kit, application assets, font notices and provenance documentation.
- Frozen synthetic V2 corpus, benchmark protocol, original/candidate predictions, summaries, failure evidence, measurement limits and reproduction scripts.
- Technical documentation, question answers, presentation evidence assets and historical report packages, including their editable and exported deliverables and research delivery ZIPs.
- Current editable six-slide SIH submission deck at `Research/2026-10-26_REGULENS_SIH_Submission/deliverables/REGULENS_SIH26261_Team_SN.pptx`.

## Kept local

Installed Python/Node dependencies, compiled frontend output, compiler caches, runtime state, databases, generated signing keys, environment credentials and temporary benchmark stores are excluded. Raw benchmark predictions remain included. Research authoring scratch folders and chart-data scratch folders are excluded. Old `submissions/*.zip` deployment snapshots remain local because their source and evidence are retained separately.

Existing `data/generated/` and `data/external/` exclusions are retained. The V1 generator and its protocol/results remain available; the separate frozen V2 corpus is included. No local files or historical packages are deleted or rewritten.

`.gitattributes` disables automatic line-ending conversion so source/corpus evidence can retain its original bytes. A repository upload does not establish fresh-machine installation, production security, live issuer authentication or real-document accuracy. Existing synthetic measurement limits still apply. No project-wide open-source licence is selected.

## Completion checks

Before pushing: run backend tests and the frontend build; inspect every staged path for ignored runtime/credential files, scan staged text and Office/ZIP contents for credential signatures, check file sizes and verify frozen evidence hashes.

After pushing: verify the GitHub repository is PRIVATE and the remote main commit matches the locally reviewed commit. Store the upload receipt in the ignored local runtime folder.

Fresh pre-push regression on 26 October 2026: 42 backend tests passed (one dependency deprecation warning), and the TypeScript/Vite frontend build passed. The staged-file audit scanned known credential signatures and nested research archives, retained the frozen V2 corpus, and passed 979 existing source/corpus/report hash checks. These are software, packaging and integrity checks; no new benchmark or user-speed claim is made.
