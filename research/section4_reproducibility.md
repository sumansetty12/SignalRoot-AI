# Section 4 Reproducibility Package
## SignalRoot AI — Phase 2 Independent Evaluation

---

## 4.1 Public Dataset Provenance

| Field | Value |
|-------|-------|
| Source DOI | 10.5281/zenodo.14010282 |
| License | CC BY 4.0 (commercial and academic use permitted, attribution required) |
| Citation | Chu et al., arXiv:2603.16818 (ICPE Companion 2026; ACM DOI 10.1145/3777911.3801103 not yet confirmed in Crossref — verify at doi.org before submission) |
| Frozen input file | research/phase2_cases.json |
| SHA-256 (phase2_cases.json) | 87fa913b16ba9c971b4d1718d60001a3812c3a6d6f426894359c37a703eccf59 |
| Total cases included | 100 |
| Total cases excluded | 136 |
| Provider distribution | Azure: 82, GCP: 18, AWS: 0 (AWS root_cause_category all blank or UNKNOWN) |

**Exclusion criteria (documented in phase2_excluded.json):**
- Blank `label_root_cause_category` (119 cases)
- Category `OTHERS` — catch-all, too ambiguous to map (14 cases)
- Category `UNKNOWN` — explicitly unresolved (3 cases)

---

## 4.2 Ground-Truth Label Mapping

| Source category | Count | SignalRoot label | Rationale |
|-----------------|-------|-----------------|-----------|
| DEPLOY | 42 | Deployment regression | Software release introduced fault |
| CONFIG | 19 | Deployment regression | Configuration change introduced fault |
| EXTERNAL | 17 | Dependency or database degradation | Upstream/third-party failure |
| OVERLOAD | 14 | Dependency or database degradation | Capacity exhaustion, external pressure |
| MAINTAIN | 8 | Insufficient evidence | Planned maintenance; no unexpected fault evidence |

**Label distribution:** 61 Deployment regression / 31 Dependency or database degradation / 8 Insufficient evidence

**Limitations:**
- Label mapping was performed by the project author, not independently reviewed
- 15 cases have `label_service_name = UNKNOWN` in source data (service identity not recoverable)
- The adapter uses `label_user_symptom` and `label_user_symptom_category` only — `label_root_cause` and `label_root_cause_category` are never included in evidence inputs
- Class-majority baseline (predict Deployment regression for all) would score 61/100 (61%) — reported for context, not as a meaningful system

---

## 4.3 All 100 Case IDs

