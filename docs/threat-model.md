# Universal AI Agent Threat Model

## Assets To Protect

- Financial numbers and forecasts.
- Customer lists, contracts, invoices, and payment data.
- Private project plans and strategy.
- API keys, SSH keys, database credentials, OAuth tokens.
- Source code and deployment credentials.
- Emails, Drive documents, chat history, CRM notes.
- Production servers and admin panels.
- Logs containing prompts, files, tool outputs, or personal data.

## Threat Actors

- External attackers.
- Malicious insiders.
- Careless employees or contractors.
- Over-permissioned AI agents.
- Compromised AI tools or plugins.
- Compromised SaaS accounts.
- Hosting/provider-side access.
- Lawful government or regulator requests to providers.
- Supply-chain attackers through dependencies or plugins.

## Main Failure Modes

1. Secret leakage
   - API keys pasted into prompts.
   - `.env` files committed to repos.
   - Credentials included in logs.
   - Private keys copied into agent context.

2. Data oversharing
   - Agent reads all Drive or Gmail instead of a narrow folder/thread.
   - Agent sends private data to external APIs.
   - Agent summarizes financial data into third-party systems.

3. Overpowered tools
   - Agent can delete files.
   - Agent can deploy to production.
   - Agent can send emails.
   - Agent can change DNS, payment settings, or access rights.

4. Bad logging
   - Prompts and tool outputs are stored raw.
   - Logs include secrets, personal data, financials, or customer data.
   - Logs are stored in public paths or shared with too many people.

5. Server compromise
   - Public admin ports.
   - Weak SSH/Plesk/WordPress credentials.
   - Old plugins or vulnerable services.
   - Database exposed to the internet.
   - Backups or dumps stored in web roots.

6. Provider and jurisdiction risk
   - Data processed by external AI providers.
   - Data stored in SaaS systems under legal request regimes.
   - No map of where data goes.

7. Human approval gaps
   - Agent sends something externally without approval.
   - Agent deletes or overwrites production data.
   - Agent rotates or exposes credentials without a record.

## Risk Model

Assess every agent action by:

- Data sensitivity.
- Tool power.
- External exposure.
- Reversibility.
- Business impact.
- Regulatory impact.
- Human approval requirement.

## Safe Default

If the action can send, delete, deploy, spend, publish, grant access, change credentials, or expose private business data, it requires explicit human approval.

