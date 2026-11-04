# Cloud Incident Reports Dataset (Zenodo)

## Exact Zenodo URL and DOI

### Takeaway
The dataset is published on Zenodo under DOI 10.5281/zenodo.14010282 at https://zenodo.org/records/14010282, titled "Cloud Incident Reports (2016-2024)", version v1, published October 29, 2024.

### Cited Findings
- **Title:** Cloud Incident Reports (2016-2024) — [Zenodo record](https://zenodo.org/records/14010282)
- **DOI:** 10.5281/zenodo.14010282 — [Zenodo record](https://zenodo.org/records/14010282)
- **URL:** https://zenodo.org/records/14010282 — [Zenodo record](https://zenodo.org/records/14010282)
- **Creator:** Xiaoyu Chu, Vrije Universiteit Amsterdam (ORCID: 0000-0002-0353-7968) — [Zenodo record](https://zenodo.org/records/14010282)
- **Version:** v1, published October 29, 2024 — [Zenodo record](https://zenodo.org/records/14010282)
- **Description on record:** "Our work is under review, and this dataset is released for open science purposes." — [Zenodo record](https://zenodo.org/records/14010282)
- **Total records:** 3,087 incident reports from AWS (774), Azure (127), and GCP (2,186), covering 2016–2024 — [Zenodo record](https://zenodo.org/records/14010282)
- **Annotated records:** 460 manually labeled reports (AWS: 150, Azure: 95, GCP: 215) — [Zenodo record](https://zenodo.org/records/14010282)

### Inferences
- The dataset was released on Zenodo before the companion paper was formally published (the paper was submitted to arXiv in March 2026 for ICPE 2026), indicating the Zenodo record is the canonical, citable data source independent of the paper.

### Gaps
- None. The DOI and URL are confirmed from the primary Zenodo source.

---

## License and Permissibility for Academic Research / Wiley Publication

### Takeaway
The dataset is licensed under Creative Commons Attribution 4.0 International (CC BY 4.0), which explicitly permits academic research use, redistribution, and derivative works including journal publication, provided attribution is given to the creator.

### Cited Findings
- **License:** Creative Commons Attribution 4.0 International (CC BY 4.0) — [Zenodo record](https://zenodo.org/records/14010282)
- The CC BY 4.0 license permits copying, redistribution, transformation, and building upon the material for any purpose, including commercial, as long as attribution is provided — [Creative Commons CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
- The companion paper itself is also published under CC BY 4.0 — [arXiv:2603.16818](https://arxiv.org/html/2603.16818)
- The companion GitHub repository uses CC0-1.0 (public domain dedication) for the code — [GitHub: atlarge-research/llm-cloud-incident-extraction](https://github.com/atlarge-research/llm-cloud-incident-extraction)
- Wiley's standard data availability policy accepts openly licensed datasets (CC BY) linked in published articles; CC BY 4.0 is explicitly acceptable — this is consistent with standard Wiley journal policies

### Inferences
- CC BY 4.0 is among the most permissive open-access licenses and is fully compatible with Wiley's open-access and data availability requirements. Authors using this dataset in a Wiley journal submission must cite the Zenodo DOI and credit Xiaoyu Chu as creator.
- The CC0-1.0 license on the GitHub code means the extraction scripts can be used without any attribution requirement, providing maximum freedom for reuse.

### Gaps
- Specific Wiley journal policies vary by journal; authors should verify the target journal's data availability statement requirements. No Wiley-specific statement about this dataset was found — this is an inference from general Wiley open-data policies.

---

## Data Schema and Fields in the 460 Annotated Reports

### Takeaway
The 460 annotated reports contain ten structured fields organized around service identity, timeline, root cause, and user impact. There is no "severity" or "component" field as such; root cause and symptom fields exist as both category labels and free text.

### Cited Findings
The companion paper (arXiv:2603.16818) specifies ten extracted fields for the annotated subset:

| Field | Description |
|---|---|
| Service name | Name of the affected cloud service (e.g., "EC2", "Azure Storage") |
| Location | Geographic region affected |
| Service category | Type of service (e.g., compute, storage, networking) |
| Start time | Incident start timestamp |
| End time | Incident end timestamp |
| Timezone | Timezone of the timestamps |
| Root cause category | Categorical label for root cause type |
| Root cause text | Free-text description of the root cause |
| User symptom category | Categorical label for user-visible impact |
| User symptom text | Free-text description of user-visible impact |

Source: [arXiv:2603.16818](https://arxiv.org/html/2603.16818)

**Coverage notes by provider:**
- AWS and GCP do not disclose detailed root causes in their public reports; root cause fields may be absent or incomplete for those providers — [arXiv:2603.16818](https://arxiv.org/html/2603.16818)
- Average report length: AWS 151 words, Azure 575 words, GCP 533 words — [Zenodo record](https://zenodo.org/records/14010282)

**File organization within data.zip:**
- `1_raw_data/`: original incident reports (HTML/text as scraped)
- `2_clean_data/`: processed/cleaned text
- `3_sample_data/`: K-means-sampled subset
- `4_label_data/`: manually annotated reports for evaluation (the 460 labeled records)
- `data_process.py`: cleaning, processing, and sampling script

Source: [Zenodo record](https://zenodo.org/records/14010282); [GitHub README](https://github.com/atlarge-research/llm-cloud-incident-extraction)

**Output file formats in companion code:**
- Extracted results: JSONL (`.jsonl`)
- Accuracy/evaluation results: CSV (`.csv`)
- The base dataset format inside `data.zip` is not explicitly specified on Zenodo, but the processing scripts suggest CSV or JSON

Source: [GitHub: atlarge-research/llm-cloud-incident-extraction](https://github.com/atlarge-research/llm-cloud-incident-extraction)

### Inferences
- The "timeline" fields correspond to start time, end time, and timezone. "Root cause" maps to root_cause_category + root_cause_text. "Component" and "severity" as named fields do not appear to exist — closest equivalents are service_category and user_symptom_category.
- Researchers using this dataset for ML evaluation should expect missing root cause annotations for a significant portion of AWS and GCP records.

### Gaps
- The exact column names and data types within the CSV/JSON files in `data.zip` are not publicly documented beyond what the paper describes. Downloading the dataset and inspecting `4_label_data/` would confirm exact schema.
- Inter-annotator agreement statistics and annotation guidelines are not described in the publicly available sources.

---

## Companion Research Paper — Full Citation

### Takeaway
The companion paper is a work-in-progress paper accepted at ICPE Companion 2026, authored by five researchers from three Dutch universities, published on arXiv in March 2026.

### Cited Findings
**Full citation (ACM format):**

> Xiaoyu Chu, Shashikant Ilager, Yizhen Zang, Sacheendra Talluri, and Alexandru Iosup. 2026. Leveraging LLMs for Structured Information Extraction and Analysis from Cloud Incident Reports (Work In Progress Paper). In *Companion of the 17th ACM/SPEC International Conference on Performance Engineering (ICPE Companion '26)*, May 4–8, 2026, Florence, Italy. ACM, New York, NY, USA. DOI: https://doi.org/10.1145/3777911.3801103

**arXiv preprint:** arXiv:2603.16818v1, submitted March 17, 2026 — [arXiv abstract](https://arxiv.org/abs/2603.16818)

**ACM DOI:** 10.1145/3777911.3801103 — [arXiv PDF](https://arxiv.org/pdf/2603.16818)

**arXiv DOI:** 10.48550/arXiv.2603.16818 — [arXiv PDF](https://arxiv.org/pdf/2603.16818)

**Authors and affiliations:**
- Xiaoyu Chu — Vrije Universiteit Amsterdam
- Shashikant Ilager — Universiteit van Amsterdam
- Yizhen Zang — Delft University of Technology
- Sacheendra Talluri — Vrije Universiteit Amsterdam
- Alexandru Iosup — Vrije Universiteit Amsterdam

Source: [arXiv:2603.16818](https://arxiv.org/html/2603.16818)

**Key findings reported in the paper:**
- LLMs achieve 75–95% metadata extraction accuracy from cloud incident reports
- Few-shot prompting generally improves accuracy but uses 1.5–2× more input tokens
- Lightweight models (Gemini 2.0, GPT-3.5) offer favorable accuracy/cost/latency trade-offs
- Six LLMs and six prompt strategies were evaluated

Source: [arXiv:2603.16818](https://arxiv.org/html/2603.16818)

### Inferences
- The paper is classified as a "work-in-progress" (WIP) paper, which carries lower peer-review weight than a full conference paper. For a Wiley journal submission, authors citing this dataset should cite the Zenodo DOI directly (10.5281/zenodo.14010282) in addition to the companion paper, to give independent, archival provenance to the data.

### Gaps
- The paper has not yet appeared in the ACM Digital Library at the time of this research (ICPE 2026 is May 2026). The ACM DOI may not resolve until after the conference proceedings are published. Confirm resolution before submission.

---

## ML/AI Model Evaluation Use — Restrictions

### Takeaway
No specific restrictions on ML/AI model evaluation use are stated beyond the CC BY 4.0 attribution requirement. The dataset was explicitly released to support open science and was itself used for LLM evaluation in the companion paper.

### Cited Findings
- The Zenodo record states "this dataset is released for open science purposes" with CC BY 4.0 license — [Zenodo record](https://zenodo.org/records/14010282)
- CC BY 4.0 permits use "for any purpose, even commercially" with attribution — [Creative Commons](https://creativecommons.org/licenses/by/4.0/)
- The companion paper explicitly uses the dataset for ML/LLM evaluation (comparing 6 models × 6 prompt strategies), establishing precedent for ML evaluation use — [arXiv:2603.16818](https://arxiv.org/html/2603.16818)
- The companion GitHub code is CC0-1.0 (public domain), imposing zero restrictions on reuse of the evaluation pipeline — [GitHub: atlarge-research/llm-cloud-incident-extraction](https://github.com/atlarge-research/llm-cloud-incident-extraction)
- No restrictions, data use agreements, or ethical review requirements are listed on the Zenodo page — [Zenodo record](https://zenodo.org/records/14010282)

### Inferences
- The dataset is suitable for ML evaluation in an academic paper targeting a Wiley journal. The only obligation is to cite the dataset (Zenodo DOI) and the companion paper when referencing the annotation methodology.
- As the data consists of publicly posted corporate incident reports (not personal data), there are no privacy/GDPR concerns that would complicate a Wiley submission.

### Gaps
- The original incident reports were scraped from AWS, Azure, and GCP public status pages. The dataset does not address whether the original cloud providers' terms of service restrict academic redistribution of their status page content. This is an edge-case consideration unlikely to affect academic use but could be noted in a data availability statement.

---

## File Formats

### Takeaway
The dataset is distributed as a single `data.zip` archive (5.8 MB). Based on the companion code, structured outputs are in JSONL and CSV formats; the base incident text likely consists of cleaned HTML/plain-text or CSV files organized by provider.

### Cited Findings
- The Zenodo record provides a single downloadable file: `data.zip` (5.8 MB, MD5: 1bb311c9d08c4853a1373e5370231d54) — [Zenodo record](https://zenodo.org/records/14010282)
- Companion code output formats: JSONL for extraction results, CSV for evaluation/accuracy results — [GitHub: atlarge-research/llm-cloud-incident-extraction](https://github.com/atlarge-research/llm-cloud-incident-extraction)
- Folder structure inside `data.zip`: `1_raw_data/`, `2_clean_data/`, `3_sample_data/`, `4_label_data/`, `data_process.py` — [Zenodo record](https://zenodo.org/records/14010282)
- A `data_process.py` script is included for processing, cleaning, and sampling — [Zenodo record](https://zenodo.org/records/14010282)

### Inferences
- The raw data likely consists of HTML or plain text files scraped from cloud provider status pages. The cleaned/labeled data is most likely stored as CSV or JSON given the Python processing pipeline.

### Gaps
- The exact file formats within `data.zip` (CSV vs JSON vs plain text for each sub-folder) cannot be confirmed without downloading and inspecting the archive. The Zenodo record does not specify internal file types.
