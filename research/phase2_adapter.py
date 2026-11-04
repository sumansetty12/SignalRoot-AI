"""Phase 2 incident adapter: converts public cloud incident reports into SignalRoot inputs.

Source: Chu et al., ICPE 2026. DOI 10.5281/zenodo.14010282. License CC BY 4.0.
Evidence-only inputs and ground-truth labels are written to separate files.
The adapter never includes root_cause or root_cause_category in evidence inputs.
Cases with unmappable or ambiguous labels are excluded and logged.
"""
from __future__ import annotations

import csv
import hashlib
import json
import re
import sys
from pathlib import Path

# ---------------------------------------------------------------------------
# Label mapping — documented inclusion/exclusion criteria
# ---------------------------------------------------------------------------
# DEPLOY + CONFIG  → Deployment regression
#   Rationale: both represent intentional changes (software release or config
#   change) that introduced a fault.
# EXTERNAL + OVERLOAD → Dependency or database degradation
#   Rationale: both represent external pressure on the service rather than
#   an internal change — upstream failures or capacity exhaustion.
# MAINTAIN → Insufficient evidence
#   Rationale: planned maintenance events are not unexpected incidents;
#   insufficient observable fault evidence exists in the incident signals.
# OTHERS → excluded
#   Rationale: catch-all category, label is too vague to assign reliably.
# UNKNOWN → excluded (blank root cause, no ground truth available).

LABEL_MAP = {
    'DEPLOY':    'Deployment regression',
    'CONFIG':    'Deployment regression',
    'EXTERNAL':  'Dependency or database degradation',
    'OVERLOAD':  'Dependency or database degradation',
    'MAINTAIN':  'Insufficient evidence',
}

# Symptom category → human-readable signal name
SYMPTOM_NAMES = {
    'ERROR':   'Elevated error rate',
    'UNAVIL':  'Service unavailability',
    'UNVAIL':  'Service unavailability',
    'DELAY':   'Increased latency or delay',
    'DEPERF':  'Degraded performance',
    'OTHERS':  'Anomalous behaviour',
}

DATA_ROOT = Path('C:/Users/suman/Project/cloud-incident-data/4_label_data')
OUT_DIR   = Path(__file__).resolve().parent

SOURCES = [
    ('azure', DATA_ROOT / 'azure_label.csv'),
    ('gcp',   DATA_ROOT / 'gcp_label.csv'),
]


def clean(text: str) -> str:
    text = re.sub(r'<[^>]+>', ' ', text)
    text = re.sub(r'\s+', ' ', text)
    return text.strip()


def symptom_signals(row: dict) -> list[dict]:
    """Build evidence signals from observable fields only — no root cause."""
    signals = []
    start = row.get('label_start_time', 'unknown').strip() or 'unknown'
    location = row.get('label_location', 'unknown').strip() or 'unknown'
    service = row.get('label_service_name', 'unknown').strip() or 'unknown'
    sym_cats = [s.strip() for s in row.get('label_user_symptom_category', '').split(',') if s.strip()]
    sym_text = clean(row.get('label_user_symptom', '') or '')

    # One signal per distinct symptom category
    seen = set()
    for cat in sym_cats:
        name = SYMPTOM_NAMES.get(cat, 'Anomalous behaviour')
        if name not in seen:
            seen.add(name)
            signals.append({
                'timestamp': start,
                'source':    service,
                'name':      name,
                'value':     cat.lower(),
                'note':      f'location: {location}',
            })

    # One signal for the user-observable symptom description (truncated)
    if sym_text:
        signals.append({
            'timestamp': start,
            'source':    service,
            'name':      'Observed user symptom',
            'value':     sym_text[:400],
            'note':      '',
        })

    return signals


def adapt(max_cases: int = 100) -> None:
    cases: list[dict] = []
    ground_truth: list[dict] = []
    excluded: list[dict] = []
    case_num = 0

    for provider, csv_path in SOURCES:
        with open(csv_path, encoding='utf-8') as f:
            rows = list(csv.DictReader(f))

        for row in rows:
            rc_cat = row.get('label_root_cause_category', '').strip()

            if rc_cat not in LABEL_MAP:
                excluded.append({'provider': provider,
                                 'service': row.get('label_service_name', '')[:60],
                                 'rc_category': rc_cat,
                                 'reason': 'unmappable or ambiguous label'})
                continue

            signals = symptom_signals(row)
            if not signals:
                excluded.append({'provider': provider,
                                 'service': row.get('label_service_name', '')[:60],
                                 'rc_category': rc_cat,
                                 'reason': 'no usable symptom signals'})
                continue

            case_num += 1
            case_id = f'p2-{provider}-{case_num:03d}'
            service = row.get('label_service_name', 'unknown').strip()
            location = row.get('label_location', 'unknown').strip()
            start = row.get('label_start_time', 'unknown').strip()

            cases.append({
                'id':       case_id,
                'summary':  f'{service} incident at {location} starting {start}',
                'signals':  signals,
                'provider': provider,
            })
            ground_truth.append({
                'id':                   case_id,
                'expected':             LABEL_MAP[rc_cat],
                'source_rc_category':   rc_cat,
                'provider':             provider,
                'service':              service,
            })

            if len(cases) >= max_cases:
                break

        if len(cases) >= max_cases:
            break

    # Compute manifest fingerprint over evidence-only cases
    cases_json = json.dumps(cases, indent=2, ensure_ascii=True)
    digest = hashlib.sha256(cases_json.encode('utf-8')).hexdigest()

    cases_path = OUT_DIR / 'phase2_cases.json'
    gt_path    = OUT_DIR / 'phase2_ground_truth.json'
    excl_path  = OUT_DIR / 'phase2_excluded.json'
    mf_path    = OUT_DIR / 'phase2_manifest.json'

    cases_path.write_text(cases_json + '\n', encoding='utf-8')
    gt_path.write_text(json.dumps(ground_truth, indent=2) + '\n', encoding='utf-8')
    excl_path.write_text(json.dumps(excluded, indent=2) + '\n', encoding='utf-8')
    mf_path.write_text(json.dumps({
        'sha256_cases_json': digest,
        'total_cases': len(cases),
        'excluded_cases': len(excluded),
        'label_mapping': LABEL_MAP,
        'source_doi': '10.5281/zenodo.14010282',
        'source_license': 'CC BY 4.0',
        'citation': 'Chu et al., ICPE Companion 2026, ACM DOI 10.1145/3777911.3801103',
        'note': 'Evidence-only inputs. Ground truth in phase2_ground_truth.json — open only after evaluation.',
    }, indent=2) + '\n', encoding='utf-8')

    print(f'Cases written:   {len(cases)}')
    print(f'Excluded:        {len(excluded)}')
    print(f'SHA-256:         {digest[:16]}...')

    # Label distribution
    from collections import Counter
    dist = Counter(g['expected'] for g in ground_truth)
    for label, count in dist.most_common():
        print(f'  {label}: {count}')

    print(f'Files: {cases_path.name}, {gt_path.name}, {excl_path.name}, {mf_path.name}')


if __name__ == '__main__':
    adapt()
