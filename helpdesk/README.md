# Microsoft Teams IT help desk assistant

## Business problem
Employees need a simple way to report IT issues without leaving Teams. IT needs consistent intake, prioritization and a ticket reference. This reference implementation demonstrates a local intake and routing layer, with deployment guidance for Teams and ticketing systems.

## Architecture
Teams message or adaptive card -> authenticated workflow/bot -> validated intake -> approved knowledge lookup -> human approval when needed -> ticket connector -> confirmation in Teams.

The Python demo runs locally and writes a ticket request preview only. It does not send Teams messages, create tickets or connect to Microsoft 365. No credentials or external packages are needed.

## Quick start
From this directory, run:
```sh
python intake.py sample_request.json
python -m unittest -v
```

See [Teams setup](teams.md), [ticketing integration](ticketing.md), [sample adaptive card](intake-card.json), and the [agent instructions](../business/it-helpdesk-agent.md).

## Success measures
Track intake completeness, ticket creation success (verified by provider ID), time to first response, resolution time, repeat incidents, escalation accuracy and employee satisfaction. Establish a baseline before claiming improvements. Do not treat ticket creation as issue resolution.

## Security
Use authenticated tenant identity, restrict channel access, redact sensitive data and store credentials in a managed secret store. Never request passwords or MFA codes. Keep production payloads out of Git. Human approval is required for privileged remediation.
