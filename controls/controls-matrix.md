# Controls Matrix

| Control ID | Area | Control | Evidence | Priority |
|---|---|---|---|---|
| ATS-001 | Access | Maintain access inventory for humans, agents, service accounts, and providers. | Access register | High |
| ATS-002 | Access | Use least privilege for every AI agent. | Agent policy | High |
| ATS-003 | Access | Separate read-only, write, admin, and production roles. | Permission map | High |
| ATS-004 | Secrets | Never paste secrets into prompts or chat. | Operating policy | Critical |
| ATS-005 | Secrets | Keep `.env`, keys, dumps, and backups outside public web roots. | Secret scan report | Critical |
| ATS-006 | Secrets | Rotate any secret that may have been exposed. | Rotation log | High |
| ATS-007 | Server | Public databases must be blocked. | Port scan | Critical |
| ATS-008 | Server | SSH must be key-only and limited to intended users. | SSH config report | High |
| ATS-009 | Server | Admin panels must use strong auth and preferably 2FA/IP restriction. | Admin settings evidence | High |
| ATS-010 | Server | Disable FTP unless explicitly required. | Service list | Medium |
| ATS-011 | Agent Tools | External send/delete/deploy/spend actions require approval. | Approval log | Critical |
| ATS-012 | Agent Tools | Dangerous tools must be disabled by default. | Tool registry | High |
| ATS-013 | Data | Classify data before granting agent access. | Data inventory | High |
| ATS-014 | Data | Restricted data must not leave approved systems. | Data flow map | Critical |
| ATS-015 | Logging | Redact secrets and sensitive data from logs. | Log policy | High |
| ATS-016 | Logging | Set retention and access control for agent logs. | Log settings | Medium |
| ATS-017 | Monitoring | Alert on new public ports, failed logins, and public secret files. | Monitoring config | High |
| ATS-018 | Recovery | Backups must be off-server and restore-tested. | Restore test record | High |
| ATS-019 | Provider | Document external AI providers and data usage policies. | Provider register | High |
| ATS-020 | Governance | Review agent access on a fixed schedule. | Review log | Medium |