| ID | Provider | Source category | SignalRoot label | Service |
|----|----------|-----------------|-----------------|---------|
| p2-azure-001 | azure | DEPLOY | Deployment regression | Azure Cognitive Services |
| p2-azure-002 | azure | CONFIG | Deployment regression | Azure Resource Manager |
| p2-azure-003 | azure | CONFIG | Deployment regression | Azure Resource Manager |
| p2-azure-004 | azure | OVERLOAD | Dependency or database degradation | Azure SQL Database |
| p2-azure-005 | azure | MAINTAIN | Insufficient evidence | Azure Cosmos DB |
| p2-azure-006 | azure | DEPLOY | Deployment regression | Azure Cognitive Services |
| p2-azure-007 | azure | EXTERNAL | Dependency or database degradation | Multiple Services |
| p2-azure-008 | azure | CONFIG | Deployment regression | Azure Storage |
| p2-azure-009 | azure | MAINTAIN | Insufficient evidence | SQL Database and dependent services |
| p2-azure-010 | azure | CONFIG | Deployment regression | Azure Cosmos DB |
| p2-azure-011 | azure | DEPLOY | Deployment regression | Azure Cosmos DB |
| p2-azure-012 | azure | DEPLOY | Deployment regression | Azure Cosmos DB |
| p2-azure-013 | azure | DEPLOY | Deployment regression | Azure Monitor |
| p2-azure-014 | azure | EXTERNAL | Dependency or database degradation | Virtual Machines |
| p2-azure-015 | azure | CONFIG | Deployment regression | UNKNOWN |
| p2-azure-016 | azure | EXTERNAL | Dependency or database degradation | Azure Resources |
| p2-azure-017 | azure | DEPLOY | Deployment regression | Multiple Services |
| p2-azure-018 | azure | CONFIG | Deployment regression | Networking |
| p2-azure-019 | azure | DEPLOY | Deployment regression | Wide Area Network |
| p2-azure-020 | azure | DEPLOY | Deployment regression | Azure Network Infrastructure |
| p2-azure-021 | azure | OVERLOAD | Dependency or database degradation | Network Connectivity Issues |
| p2-azure-022 | azure | DEPLOY | Deployment regression | Azure Front Door and Azure CDN |
| p2-azure-023 | azure | OVERLOAD | Dependency or database degradation | Azure Resource Manager |
| p2-azure-024 | azure | OVERLOAD | Dependency or database degradation | Azure Portal |
| p2-azure-025 | azure | DEPLOY | Deployment regression | Azure Software Load Balancer |
| p2-azure-026 | azure | EXTERNAL | Dependency or database degradation | Virtual Machines |
| p2-azure-027 | azure | EXTERNAL | Dependency or database degradation | UNKNOWN |
| p2-azure-028 | azure | EXTERNAL | Dependency or database degradation | Multiple Services |
| p2-azure-029 | azure | EXTERNAL | Dependency or database degradation | UNKNOWN |
| p2-azure-030 | azure | EXTERNAL | Dependency or database degradation | Azure Front Door |
| p2-azure-031 | azure | MAINTAIN | Insufficient evidence | Azure Database |
| p2-azure-032 | azure | EXTERNAL | Dependency or database degradation | UNKNOWN |
| p2-azure-033 | azure | OVERLOAD | Dependency or database degradation | Azure Storage |
| p2-azure-034 | azure | EXTERNAL | Dependency or database degradation | Multiple Services |
| p2-azure-035 | azure | CONFIG | Deployment regression | Azure Storage |
| p2-azure-036 | azure | EXTERNAL | Dependency or database degradation | Multiple Services |
| p2-azure-037 | azure | EXTERNAL | Dependency or database degradation | UNKNOWN |
| p2-azure-038 | azure | CONFIG | Deployment regression | Azure Front Door |
| p2-azure-039 | azure | DEPLOY | Deployment regression | Azure Resource Manager |
| p2-azure-040 | azure | DEPLOY | Deployment regression | Azure Front Door and Azure CDN |
| p2-azure-041 | azure | DEPLOY | Deployment regression | Multiple Services |
| p2-azure-042 | azure | DEPLOY | Deployment regression | Multiple Services |
| p2-azure-043 | azure | DEPLOY | Deployment regression | Azure Active Directory Access Panel |
| p2-azure-044 | azure | DEPLOY | Deployment regression | Azure Resource Manager |
| p2-azure-045 | azure | DEPLOY | Deployment regression | Azure Active Directory |
| p2-azure-046 | azure | DEPLOY | Deployment regression | Azure Portal |
| p2-azure-047 | azure | DEPLOY | Deployment regression | Multiple Services |
| p2-azure-048 | azure | DEPLOY | Deployment regression | Virtual Machines |
| p2-azure-049 | azure | OVERLOAD | Dependency or database degradation | Azure Active Directory |
| p2-azure-050 | azure | CONFIG | Deployment regression | Azure Resource Manager |
| p2-azure-051 | azure | DEPLOY | Deployment regression | Azure Storage Premium File Shares |
| p2-azure-052 | azure | DEPLOY | Deployment regression | Azure Active Directory |
| p2-azure-053 | azure | MAINTAIN | Insufficient evidence | Azure Resource Manager |
| p2-azure-054 | azure | DEPLOY | Deployment regression | Multiple Services |
| p2-azure-055 | azure | DEPLOY | Deployment regression | Virtual Machines |
| p2-azure-056 | azure | MAINTAIN | Insufficient evidence | Managed Database services |
| p2-azure-057 | azure | OVERLOAD | Dependency or database degradation | UNKNOWN |
| p2-azure-058 | azure | CONFIG | Deployment regression | Multiple Services |
| p2-azure-059 | azure | EXTERNAL | Dependency or database degradation | UNKNOWN |
| p2-azure-060 | azure | DEPLOY | Deployment regression | Managed Identities for Azure resources |
| p2-azure-061 | azure | OVERLOAD | Dependency or database degradation | Azure Active Directory B2C |
| p2-azure-062 | azure | MAINTAIN | Insufficient evidence | Azure AD B2C |
| p2-azure-063 | azure | CONFIG | Deployment regression | Multiple Services |
| p2-azure-064 | azure | CONFIG | Deployment regression | Azure CDN and Azure Kubernetes Service |
| p2-azure-065 | azure | OVERLOAD | Dependency or database degradation | Azure Key Vault |
| p2-azure-066 | azure | OVERLOAD | Dependency or database degradation | Azure Portal |
| p2-azure-067 | azure | DEPLOY | Deployment regression | Azure Portal |
| p2-azure-068 | azure | DEPLOY | Deployment regression | Azure Data Factory |
| p2-azure-069 | azure | EXTERNAL | Dependency or database degradation | UNKNOWN |
| p2-azure-070 | azure | OVERLOAD | Dependency or database degradation | Azure Portal |
| p2-azure-071 | azure | CONFIG | Deployment regression | Azure Front Door |
| p2-azure-072 | azure | DEPLOY | Deployment regression | Microsoft Graph |
| p2-azure-073 | azure | MAINTAIN | Insufficient evidence | US Government Cloud |
| p2-azure-074 | azure | CONFIG | Deployment regression | Azure DevOps |
| p2-azure-075 | azure | DEPLOY | Deployment regression | Microsoft Graph API |
| p2-azure-076 | azure | DEPLOY | Deployment regression | Multiple Services |
| p2-azure-077 | azure | OVERLOAD | Dependency or database degradation | Azure Portal |
| p2-azure-078 | azure | DEPLOY | Deployment regression | Content Delivery Network (CDN) |
| p2-azure-079 | azure | OVERLOAD | Dependency or database degradation | Azure Portal |
| p2-azure-080 | azure | DEPLOY | Deployment regression | Azure Network Infrastructure |
| p2-azure-081 | azure | EXTERNAL | Dependency or database degradation | Azure Connectivity |
| p2-azure-082 | azure | DEPLOY | Deployment regression | Azure Speech Service |
| p2-gcp-083 | gcp | CONFIG | Deployment regression | Google Cloud Infrastructure Components |
| p2-gcp-084 | gcp | DEPLOY | Deployment regression | Google Cloud Infrastructure Components |
| p2-gcp-085 | gcp | DEPLOY | Deployment regression | Operations |
| p2-gcp-086 | gcp | DEPLOY | Deployment regression | Multiple Products |
| p2-gcp-087 | gcp | OVERLOAD | Dependency or database degradation | Google BigQuery |
| p2-gcp-088 | gcp | CONFIG | Deployment regression | Multiple Products |
| p2-gcp-089 | gcp | MAINTAIN | Insufficient evidence | Multiple Products |
| p2-gcp-090 | gcp | DEPLOY | Deployment regression | Google Cloud Pub/Sub |
| p2-gcp-091 | gcp | CONFIG | Deployment regression | Multiple Products |
| p2-gcp-092 | gcp | CONFIG | Deployment regression | Google Cloud Networking |
| p2-gcp-093 | gcp | EXTERNAL | Dependency or database degradation | Google Cloud infrastructure components |
| p2-gcp-094 | gcp | DEPLOY | Deployment regression | Google Cloud Networking |
| p2-gcp-095 | gcp | CONFIG | Deployment regression | Cloud Memorystore |
| p2-gcp-096 | gcp | DEPLOY | Deployment regression | Google Compute Engine |
| p2-gcp-097 | gcp | EXTERNAL | Dependency or database degradation | Google Cloud Networking |
| p2-gcp-098 | gcp | DEPLOY | Deployment regression | Google Compute Engine |
| p2-gcp-099 | gcp | DEPLOY | Deployment regression | Multiple Products |
| p2-gcp-100 | gcp | DEPLOY | Deployment regression | Google BigQuery |

