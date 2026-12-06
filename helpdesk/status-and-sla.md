# Ticket status and SLA monitoring

## Status updates
Use a SharePoint item-modified flow. Trigger only when the Status column changes (use Get changes for an item or a persisted last-notified status). Send a private update to the authenticated requester. Avoid updating the triggering item without a guard to prevent loops. Require resolution notes and ResolvedAt before closing. Restrict status changes to authorized IT staff.

## Sample service targets
P1: first response within 30 minutes; P2: 4 hours; P3: 1 business day. These are proposed targets, not contractual SLAs. Define support hours, time zone, holidays, pauses and escalation owners before enabling alerts.

## Overdue monitoring
Use a scheduled flow to retrieve open tickets with DueAt earlier than utcNow(). Enable pagination as needed. Notify the owner and record an alert marker to avoid repeated notifications. Use a separate first-response timestamp if measuring response SLA. A simple UTC due-date comparison does not calculate business hours.

## Reporting
Track open backlog, age, priority, category, first-response time, resolution time and SLA attainment. Exclude missing timestamps from duration averages and report the excluded count. Separate reopened tickets and distinguish self-service success from ticket closure.
