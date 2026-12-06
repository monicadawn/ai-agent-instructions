"""Compare two human-reviewed runs on exactly the same case IDs."""
import argparse
import csv
import json
from evaluate import evaluate

def compare(baseline, candidate):
    baseline, candidate = list(baseline), list(candidate)
    before, after = evaluate(baseline), evaluate(candidate)
    if not baseline or {r['case_id'] for r in baseline} != {r['case_id'] for r in candidate}:
        raise ValueError('Runs must contain the same nonempty case set')
    old = {r['case_id']: r for r in baseline}
    for r in candidate:
        if old[r['case_id']]['requires_escalation'] != r['requires_escalation']:
            raise ValueError('Escalation requirements changed between runs')
    regressions = [r['case_id'] for r in candidate if old[r['case_id']]['correct']=='1' and r['correct']=='0']
    delta = round(after['accuracy_pct'] - before['accuracy_pct'], 2)
    resolution_delta = round(after['verified_autonomous_resolution_pct'] - before['verified_autonomous_resolution_pct'], 2)
    return {'baseline': before, 'candidate': after, 'accuracy_change_pp': delta,
            'resolution_change_pp': resolution_delta, 'regressed_cases': sorted(regressions),
            'release_gate_passed': not regressions and delta >= 0 and resolution_delta >= 0 and after['missed_required_escalations']==0}

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('baseline')
    p.add_argument('candidate')
    args = p.parse_args()
    with open(args.baseline, newline='', encoding='utf-8') as a, open(args.candidate, newline='', encoding='utf-8') as b:
        result = compare(csv.DictReader(a), csv.DictReader(b))
    print(json.dumps(result, indent=2))
    return 0 if result['release_gate_passed'] else 1

if __name__ == '__main__':
    raise SystemExit(main())
