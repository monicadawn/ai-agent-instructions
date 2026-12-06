# Ticketing integrations

## Recommended starting point: Microsoft Lists
For small IT teams, a restricted SharePoint list can provide a ticket queue without a separate ticketing product. Configure views for open tickets, assigned owner and priority.

| Field | Type |
|---|---|
| RequestId | Single line text, enforce unique values |
| Title | Single line text |
| Category | Choice |
| Priority | Choice P1/P2/P3 |
| Queue | Choice IT support/security |
| Status | Choice New/Assigned/In progress/Resolved/Closed |
| AssignedTo | Person |
| Requester | Person |
| HumanReviewRequired | Yes/No |

Use the SharePoint Create item action in Power Automate. Store the returned list item ID as the ticket reference. Restrict security cases to an appropriate separate queue or list.

## Other platforms
- Jira Service Management: map summary and request type to a service desk request; see https://developer.atlassian.com/cloud/jira/service-desk/rest/
- Zendesk: map subject, requester and priority to ticket fields; see https://developer.zendesk.com/api-reference/ticketing/tickets/tickets/
- Microsoft Planner: useful for internal assignments, but not a complete service desk or SLA system.

## Connector contract
Input: validated request ID, summary, category, priority, queue and authenticated requester. Output: provider ticket ID and verified creation status. Persist the request ID to prevent duplicates; reconcile uncertain writes before retrying. Never expose tokens or confidential ticket details in public channels.

These are integration instructions, not live connector implementations.
