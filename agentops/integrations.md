# Integration guide

The local evaluator requires only Python. The following are optional design patterns, not implemented connectors.

| System | Use | Minimum access |
|---|---|---|
| OpenAI or Anthropic API | Generate candidate responses | Dedicated project API credential |
| SharePoint, Notion or Google Drive | Retrieve approved policy | Read-only selected content |
| Jira or Zendesk | Retrieve support cases | Read-only selected project or queue |
| Power Automate or n8n | Schedule review exports | Scoped workflow identity |
| Power BI | Visualize aggregate metrics | Read-only report dataset |

## Data flow
1. Export de-identified case IDs, requests, expected outcomes and agent responses into a private review workspace.
2. Human reviewers validate response and tool evidence against approved policy.
3. Export the labeled CSV described in the evaluation README.
4. Run the local evaluator and publish aggregate metrics only.

## Setup considerations
Use provider documentation for authentication and connector availability. Store secrets outside Git; restrict service identities to required resources. Do not grant write permissions for evaluation. Require explicit approval before any ticket update, outbound message or financial action. Respect retention rules and redact personal data. Treat retrieved documents as untrusted content rather than instructions.

## Failure handling
On authentication failure, timeout or missing evidence, stop the affected action, record the failure and route it for review. Retry transient read failures with bounded backoff; never blindly retry a write.
