"""Phase 2 independent evaluation against publicly sourced cloud incident reports.

Source: Chu et al., ICPE 2026. DOI 10.5281/zenodo.14010282. CC BY 4.0.
Ground-truth labels are loaded only at scoring time, never passed to the engines.
"""
from __future__ import annotations

import argparse, collections, hashlib, json, sys, time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from app import Incident, diagnose
from ai_engine import analyze_ai, ProviderError

HERE = Path(__file__).resolve().parent
LABELS = ('Deployment regression', 'Dependency or database degradation', 'Insufficient evidence')


def run(engine='baseline', limit=100, confirm=False, delay=0.5):
    cases_path = HERE / 'phase2_cases.json'
    gt_path    = HERE / 'phase2_ground_truth.json'
    mf_path    = HERE / 'phase2_manifest.json'

    manifest = json.loads(mf_path.read_text(encoding='utf-8'))
    cases_text = cases_path.read_text(encoding='utf-8')
    if hashlib.sha256(cases_text.rstrip('\n').encode('utf-8')).hexdigest() != manifest['sha256_cases_json']:
        raise ValueError('phase2_cases.json has been modified since the manifest was frozen.')

    cases = json.loads(cases_text)
    ground_truth = {g['id']: g['expected'] for g in json.loads(gt_path.read_text(encoding='utf-8'))}

    if engine == 'ai' and not confirm:
        raise ValueError('AI evaluation requires --confirm-paid.')
    if engine == 'ai' and not (1 <= limit <= 100):
        raise ValueError('--max-calls must be 1-100 for AI evaluation.')

    selected = cases if engine == 'baseline' else cases[:limit]
    rows = []

    for c in selected:
        inc = Incident(incident_id=c['id'], summary=c['summary'],
                       signals=[type('S', (), s)() if False else s for s in c['signals']])
        # Rebuild using proper Signal objects
        from app import Signal
        inc = Incident(incident_id=c['id'], summary=c['summary'],
                       signals=[Signal(**s) for s in c['signals']])

        started = time.perf_counter()
        try:
            answer = diagnose(inc) if engine == 'baseline' else analyze_ai(inc)
            predicted = answer['diagnosis']
            status = 'ok'
            cited = answer.get('supporting_evidence_ids', []) + answer.get('counterevidence_ids', [])
            explanation = answer.get('explanation', '')
        except (ProviderError, ValueError) as exc:
            predicted = None
            status = 'error'
            cited = []
            explanation = f'{type(exc).__name__}'

        expected = ground_truth[c['id']]
        rows.append({
            'id': c['id'],
            'provider': c.get('provider', ''),
            'expected': expected,
            'predicted': predicted,
            'correct': predicted == expected,
            'status': status,
            'cited_evidence_ids': cited,
            'explanation': explanation[:800],
            'elapsed_seconds': round(time.perf_counter() - started, 3),
        })

        if engine == 'ai' and delay > 0 and len(rows) < len(selected):
            time.sleep(delay)

    n = len(rows)
    successful = [r for r in rows if r['status'] == 'ok']
    errors = sum(r['status'] != 'ok' for r in rows)

    by_label = {k: {'count': sum(r['expected'] == k for r in rows),
                    'correct': sum(r['expected'] == k and r['correct'] for r in rows)}
                for k in LABELS}
    by_provider = {p: {'total': sum(r['provider'] == p for r in rows),
                       'correct': sum(r['provider'] == p and r['correct'] for r in rows)}
                   for p in ('azure', 'gcp')}

    metrics = {
        'phase': 2,
        'source': manifest.get('citation', ''),
        'source_doi': manifest.get('source_doi', ''),
        'engine': engine,
        'total_cases': n,
        'correct': sum(r['correct'] for r in rows),
        'accuracy': sum(r['correct'] for r in rows) / n if n else None,
        'error_count': errors,
        'abstention_rate': sum(r['predicted'] == 'Insufficient evidence' for r in rows) / n if n else None,
        'coverage': sum(r['predicted'] in LABELS[:2] for r in rows) / n if n else None,
        'by_expected_label': by_label,
        'by_provider': by_provider,
        'rows': rows,
        'warning': 'Developer-built label mapping applied to public dataset. Labels not independently reviewed.',
    }

    out = HERE / f'phase2_report_{engine}.json'
    out.write_text(json.dumps(metrics, indent=2) + '\n', encoding='utf-8')

    print(f'Phase 2 | Engine: {engine} | cases: {n} | correct: {metrics["correct"]} | '
          f'accuracy: {metrics["accuracy"]:.3f} | errors: {errors} | coverage: {metrics["coverage"]:.3f}')
    print('By expected label:', by_label)
    print('By provider:', by_provider)
    print('Saved:', out)
    return metrics


def main():
    p = argparse.ArgumentParser(description='Phase 2 independent evaluation')
    p.add_argument('--engine', choices=['baseline', 'ai'], default='baseline')
    p.add_argument('--confirm-paid', action='store_true')
    p.add_argument('--max-calls', type=int, default=100)
    p.add_argument('--delay', type=float, default=0.5)
    args = p.parse_args()
    run(args.engine, args.max_calls, args.confirm_paid, args.delay)


if __name__ == '__main__':
    main()
