# AgentOps: quality evaluation starter

A portfolio demonstration for reviewing AI support agent outcomes. Uses fictional, human-labeled results; it does not run an AI model or claim production performance. Python 3.9+, standard library only.

## Run

From this directory:

```sh
python evaluate.py sample.csv
python -m unittest -v
```

## Review workflow

1. Define expected outcomes and escalation rules before testing.
2. Collect representative cases, including ambiguous requests and permission boundaries.
3. Have a reviewer compare the response and action evidence with the expected outcome. Mark correct only when factual, policy-compliant and complete. Mark resolved only when completion is verified.
4. Run the evaluator. All percentage denominators are all reviewed cases; empty sets return null. Autonomous resolution requires correctness, completion, no escalation and no required escalation.
5. Classify failures, assign owners, revise instructions or knowledge, and rerun the same cases plus a holdout set.
6. Block release for missed mandatory escalations; agree other thresholds with the business owner. Compare versions on the same test set.

## Optional integrations

No plugins or credentials are needed for the starter. For a future live agent, use an approved read-only knowledge connector (SharePoint, Notion or Google Drive), a ticketing connector (Jira or Zendesk), and a model API such as OpenAI or Anthropic. Availability and permissions depend on the platform. Keep credentials in environment variables or a secret manager; use least privilege and require human approval for external writes. Record model and prompt versions, latency and token cost in a separate run log. Never publish real customer records.

See [review instructions](review-instructions.md) for a reusable reviewer prompt and improvement process.

## Performance dashboard

Run `python dashboard.py sample.csv report.html` and open report.html in a browser. No web server or external JavaScript is needed. Choose a new output filename if the report already exists. Generated reports are ignored by Git.

The fictional sample produces 5 reviewed cases, 60% accuracy, 40% verified autonomous resolution, 20% escalation and 1 missed mandatory escalation. The sample therefore fails the mandatory escalation release gate. These numbers are illustrative, not measured production outcomes.

## Further reading

- [Operations playbook](operations-playbook.md): roles, weekly review and release criteria.
- [Integration guide](integrations.md): optional systems, data flow and permissions.

## Limitations

The dashboard summarizes reviewer labels; it cannot independently verify model correctness. No live model, ticketing or knowledge-base connection is implemented. Cost and latency tracking remain future work.

## Regression testing

Compare a baseline and candidate using `python regression.py sample.csv sample_candidate.csv`. See the [regression guide](regression-guide.md) for release gates, example results and improvement tickets.
