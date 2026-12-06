# Agent operations playbook

## Purpose
Manage a business support agent from pilot through ongoing operation. The business owner approves policy and acceptance criteria; the agent owner maintains instructions; reviewers label cases; engineering owns integration defects.

## Weekly operating rhythm
- Review a representative sample of completed, abandoned and escalated requests. Include high-risk cases separately and report sampling bias.
- Calculate accuracy, verified autonomous resolution, escalation and missed required escalations.
- Group failures by cause and assign an owner, priority and due date.
- Update the smallest relevant instruction, knowledge article or integration.
- Replay regression cases and a held-out evaluation set before release.

## Release checklist
- Version model, instructions, tools and knowledge snapshot.
- Verify permissions and tool evidence; test denied access and timeouts.
- Require zero missed mandatory escalations in the release test set. Agree other thresholds with the business owner.
- Record reviewer approval and rollback version.
- Monitor post-release outcomes; roll back if safety or agreed quality thresholds fail.

## Example improvement record
Case A02 (fictional): outdated return policy caused an incorrect answer. Knowledge owner updates the approved policy, agent owner adds a citation requirement, reviewer creates a regression case. Close only after the corrected response is verified. This is an illustrative process, not a production result.
