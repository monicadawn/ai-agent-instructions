"""Validate fictional help desk intake and generate a ticket preview; no network calls."""
import json
import sys

CATEGORIES = {'access', 'email', 'device', 'network', 'software', 'security', 'other'}
IMPACTS = {'individual', 'team', 'organization'}

def route(data):
    for key in ('request_id', 'summary', 'category', 'impact'):
        if not isinstance(data.get(key), str) or not data[key].strip():
            raise ValueError(f'Missing or invalid {key}')
    if data['category'] not in CATEGORIES or data['impact'] not in IMPACTS:
        raise ValueError('Unsupported category or impact')
    if len(data['summary']) > 500:
        raise ValueError('Summary exceeds 500 characters')
    if type(data.get('work_blocked')) is not bool:
        raise ValueError('work_blocked must be boolean')
    security = data['category'] == 'security'
    priority = 'P1' if security or (data['impact']=='organization' and data['work_blocked']) else 'P2' if data['work_blocked'] or data['impact']!='individual' else 'P3'
    return {'request_id':data['request_id'], 'summary':data['summary'], 'category':data['category'], 'priority':priority,
            'queue':'security' if security else 'it-support', 'human_review_required':security or data['category']=='access',
            'status':'preview', 'ticket_id':None}

if __name__ == '__main__':
    with open(sys.argv[1], encoding='utf-8') as f:
        print(json.dumps(route(json.load(f)), indent=2))
