# Technician assignment and dispatch

## Purpose
Route tickets to qualified, available technicians while preserving existing ownership. The local assign.py script recommends an owner; it does not write to any service.

## Try it
Run python assign.py sample_assignment.json. The fictional example recommends tech-b (20% capacity used versus tech-a at 50%). Run python -m unittest test_assign -v.

## Microsoft Lists setup
Create a restricted Technician Roster list with Technician (Person), Available (Yes/No), Queues (multi-choice), Skills (multi-choice), Capacity (number). Maintain availability manually during the pilot. Count open assigned tickets from the ticket list; do not use Teams presence as proof of availability.

## Power Automate design
On new unassigned ticket, retrieve eligible roster entries and open ticket counts. Filter by queue, skill, availability and capacity. Choose the lowest utilization, breaking ties by open count then stable ID. If none qualifies, notify dispatcher. For P1 alert on-call staff immediately regardless of assignment. Preserve manual assignments. Serialize the assignment flow during the pilot and recheck current ownership before writing; concurrent manual edits can still race, so use a dispatcher or conditional version-aware update for stronger guarantees. Record assignment time and reason. Notify the assigned technician privately with the ticket link.

## Ownership
One accountable owner per ticket. Reassignment requires a reason and handoff notes. Do not grant access merely because a ticket is assigned. Security tickets require a restricted queue and explicitly authorized technicians. Review workload counts alongside complexity and availability; this simple algorithm is not a staffing optimization system.
