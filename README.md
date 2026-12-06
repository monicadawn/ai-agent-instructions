# AI agent instructions

Reusable Markdown instructions for AI assistants and agent workflows. Each file explains its purpose and use near the beginning. These are instructions to adapt for your platform, not independent applications.

## Agent operations and evaluation

- [AgentOps quality evaluation toolkit](agentops/README.md): Measure human-reviewed agent accuracy, autonomous resolution, escalation and failure categories using fictional sample data and Python tests.

## Software development

- [Code reviewer](software-development/code-reviewer.md): Reviews a code sample for correctness, security, readability, and other issues.
- [QA assistant](software-development/qa-assistant.md): Plans and runs tests, then reports the results.

## IT service delivery

- [Microsoft Teams IT help desk](helpdesk/README.md): Local ticket intake and routing demo, Teams adaptive card, and Microsoft Lists/Jira/Zendesk integration guides.

## Business and client work

- [IT help desk agent](business/it-helpdesk-agent.md): Troubleshoot and escalate employee support requests.
- [Invoice review agent](business/invoice-review-agent.md): Identify accounting exceptions for human review.

- [Classify business leads](business/classify-business-leads.md): Categorize businesses using supplied evidence.
- [Draft a client proposal](business/proposal-draft.md): Create a proposal draft without inventing terms.
- [Client onboarding plan](business/client-onboarding-plan.md): Turn kickoff notes into tasks and draft communications.

## Communication and content

- [Inbox triage suggestions](communication/inbox-triage.md): Suggest email categories for review.
- [Video title variants](content/video-title-variants.md): Develop title options for a specific audience.

## Research

- [Research assistant](research/research-assistant.md): Investigates a question and prepares a concise, sourced summary.
- [Evidence review](research/evidence-review.md): Compare supplied studies and identify limitations.

## Getting started

Open a file, read the notes at the beginning, and provide the input it requests. Some platforms support the frontmatter at the top; others require you to copy the instructions into an agent configuration or prompt. Model names and tool permissions may need adjustment.

Review tool access before use. Run unfamiliar code in an isolated environment, use sample data where possible, and do not include passwords, private account details, or confidential information in shared prompts.
