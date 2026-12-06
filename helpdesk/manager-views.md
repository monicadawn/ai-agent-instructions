# Service desk manager views

Create these views in the restricted ticket list:
- Unassigned: open tickets with no AssignedTo.
- My tickets: AssignedTo equals [Me], excluding closed and resolved.
- Critical: P1 open tickets, oldest first.
- Overdue: open tickets with DueAt before today (use scheduled flow for exact time).
- By technician: group open tickets by AssignedTo.
- Waiting: add Waiting to approved status choices and track next follow-up date.

Add AssignedAt, AssignmentReason, HandoffNotes, NextFollowUpAt and ReopenCount columns as needed. Enable version history. For a daily digest, report counts by owner, unassigned critical tickets, overdue items and oldest open tickets. Do not send confidential ticket details to broad channels. Ticket volume alone is not a fair measure of technician productivity; account for complexity, interruptions and staffing.
