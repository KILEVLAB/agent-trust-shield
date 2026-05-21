# Agent Trust Shield

Universal starting kit for securing servers and business data before giving AI agents access.

## MVP Status

This repository is an MVP contour: enough structure and code to show the product direction, generate a starter assessment, and discuss pilots or investment. It is not a finished security product yet.

For a simple Bahasa Indonesia explanation, see [docs/overview-id.md](docs/overview-id.md).

## Problem

Companies want to use AI agents for operations, analytics, support, coding, sales, finance, and internal automation.

But they hesitate because they do not know:

- what data the agent can see;
- whether prompts, files, logs, and tool calls can leak private information;
- whether external AI providers store or train on sensitive data;
- whether employees or contractors can over-share secrets;
- whether server credentials are too broad;
- whether regulators, tax authorities, providers, or attackers can later access sensitive commercial data;
- how to prove that the AI agent is operating inside a controlled boundary.

Agent Trust Shield is a practical model for creating that boundary.

## What This Project Provides

- A universal AI-agent threat model.
- A server and workspace cyber-protection baseline.
- A data classification model for agent access.
- A control matrix for policies, infrastructure, secrets, logging, monitoring, and human approval.
- A starter policy format for defining what agents may read, write, send, store, or call.
- A CLI skeleton for generating project-specific security briefs and checklists.

## What This Project Does Not Promise

No tool can guarantee protection from every hacker, every insider, every provider-side legal request, every government request, or every unknown software vulnerability.

The goal is to reduce risk, create a controlled operating model, produce auditable evidence, and make AI-agent adoption safer for commercial use.

## Core Concept

Treat every AI agent like a privileged junior employee with speed, memory, tool access, and possible external dependencies.

The company must define:

1. What the agent may know.
2. What the agent may do.
3. Which tools the agent may call.
4. Which data must never leave the company boundary.
5. Which actions require human approval.
6. Which logs are retained, redacted, or deleted.
7. How to revoke access quickly.

## Repository Map

```text
docs/
  product-brief.md
  threat-model.md
  universal-security-baseline.md
  implementation-roadmap.md
  mvp-spec.md
  provider-data-flow-register.md
  github-publish-checklist.md

controls/
  controls-matrix.md

policies/
  agent-access-policy.template.yml
  data-classification.yml

examples/
  company-intake.example.yml

scripts/
  ats_assess.py
```

## MVP Flow

1. Fill out `examples/company-intake.example.yml` for a company/server/workspace.
2. Define agent access policy using `policies/agent-access-policy.template.yml`.
3. Run:

```bash
python3 scripts/ats_assess.py examples/company-intake.example.yml
```

4. Get a Markdown security starting brief in `reports/`.

Example output:

```text
# Agent Trust Shield Assessment

## Findings

### [HIGH] Server configuration is unknown
Run a read-only server inventory before granting AI agents server or production access.
```

## Commercial Positioning

Agent Trust Shield can become:

- a consulting assessment framework;
- a GitHub open-source starter kit;
- a SaaS onboarding questionnaire;
- an AI-agent governance dashboard;
- a server/workspace scanner;
- a compliance evidence pack for companies adopting AI agents.

## First Target Customer

Small and medium companies using AI agents with access to:

- servers;
- CRMs;
- Google Drive;
- Gmail;
- Slack/Teams;
- code repositories;
- financial spreadsheets;
- customer databases;
- private operational documents.

## Security Principles

- Least privilege by default.
- No secrets in prompts.
- No secrets in public repos.
- No public `.env`, backups, logs, or database dumps.
- Human approval for external send, delete, payment, deployment, and credential changes.
- Redact before logging.
- Separate read-only, write, admin, and production access.
- Keep audit evidence without storing raw sensitive data.
- Always keep a rollback and revocation path.

## Current Status

This is an early project skeleton. It is already useful as a consulting starter kit and GitHub seed, but the scanner and monitoring modules are intentionally minimal.

First working command:

```bash
python3 scripts/ats_assess.py examples/company-intake.example.yml
```
