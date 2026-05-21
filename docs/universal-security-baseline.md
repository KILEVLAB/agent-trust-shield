# Universal Security Baseline

This baseline applies before connecting AI agents to any server, workspace, or sensitive business system.

## 1. Access Inventory

Document:

- server users;
- admin panel users;
- SSH keys;
- SaaS users;
- API keys;
- service accounts;
- bots;
- CI/CD credentials;
- AI-agent tool permissions.

Minimum output:

```text
who has access, why, what level, when last reviewed
```

## 2. Data Classification

Classify data before agent access:

- Public: safe to publish.
- Internal: company-only.
- Confidential: commercial/private, restricted.
- Restricted: secrets, credentials, regulated data, legal/financial critical data.

Agents should start with Public/Internal only.

Confidential and Restricted data require a written policy and human approval.

## 3. Server Baseline

Check:

- open ports;
- SSH config;
- firewall rules;
- admin panels;
- database exposure;
- FTP exposure;
- backups in web roots;
- `.env` or secrets in public folders;
- vulnerable plugins/services;
- sudo/docker users;
- cron jobs;
- auth logs;
- update status.

## 4. Agent Permission Baseline

Define each agent's permissions:

- read-only or write-capable;
- approved data sources;
- forbidden data sources;
- allowed tools;
- forbidden tools;
- max action scope;
- human approval triggers;
- log redaction rules;
- retention period;
- revocation method.

## 5. External Provider Baseline

For every provider involved:

- name;
- data sent;
- data stored;
- region/jurisdiction;
- retention policy;
- training usage policy;
- admin users;
- deletion/export process;
- contract/DPA status when relevant.

## 6. Logging Baseline

Logs must:

- redact secrets;
- avoid raw credentials;
- avoid unnecessary personal/financial data;
- be access-controlled;
- have retention limits;
- be searchable for audit events.

## 7. Human Approval Baseline

Require approval for:

- sending external messages;
- publishing content;
- deleting data;
- changing credentials;
- changing access rights;
- deploying to production;
- spending money;
- touching payment, legal, tax, or regulated records.

## 8. Recovery Baseline

Before any agent has write/admin access:

- backups exist;
- restore was tested;
- rollback path exists;
- access can be revoked;
- provider accounts have 2FA;
- incident contact is known.

