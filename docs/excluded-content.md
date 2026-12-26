# Excluded publication content

Only the 497 approved small-profile files and the public documentation/publication utilities in [publication-files.json](../publication-files.json) are allowed in this repository. The clean Kaggle folder uses its narrower upload allowlist.

| Excluded category | Reason |
|---|---|
| Original reference or course notebooks and course-specific audit/hash files | Not public dataset content; no source reference material is redistributed |
| Conversations, review prompts and private notes | Local review material |
| Original and later review ZIP archives and archive checksum sidecars | Internal review delivery artifacts; original copies remain separate |
| Original certification manifests, execution logs and XML reports | They certify different source snapshots and can contain internal context |
| Original generator source and development configurations | This publication is a dataset-only release; no new ML implementation or generator certification |
| Older unapproved data roots, smoke samples, intermediate attempts and larger profiles | Outside the approved 497-file inventory |
| Virtual environments, caches, editor settings, build outputs and Git metadata in uploads | Local development state, not data |
| Credential files, secrets and local absolute paths | Private material |

The public manifest retains only data-file integrity fields and approved dataset-version/manifest identities. It does not copy internal course-specific hashes or audit payloads. An unchanged approved metadata file can retain a generic legacy description; this does not include any original notebook or course material.

The original development directory is preserved. The publication process does not delete its files, rewrite history or alter its certification artifacts. Its existing ignore rules were not copied because they excluded approved data. In any Git repository, ignore rules alone do not remove already tracked material; inspect tracked files before a manual push.
