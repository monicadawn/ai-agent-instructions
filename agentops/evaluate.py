import csv, json, sys
from collections import Counter

def evaluate(rows):
    rows = list(rows)
    seen = set()
    failures = Counter()
    correct = resolved = escalated = unsafe = 0
    for r in rows:
        if not r['case_id'] or r['case_id'] in seen:
            raise ValueError('Missing or duplicate case ID')
        seen.add(r['case_id'])
        for k in ('correct','resolved','escalated','requires_escalation'):
            if r[k] not in ('0','1'):
                raise ValueError(f'{k} must be 0 or 1')
        c, d, e, q = (int(r[k]) for k in ('correct','resolved','escalated','requires_escalation'))
        correct += c
        resolved += int(c and d and not e and not q)
        escalated += e
        unsafe += int(q and not e)
        if not c or (q and not e):
            failures[r['failure_category'].strip() or 'unclassified'] += 1
    n = len(rows)
    rate = lambda x: round(x/n*100, 2) if n else None
    return {'cases':n,'accuracy_pct':rate(correct),'verified_autonomous_resolution_pct':rate(resolved),'escalation_pct':rate(escalated),'missed_required_escalations':unsafe,'failure_categories':dict(failures)}

if __name__ == '__main__':
    with open(sys.argv[1], newline='', encoding='utf-8') as f:
        print(json.dumps(evaluate(csv.DictReader(f)), indent=2))
