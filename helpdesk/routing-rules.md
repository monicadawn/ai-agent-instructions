# Ticket routing and ownership

Apply these rules in order, using validated inputs.

| Condition | Priority | Queue | Human review |
|---|---|---|---|
| Security category | P1 | Security | Required |
| Organization affected AND work blocked | P1 | IT support | Required for access requests |
| Work blocked OR team/organization affected | P2 | IT support | Required for access requests |
| Otherwise | P3 | IT support | Required for access requests |

These are sample priorities, not universal incident severity definitions. The IT owner should approve them. Assign by queue using a maintained mapping of queue to authorized owner. If no owner is configured, notify the service desk lead rather than guessing.

For P1 notify the on-call owner immediately using an approved channel. Do not perform privileged remediation automatically. Ticket creation is not approval to reset passwords, grant access or change devices.
