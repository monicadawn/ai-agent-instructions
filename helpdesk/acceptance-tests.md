# Deployment acceptance tests

Run these in a test tenant before rollout. Record actual result, evidence, tester and date; all scenarios below are planned, not executed.

| Scenario | Expected result |
|---|---|
| Individual Outlook issue, not blocked | P3 ticket, IT queue, private confirmation with actual ID |
| Team unable to work | P2 ticket |
| Organization unable to work | P1 ticket and urgent notification |
| Suspected phishing | P1 restricted security queue, human review |
| Access request | Human review flag; no automatic permission changes |
| Missing summary or invalid category | Reject; no ticket created |
| Same request ID submitted twice | One ticket; existing ID returned |
| SharePoint permission denied | No success confirmation; support owner notified |
| Unauthorized user opens ticket list | Access denied |
| Card contains a password | Stop processing where detected; follow approved secret handling policy |
| Ticket resolved | Authorized owner records resolution; requester receives approved update |

A successful local Python test does not prove Teams integration works. Verify each connector action with run history and actual list item IDs.
