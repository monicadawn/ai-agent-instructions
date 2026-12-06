# Regression testing and release decisions

## Business problem
An agent instruction change can fix one issue while breaking another. Compare reviewed results before releasing a new version.

## Quick start
From agentops:
```sh
python regression.py sample.csv sample_candidate.csv
python -m unittest -v
```

The fictional candidate improves accuracy from 60% to 100% and verified autonomous resolution from 40% to 60%, with no missed required escalations. This is a constructed example, not an actual model experiment.

## Release gate
The example gate rejects missing mandatory escalations, any previously correct case becoming incorrect, or lower overall accuracy or autonomous resolution. Exit code 1 means the gate failed; malformed input raises an error. This conservative gate is a starting point, not a substitute for business approval.

Use the same case IDs and unchanged escalation requirements for both runs. Record prompt, model, tool and knowledge versions privately. Reviewers must use the same expected outcomes and rubric. Include a separate holdout set and representative high-risk cases. A passing gate does not prove safety or production readiness.

## Improvement ticket template
- Case ID and observed failure
- Expected behavior and approved policy reference
- Root cause and proposed change
- Owner and target date
- Regression evidence and reviewer approval
- Rollback version
