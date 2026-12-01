# SignalRoot AI — Research Release and Zenodo Archive Checklist

## Verified in the repository

- README distinguishes the v0.9.0 local pilot from v0.9.1/v0.9.2 evaluation work.
- Research datasets and reports are present in `research/`.
- `research/phase2_report_baseline.json` contains 100 rows and 11 correct results (11% accuracy, 9% diagnostic coverage).
- `research/phase2_report_ai.json` contains 100 rows and 8 correct results (8% accuracy, 0% diagnostic coverage).
- `research/phase2_abstention_audit.json` records 79 validator rejections and 21 model-level abstentions, including two correct model-level abstentions and six correct validator fallbacks.
- The public evaluation uses author-defined labels and incomplete symptom descriptions. It does **not** establish production performance.

## Before publication

1. Confirm copyright ownership/contributor attribution. The existing historical notice is preserved in `NOTICE` and has not been reassigned to an individual.
2. Verify the dataset SHA-256 values recorded in `research/manifest.json` and `research/phase2_manifest.json` against the files in the exact commit selected for release.
3. Run `python -m pytest -q` and the documented no-cost baseline evaluation locally. Record the environment, test results, date, and commit SHA. Do not claim test execution based only on checked-in reports.
4. Scan source, research files and archives for credentials, personal data, and sensitive cloud identifiers. Confirm third-party dataset licensing and proper citations.
5. Confirm that the frozen commit contains every artifact referenced by the research manuscript. Archive the GitHub release source and the evaluation package together or as clearly linked deposits.
6. Review any publisher preprint/archiving restrictions before depositing the manuscript. Depositing open-source software is a separate decision.
7. Connect the repo at Zenodo's GitHub integration, then create a GitHub release for the reviewed commit. Alternatively, use Zenodo's manual software upload, **not both** for the same software version.
8. Verify the Zenodo record, metadata, file list and DOI after publishing.

## Suggested Zenodo software metadata

- Title: **SignalRoot AI: Evidence-Validated Cloud Incident Investigation Research Prototype**
- Resource type: **Software**
- Version: The GitHub release tag that corresponds to the frozen commit
- License: **Apache-2.0**, subject to attribution review
- Keywords: AIOps; Site Reliability Engineering; incident diagnosis; cloud observability; evidence validation; AWS; Python; FastAPI
- Repository: https://github.com/sumansetty12/SignalRoot-AI
- Description: Explain the read-only AWS collection architecture, optional LLM investigator, deterministic baseline, validation contract, and the two distinct 100-case evaluations, including limitations.

This checklist describes requirements for a defensible archive, not confirmation that all checks or a DOI have been completed.
