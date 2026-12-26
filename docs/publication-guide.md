# Manual publication guide

The author approved CC BY 4.0 and Kaggle owner `hegde421201`. The target ID is `hegde421201/anvika-synthetic-ml-dataset`. Publication utilities only prepare and verify local files. They do not push, upload, authenticate or call a remote API.

## Local review

From the new repository root:

```console
python scripts/verify_publication.py
python -m pip install -r requirements-verification.txt
python scripts/verify_publication.py --rows --git
git status --short
git diff --cached --stat
```

The row-count option uses PyArrow for Parquet metadata and the standard CSV reader. JSON and NPZ files have no single tabular row count. SHA-256 checks require only the standard library. The manifest is a publication inventory, not a new source-code certification.

## GitLab — commands to run manually

Create an empty GitLab project named anvika-synthetic-ml-dataset in your chosen namespace. Do not initialize a conflicting remote README. Replace YOUR_PUBLIC_OR_NOREPLY_EMAIL and YOUR_GITLAB_NAMESPACE below. Keep credentials outside the repository.

```console
git config user.name "Ganesh Rama Hegde"
git config user.email "YOUR_PUBLIC_OR_NOREPLY_EMAIL"
git add --all
python scripts/verify_publication.py --git
git commit -m "Prepare approved synthetic dataset publication"
git remote add origin git@gitlab.com:YOUR_GITLAB_NAMESPACE/anvika-synthetic-ml-dataset.git
git push -u origin main
```

Local preparation initialized the repository and staged its files. The commit, remote-add and push commands are for manual use and have not been run. The branch is main, with no remote and no commit. All approved data is eligible for tracking. Data files are marked -text in attributes so Git does not normalize CSV/JSON line endings. Do not enable LFS or other clean/smudge transformations without rechecking the approved bytes and downstream availability.

## Build a clean Kaggle upload folder

Use a new sibling output directory. The builder refuses an existing destination and copies only its explicit public upload allowlist. It preserves every data byte and all public documentation. It excludes Git metadata, credential files, local environments, caches and the upload builder itself. The integrity verifier is retained for users of the data.

```console
python scripts/build_kaggle_upload.py --output ../anvika-synthetic-ml-dataset-kaggle-upload
python ../anvika-synthetic-ml-dataset-kaggle-upload/scripts/verify_publication.py --upload --rows
```

The upload folder contains all 497 approved files in their original directories. Its metadata title is Anvika Beauty Labs - Synthetic ML Dataset and its license ID is CC-BY-4.0. All public Markdown documents, schema JSON, license, manifest and verification utility are copied without changes. The [file allowlists](../publication-files.json) make repository/upload differences explicit.

## Kaggle — commands to run manually

Install and authenticate the Kaggle CLI using its official instructions outside the upload folder. Review the account, license, description and local verification output before running:

```console
kaggle datasets create -p ../anvika-synthetic-ml-dataset-kaggle-upload --dir-mode zip --keep-tabular --public
```

Directory mode zip includes nested directories; the default skip mode would omit them. Keep-tabular requests preservation of tabular formats instead of conversion to CSV. The public flag makes this a public remote action; it is not executed by any included script. These options are documented by the [official Kaggle CLI](https://github.com/Kaggle/kaggle-cli/blob/main/docs/datasets.md). Directory transport can package folders in archives. After a manual upload/download, restore the original relative folder layout as needed and rerun the verifier; this preparation does not claim to have checked a remote copy.

For a later approved update, manually use datasets version with the same directory and keep-tabular options, a new version message and reviewed metadata. Do not delete old versions as part of this preparation. The [official metadata specification](https://github.com/Kaggle/kaggle-cli/blob/main/docs/datasets_metadata.md) defines owner/slug and the CC-BY-4.0 identifier. No upload occurs here.

## License and attribution

Credit Ganesh Rama Hegde, link CC BY 4.0 and identify changes. The [official license summary](https://creativecommons.org/licenses/by/4.0/) and [legal code](https://creativecommons.org/licenses/by/4.0/legalcode.en) explain the terms. The publication's [license notice](../LICENSE.md), [research disclaimer](../DISCLAIMER.md) and [dataset card](../DATASET_CARD.md) apply to both destinations.
