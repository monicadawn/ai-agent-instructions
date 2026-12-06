# Microsoft Teams integration

## Low-code option
Use Power Automate with Microsoft Teams and Microsoft Lists (SharePoint). A flow owner needs permission to post cards and create list items. Verify licensing and connector availability in the target tenant.

1. Create a restricted SharePoint list using the fields in ticketing.md.
2. Create an instant or scheduled cloud flow with a Teams action to post an adaptive card and wait for a response. Use intake-card.json as the card body; test host compatibility.
3. Obtain responder identity from the authenticated connector response, not user-entered fields. Generate a stable request ID for the submission and retain it for retries.
4. Normalize work_blocked from the card string true/false into a Boolean. Validate required fields and allowed choices. Implement the routing rules in intake.py as flow conditions or an authenticated internal service.
5. Look up the request ID before creating a ticket; enforce uniqueness in the list to handle concurrent retries.
6. Create the list item, capture its returned ID, and send a private Teams confirmation. On failure, route to the support owner without claiming success.

The card is a template, not an installed Teams app. A flow that posts a card is not an always-listening bot. For conversational intake, use an approved Teams bot or Copilot Studio agent with authenticated actions. Test in a dedicated development team before rollout.

## References
- https://learn.microsoft.com/en-us/power-automate/create-adaptive-cards
- https://learn.microsoft.com/en-us/microsoftteams/platform/
- https://learn.microsoft.com/en-us/connectors/teams/