---

## 4.4 Model and Run Configuration

| Setting | Value |
|---------|-------|
| Model | gpt-4o-mini (gpt-4o-mini-2024-07-18) |
| Prompt version | v0.9.2 hypothesis-oriented |
| Temperature | 0 (deterministic) |
| Response format | json_object |
| Sampling | Single sample per case |
| Prompt file | ai_engine.py (commit 65b6876) |
| Validator | ai_engine._validate() (same commit) |
| Evaluation script | research/phase2_eval.py |
| Run date (Phase 2A baseline) | 2026-11-03, commit 73be02f |
| Run date (Phase 2B AI) | 2026-11-03, commit 83fa574 |
| Audit corrected | 2026-11-03, commit a379c08 |

---

## 4.5 Reproducibility Package Files

| File | Contents |
|------|----------|
| research/phase2_cases.json | Evidence-only inputs, SHA256 verified |
| research/phase2_ground_truth.json | Ground-truth labels (separate from inputs) |
| research/phase2_manifest.json | Provenance, DOI, license, label mapping, SHA256 |
| research/phase2_excluded.json | 136 excluded cases with reasons |
| research/phase2_adapter.py | Incident adapter with documented inclusion/exclusion criteria |
| research/phase2_eval.py | Evaluation script |
| research/phase2_report_baseline.json | Baseline results, case-level |
| research/phase2_report_ai.json | AI results, case-level with explanation field |
| research/phase2_abstention_audit.json | Corrected abstention breakdown (79/2/19/0) |
| ai_engine.py | Prompt text, validator rules, rejection logic |

