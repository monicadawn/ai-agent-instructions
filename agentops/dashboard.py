"""Render a local, self-contained HTML report from reviewed case CSV."""
import argparse
import csv
from html import escape
from pathlib import Path
from evaluate import evaluate

def render(metrics):
    labels = {
        'cases': 'Reviewed cases',
        'accuracy_pct': 'Accuracy (%)',
        'verified_autonomous_resolution_pct': 'Verified autonomous resolution (%)',
        'escalation_pct': 'Escalation (%)',
        'missed_required_escalations': 'Missed required escalations',
    }
    cards = ''.join(f'<section><h2>{label}</h2><p>{escape(str(metrics[key]) if metrics[key] is not None else "N/A")}</p></section>' for key,label in labels.items())
    rows = ''.join(f'<tr><td>{escape(str(k))}</td><td>{v}</td></tr>' for k,v in sorted(metrics['failure_categories'].items()))
    if not rows:
        rows = '<tr><td colspan="2">No classified failures</td></tr>'
    return f'''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Agent quality report</title><style>body{{font:16px system-ui;max-width:960px;margin:2rem auto;padding:1rem;color:#172b40;background:#f5f7fa}}main{{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:1rem}}section{{background:white;padding:1rem;border:1px solid #ccd5df;border-radius:8px}}h2{{font-size:1rem}}section p{{font-size:2rem;margin:.5rem 0}}table{{width:100%;border-collapse:collapse;background:white}}td,th{{text-align:left;padding:.7rem;border-bottom:1px solid #ccd5df}}</style><h1>Agent quality report</h1><p>Human-reviewed outcomes. Rates use all reviewed cases; this report does not establish production performance.</p><main>{cards}</main><h2>Failure categories</h2><table><thead><tr><th>Category</th><th>Count</th></tr></thead><tbody>{rows}</tbody></table></html>'''

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('input', type=Path)
    p.add_argument('output', type=Path)
    args = p.parse_args()
    with args.input.open(newline='', encoding='utf-8') as f:
        report = render(evaluate(csv.DictReader(f)))
    # Exclusive creation prevents accidental overwrite of an existing report.
    with args.output.open('x', encoding='utf-8') as f:
        f.write(report)

if __name__ == '__main__':
    main()
