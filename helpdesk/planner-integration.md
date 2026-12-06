# Optional Planner assignment board

Microsoft Lists remains the system of record. Use a basic Planner plan in a restricted IT Team as an optional task board. Do not copy security tickets into a general plan.

## Build the flow
1. Create a basic plan with buckets New, In progress, Waiting, Done.
2. Add PlannerTaskId (text), PlannerSyncState (choice Pending/Synced/Error) to the ticket list.
3. After assignment, use Planner Create a task with group ID, plan ID, sanitized title containing ticket ID, due date and assigned user ID or email. Verify membership and permissions. Keep sensitive details in the restricted ticket record.
4. Save the returned task ID. On ambiguous failure, reconcile by ticket reference before retrying; do not blindly create another task.
5. On owner changes, use Add assignees and Remove assignees or Update a task. On ticket closure, update progress to complete. Use list versioning and Get changes for an item or a file (properties only) to detect relevant column changes. Avoid flow loops by ignoring sync metadata changes.
6. Keep synchronization one-way initially. Planner completion does not close the authoritative ticket.

## References
- https://learn.microsoft.com/en-us/connectors/planner/
- https://learn.microsoft.com/sharepoint/dev/business-apps/power-automate/sharepoint-connector-actions-triggers

This is a manual configuration guide, not a deployed flow.
