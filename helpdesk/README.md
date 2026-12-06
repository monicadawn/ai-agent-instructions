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

## File-by-file implementation guide

| File | What it does |
|---|---|
| [deployment-checklist.md](deployment-checklist.md) | Start here: manual Teams and Lists pilot setup |
| [teams.md](teams.md) | Explains Teams card and bot integration options |
| [ticketing.md](ticketing.md) | Defines list schema and alternative ticketing providers |
| [routing-rules.md](routing-rules.md) | Priority, queue and human approval decision table |
| [intake-card.json](intake-card.json) | Teams form template for employee requests |
| [intake.py](intake.py) | Validates inputs and generates local ticket previews |
| [sample_request.json](sample_request.json) | Fictional input for local testing |
| [test_intake.py](test_intake.py) | Unit tests for routing and validation |
| [acceptance-tests.md](acceptance-tests.md) | End-to-end pilot test checklist |
| [list-schema.csv](list-schema.csv) | Column reference for manually creating the Microsoft List; not an importable schema |
| [knowledge-base.md](knowledge-base.md) | SharePoint knowledge governance and optional AI self-service |
| [status-and-sla.md](status-and-sla.md) | Status notifications, overdue alerts and reporting design |

For the first pilot, implement intake, ticket creation and confirmation before adding AI, knowledge search or device remediation. The routing demo is deterministic, not an AI model.

## Technician assignments and management

- [Assignment workflow](assignment-workflow.md): skill-based dispatch, availability, workload and ownership.
- [assign.py](assign.py): local assignment recommendation; run with [sample_assignment.json](sample_assignment.json).
- [test_assign.py](test_assign.py): five assignment unit tests.
- [Planner integration](planner-integration.md): optional task board synchronized from the authoritative ticket list.
- [Manager views](manager-views.md): unassigned, overdue, critical and technician-specific queues.

Start with manual assignment, then pilot automatic recommendations before enabling writes. All examples are fictional.
