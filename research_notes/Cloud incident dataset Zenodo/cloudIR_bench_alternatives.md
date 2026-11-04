# CloudIR-Bench and Public Cloud Incident Datasets for AI Diagnosis Evaluation

## What is CloudIR-Bench?

### Takeaway
CloudIR-Bench is the first publicly available benchmark for root cause analysis (RCA) and mitigation prediction from production cloud incident reports, covering 950 incidents from five cloud systems, released with an open-source evaluation framework in October 2026.

### Cited Findings
- CloudIR-Bench contains 950 authentic production incident reports from five large-scale cloud systems: Atlassian (429), Google Cloud (176), GitHub (144), Microsoft Azure (120), and Google Workspace (81) — [arXiv HTML](https://arxiv.org/html/2610.29185)
- The dataset includes 911 root cause annotations and 832 mitigation strategies — [arXiv search result summary](https://arxiv.org/abs/2610.29185)
- It is described by the authors as "the first publicly available benchmark" of this kind — [arXiv HTML](https://arxiv.org/html/2610.29185)
- Full citation: Hoang Tran, Huong Ha, Tri Dang, Jeffrey Chan, Hongyu Zhang. "CloudIR-Bench: A Benchmark for Root Cause Analysis and Mitigation of Cloud Incidents." 33rd Asia-Pacific Software Engineering Conference (APSEC 2026). arXiv:2610.29185. DOI: https://doi.org/10.48550/arXiv.2610.29185 — [arXiv abstract](https://arxiv.org/abs/2610.29185)
- The companion paper is a preprint (v1 submitted 21 October 2026) accepted at APSEC 2026 — [arXiv abstract](https://arxiv.org/abs/2610.29185)

### Inferences
- Since the paper is from October 2026 and accepted at APSEC 2026, it is very recent and likely not yet widely cited; it should still be citable in a Wiley paper with a correct arXiv preprint citation.

### Gaps
- The dataset's GitHub repository (https://github.com/hoangtnm/CloudIR-Bench) returned HTTP 404 during retrieval; the license could not be confirmed from the repository directly. The arXiv page does not state a dataset license — only the arXiv paper distribution license. License suitability for Wiley publication requires confirming the GitHub repo license directly.

---

## Dataset Hosting and Access

### Takeaway
CloudIR-Bench is hosted exclusively on GitHub; no Zenodo or Hugging Face mirror was found.

### Cited Findings
- The paper's GitHub repository is at https://github.com/hoangtnm/CloudIR-Bench and contains the dataset, evaluation framework, and supplementary materials — [arXiv HTML](https://arxiv.org/html/2610.29185)
- No Zenodo DOI or Hugging Face dataset page for CloudIR-Bench was found in any search result — [arXiv abstract](https://arxiv.org/abs/2610.29185); [arXiv HTML](https://arxiv.org/html/2610.29185)

### Gaps
- The GitHub repository was not accessible during this research session (404). Whether the repository is public, private, or was renamed cannot be confirmed.

---

## Dataset Fields and Schema

### Takeaway
CloudIR-Bench records include free-form text fields for title, summary, impact, root cause, mitigation, and temporal metadata; field coverage varies by source cloud system.

### Cited Findings
- Fields present: Title, Summary, Impact, Root Cause, Mitigation, Long-term Mitigation, Updates, Severity, Status, Start_timezone, Start_time, End_timezone, End_time — [arXiv HTML](https://arxiv.org/html/2610.29185)
- Field coverage is incomplete: Impact is empty for Azure and GitHub; Updates is present for only 20 Azure reports — [arXiv HTML](https://arxiv.org/html/2610.29185)
- All text fields are free-form; they are not structured taxonomies or categorical labels out of the box — [arXiv HTML](https://arxiv.org/html/2610.29185)
- Each report was independently annotated by two authors (software engineering experts); disagreements resolved by discussion. Cohen's Kappa for Summary, Root Cause, and Mitigation: 0.89–0.91 for Azure/Google Cloud/Google Workspace, 0.63–0.64 for GitHub/Atlassian — [arXiv HTML](https://arxiv.org/html/2610.29185)

### Inferences
- The high inter-annotator agreement (Kappa 0.89–0.91) for three of the five systems suggests the annotations are reliable for ML training and evaluation. The lower agreement for GitHub/Atlassian (0.63–0.64) may indicate noisier labels for those subsets.
- For classification tasks, the Root Cause field would need post-hoc bucketing into categories, as it is free-form text rather than a predefined label taxonomy.

---

## License and Academic Publication Suitability

### Takeaway
The dataset license cannot be confirmed from public sources; this is the most critical gap for Wiley publication compliance.

### Cited Findings
- The arXiv page carries only the standard arXiv perpetual non-exclusive distribution license, which covers the paper, not the dataset — [arXiv HTML](https://arxiv.org/html/2610.29185)
- No dataset license is stated on the arXiv abstract page — [arXiv abstract](https://arxiv.org/abs/2610.29185)

### Gaps
- The GitHub repository was inaccessible (404); the LICENSE file in the repo cannot be read. The authors must be contacted, or the repository confirmed accessible, before claiming license compliance for a Wiley publication.

---

## Other Public Cloud Incident Datasets

### Takeaway
Several complementary public datasets exist for cloud incidents from AWS, Azure, and GCP, with varying annotation quality and license terms; the most suitable alternatives are the atlarge-research Zenodo dataset (CC BY 4.0, 3,087 rows, AWS + Azure + GCP) and the IntelligentDDS post-mortems collection (354 structured post-mortems from Azure, Google, and AWS).

### Cited Findings

#### atlarge-research / Cloud Incident Reports (Zenodo 14010282)
- **Full citation:** Xiaoyu Chu, Shashikant Ilager, Yizhen Zang, Sacheendra Talluri, Alexandru Iosup. "Leveraging LLMs for Structured Information Extraction and Analysis from Cloud Incident Reports." arXiv:2603.16818. GitHub: https://github.com/atlarge-research/llm-cloud-incident-extraction — [arXiv abstract](https://arxiv.org/abs/2603.16818)
- **Zenodo DOI:** https://zenodo.org/records/14010282 (v1, published October 2024) — [Zenodo record](https://zenodo.org/records/14010282)
- **License:** Creative Commons Attribution 4.0 International (CC BY 4.0) — confirmed on the Zenodo record page — [Zenodo record](https://zenodo.org/records/14010282)
- **Size:** 3,087 total rows (774 AWS, 127 Azure, 2,186 GCP); 460 labeled rows (150 AWS labeled, 95 Azure labeled, 215 GCP labeled) — [Zenodo record](https://zenodo.org/records/14010282)
- **Fields:** Structured dataset with labeled subsets; exact field names not visible from the Zenodo landing page; schema is described in the companion paper — [Zenodo record](https://zenodo.org/records/14010282)
- **Coverage:** 2016–2024 — [Zenodo record](https://zenodo.org/records/14010282)
- **Annotation:** Manually annotated subsets for extraction evaluation; metadata extraction accuracy ranges 75%–95% depending on dataset — [arXiv HTML](https://arxiv.org/html/2603.16818)

#### IntelligentDDS / Post-mortems-Analysis (GitHub)
- **Repository:** https://github.com/IntelligentDDS/Post-mortems-Analysis
- **Size:** 354 public post-mortems from three large-scale clouds (Azure, Google, AWS); 97.7% span 2015–2021 — [GitHub README](https://github.com/IntelligentDDS/Post-mortems-Analysis/blob/master/README.md)
- **Structure:** Unstructured post-mortems converted into structured form via a template (`anomaly_template.md`) covering fault life cycle (occurrence, detection, identification, mitigation) — [GitHub README](https://github.com/IntelligentDDS/Post-mortems-Analysis/blob/master/README.md)
- **License:** Not stated in the README; must be confirmed from the repo — [GitHub README](https://github.com/IntelligentDDS/Post-mortems-Analysis/blob/master/README.md)
- **Root cause labels:** No explicit root cause taxonomy or categorical labels found in the README — [GitHub README](https://github.com/IntelligentDDS/Post-mortems-Analysis/blob/master/README.md)

#### danluu/post-mortems (GitHub)
- **Repository:** https://github.com/danluu/post-mortems
- A community-collected list of public post-mortems from many organizations; serves as a starting point for other datasets (e.g., IntelligentDDS built on top of it) — [GitHub](https://github.com/danluu/post-mortems)
- **License:** Not confirmed in search results.
- **Structure:** Raw hyperlinks and summaries; no structured labels; not directly usable for classification without significant preprocessing — [GitHub](https://github.com/danluu/post-mortems)

#### AutoARTS / Azure Incidents (USENIX ATC 2023)
- **Full citation:** Pradeep Dogga, Chetan Bansal, Richard Costleigh, Gopinath Jayagopal, Suman Nath, Xuchao Zhang. "AutoARTS: Taxonomy, Insights and Tools for Root Cause Labelling of Incidents in Microsoft Azure." USENIX ATC 2023, pp. 359–372 — [USENIX ATC 2023](https://www.usenix.org/conference/atc23/presentation/dogga)
- Analyzed over 2,000 incidents from 450+ Azure services; builds a hierarchical multi-label root cause taxonomy — [USENIX ATC 2023](https://www.usenix.org/conference/atc23/presentation/dogga)
- The taxonomy is public at autoarts-rca-taxonomy.github.io; the raw incident data was **not publicly released** — [USENIX ATC 2023](https://www.usenix.org/conference/atc23/presentation/dogga)
- Not usable as an independent evaluation dataset, but the taxonomy is valuable for designing classification schemes.

#### EuroSys '23 / Cross-System Interaction Failures (CSI)
- **Full citation:** Paper: "Fail through the Cracks: Cross-System Interaction Failures in Modern Cloud Systems," EuroSys 2023. Artifact: https://github.com/xlab-uiuc/csi-ae — [GitHub artifact](https://github.com/xlab-uiuc/csi-ae); [Paper PDF](https://par.nsf.gov/servlets/purl/10427116)
- Dataset: CSVs of public-cloud incidents from Google, Azure, and AWS (11 cloud incidents) plus 120 failure cases from seven open-source systems — [GitHub artifact](https://github.com/xlab-uiuc/csi-ae)
- Small scale (11 real cloud incidents) limits use as a standalone evaluation set.

#### Cloud Uptime Archive (Zenodo, atlarge-research)
- **Zenodo DOI:** 10.5281/zenodo.14712442 (v0.1, January 2025) — [Zenodo](https://zenodo.org/records/14712441)
- **License:** MIT License — [Zenodo](https://zenodo.org/records/14712441)
- **Coverage:** Availability/failure traces from SaaS services (Atlassian, GitHub, Slack, Discord) and consumer web services; does NOT cover AWS/Azure/GCP infrastructure incidents directly — [Zenodo](https://zenodo.org/records/14712441)
- **Fields:** Per-service CSV traces with start time, end time, severity, and timestamp entries (value 0–1). Not incident reports with root cause labels — [Zenodo](https://zenodo.org/records/14712441)
- **Suitability:** Uptime traces, not incident description data; not directly suitable for incident diagnosis classification tasks.

#### AIOps Benchmark Datasets (arXiv 2208.03938)
- Three public real-world large-scale AIOps datasets targeting KPI anomaly detection and root cause localization, published to address the lack of public evaluation data — [arXiv](https://arxiv.org/abs/2208.03938v1)
- Exact dataset names, host, and license not confirmed from search results.

### Inferences
- The atlarge-research Zenodo dataset (CC BY 4.0) is the strongest alternative for independent ML evaluation: it has the largest raw size (3,087 rows), covers AWS + Azure + GCP, has a confirmed open license, and was curated by academic researchers at Vrije Universiteit Amsterdam.
- For classification experiments, its labeled subset (460 rows) is comparable in scale to the annotated portions of CloudIR-Bench.
- The IntelligentDDS collection could serve as a third independent evaluation set, but its license must be verified first.
- None of the alternative datasets have as high inter-annotator agreement scores as CloudIR-Bench's 0.89–0.91 Kappa for the three cloud systems; annotation quality is a differentiator for CloudIR-Bench.

### Gaps
- Exact field-level schema for the atlarge-research Zenodo dataset cannot be confirmed without reading the data files.
- IntelligentDDS license is unknown; this must be resolved before including it in a Wiley paper.
- danluu/post-mortems license is unknown.
- Whether the GitHub repository for CloudIR-Bench (hoangtnm/CloudIR-Bench) is currently accessible and publicly licensed remains unconfirmed (returned 404).

---

## Comparison Summary Table

| Dataset | Size (incidents) | Labeled | Cloud Providers | License | Hosted At | Root Cause Labels |
|---|---|---|---|---|---|---|
| **CloudIR-Bench** | 950 | 911 RCA, 832 mitigations | Atlassian, GCP, GitHub, Azure, GWS | Unknown (GitHub 404) | GitHub | Free-form text, human annotated (Kappa 0.89–0.91) |
| **atlarge-research / Zenodo** | 3,087 | 460 | AWS, Azure, GCP | CC BY 4.0 | Zenodo 14010282 + GitHub | LLM-extracted + manual annotation |
| **IntelligentDDS post-mortems** | 354 | Structured (no taxonomy) | AWS, Azure, Google | Unknown | GitHub | Fault life cycle template, no root cause categories |
| **EuroSys '23 CSI** | 11 cloud + 120 OSS | 11 cloud | AWS, Azure, GCP | Unknown | GitHub (xlab-uiuc/csi-ae) | Interaction failure types |
| **AutoARTS (Azure)** | 2,000+ | Yes (multi-label) | Azure only | Not released | Taxonomy public only | Hierarchical multi-label taxonomy (not public data) |
| **Cloud Uptime Archive** | Traces only | N/A | SaaS/consumer web | MIT | Zenodo 14712442 | No root cause |
