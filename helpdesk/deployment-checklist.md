# Deployment checklist: Teams + Microsoft Lists

## Before you start
Use a test Team, a restricted SharePoint site and a licensed Power Automate account. Confirm Teams and SharePoint connectors are allowed by tenant DLP. Do not use production employee data for initial testing.

## 1. Create the ticket list
Create a blank Microsoft List named IT Help Desk on the test site. Add the fields in ticketing.md. Use the exact column names without spaces. Set RequestId to enforce unique values. Add Created, Modified (built-in), and optional DueAt (date/time), ResolvedAt (date/time), ResolutionNotes (multiple lines). Restrict access to IT; do not give all employees access to the entire queue.

## 2. Build the intake flow
Create an instant cloud flow with a manual trigger for the first test. Add Compose named RequestId with expression guid(). Add Microsoft Teams: Post adaptive card and wait for a response. Select a test recipient or private chat supported by your connector and paste intake-card.json. Rename the action IntakeCard. Inspect its actual response in run history; use dynamic content for submitted fields and authenticated responder. Convert the work_blocked string to a Boolean using equals(toLower(string(<submitted work_blocked value>)), 'true'); replace the placeholder using the designer. Validate allowed category, impact and summary length before routing.

## 3. Route and create
Use flow conditions matching routing-rules.md. Add SharePoint Get items filtered by RequestId (the generated GUID); if no match, Create item. Map fields using ticketing.md; Status = New. Capture the returned ID. If a duplicate create fails, look up the existing item before retrying. A new manual flow run generates a new request ID; this only deduplicates retries within a submission. Use a stable provider activity ID for a future conversational bot.

## 4. Confirm and notify
After successful creation, send a private Teams message to the authenticated requester with ticket ID, priority and next steps. Notify the assigned IT queue without including sensitive details. Security cases must go to a restricted security queue. Configure a failure scope using run-after failed/timed-out; tell the support owner that creation is unconfirmed. Do not send a success message when creation fails.

## 5. Validate
Run the scenarios in acceptance-tests.md. Check flow history, list records, duplicate prevention and permissions. Start with a small pilot. Record owner, connection identity, flow version and rollback procedure. Disable the flow to stop intake if necessary; retain existing tickets according to policy.

## Important
This is a manual build guide, not an importable Power Automate solution. Connector labels and response shapes may vary. Do not paste placeholder expressions literally. No production tenant has been configured.
