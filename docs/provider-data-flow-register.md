# Provider Data-Flow Register

Use this to document where company data goes when AI agents operate.

| Provider | System | Data Sent | Data Stored | Retention Known | Training Use Known | Jurisdiction | Admin Owner | Risk |
|---|---|---|---|---|---|---|---|---|
| OpenAI | AI model/API | Prompts, files, tool context | To verify | To verify | To verify | To verify | TBD | High until verified |
| Google Workspace | Docs/Gmail/Drive | Documents, email metadata/content | Yes | To verify | N/A | To verify | TBD | Medium |
| GitHub | Code repo | Source code, issues, PRs | Yes | To verify | N/A | To verify | TBD | Medium |
| Hosting/Plesk | Server | Site files, logs, databases | Yes | To verify | N/A | To verify | TBD | High |

## Rule

Do not claim a provider is safe until these are documented:

- what data is sent;
- whether data is stored;
- retention period;
- training/model-improvement policy;
- jurisdiction and legal-request exposure;
- deletion/export process;
- admin users;
- contract/DPA status if needed.

