"""Recommend a technician from a fictional roster; never modifies tickets."""
import json
import sys

def assign(ticket, roster):
    if ticket.get('assigned_to'):
        return {'owner': ticket['assigned_to'], 'reason': 'preserve_existing_owner'}
    eligible = []
    seen = set()
    for tech in roster:
        ident = tech['id']
        if not isinstance(ident, str) or not ident.strip() or ident in seen:
            raise ValueError('Invalid or duplicate technician ID')
        seen.add(ident)
        load, capacity = tech['open_tickets'], tech['capacity']
        if type(load) is not int or type(capacity) is not int or load < 0 or capacity < 1:
            raise ValueError('Invalid workload or capacity')
        if tech['available'] is not True or ticket['queue'] not in tech['queues'] or load >= capacity:
            continue
        if ticket['category'] not in tech['skills']:
            continue
        eligible.append(tech)
    if not eligible:
        return {'owner': None, 'reason': 'manual_dispatch_required'}
    chosen = min(eligible, key=lambda t: (t['open_tickets']/t['capacity'], t['open_tickets'], t['id']))
    return {'owner': chosen['id'], 'reason': 'lowest_capacity_utilization'}

if __name__ == '__main__':
    with open(sys.argv[1], encoding='utf-8') as f:
        data = json.load(f)
    print(json.dumps(assign(data['ticket'], data['technicians']), indent=2))