**GitHub repository:** https://github.com/sumansetty12/SignalRoot-AI
**Frozen evaluation tag:** v0.9.3-phase2b

---

## 4.6 Related Work — Verified Peer-Reviewed References

The following papers are directly relevant to the SignalRoot AI research problem (LLM-based and automated root cause analysis for cloud incidents) and should be cited in the manuscript's related-work section. All verified against published sources.

### Primary dataset citation
- Chu, X., Ilager, S., Zang, Y., Talluri, S., and Iosup, A. (2026). *Cloud Incident Reports (2016–2024)*. Zenodo. DOI: 10.5281/zenodo.14010282. License: CC BY 4.0.
  - Companion preprint: arXiv:2603.16818
  - ACM proceedings DOI 10.1145/3777911.3801103 (ICPE Companion 2026) — **verify at doi.org before submission; not yet confirmed in Crossref**

### LLM-based root cause analysis
- Chen, Z., et al. (2023). *Automatic Root Cause Analysis via Large Language Models for Cloud Incidents* (RCACopilot). In Proceedings of ESEC/FSE 2023. arXiv:2305.15778.
  - Most directly comparable work: LLM-guided RCA on real Microsoft cloud incidents with evidence grounding and validation. Addresses the same problem as SignalRoot AI's AI pipeline.

- Zhang, Y., et al. (2024). *Automated Root Causing of Cloud Incidents using In-Context Learning with GPT-4*. arXiv:2401.13810.
  - GPT-4 applied to incident root cause classification using in-context examples; relevant to SignalRoot AI's use of gpt-4o-mini with structured prompting.

- Shan, W., et al. (2024). *Exploring LLM-based Agents for Root Cause Analysis*. arXiv:2403.04123.
  - Multi-agent LLM framework for RCA; relevant to SignalRoot AI's single-agent AI pipeline and validator design.

### Positioning note for manuscript
SignalRoot AI differs from RCACopilot and related work in three ways: (1) it uses a three-label classification schema rather than free-text generation; (2) it includes a strict output validator that rejects responses not conforming to the response contract; (3) it evaluates both a heuristic rules baseline and a calibrated LLM on the same public dataset, documenting the generalization gap between synthetic and real incident performance.
