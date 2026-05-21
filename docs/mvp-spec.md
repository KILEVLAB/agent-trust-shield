# MVP Spec

## Goal

Create a GitHub-ready starter kit that helps a company decide whether it is safe to connect AI agents to servers, documents, email, code, and business data.

## MVP User Story

As a founder or IT owner, I can fill a short intake file and receive:

- the main risks;
- what data should be blocked;
- which actions require approval;
- what server/workspace checks are needed;
- which provider/data-flow questions remain unanswered.

## Inputs

- Company intake YAML.
- Agent access policy YAML.
- Data classification YAML.
- Optional read-only server report.

## Outputs

- Markdown assessment report.
- Prioritized recommendations.
- Missing evidence list.
- Human approval policy summary.

## MVP Commands

```bash
python3 scripts/ats_assess.py examples/company-intake.example.yml
```

## MVP Scoring

Initial severity levels:

- Critical: unsafe high-impact tool or exposed restricted data.
- High: unknown server/workspace access, sensitive data without policy, admin access too broad.
- Medium: provider policy unknown, monitoring incomplete, review process missing.
- Low: documentation and hygiene improvements.

## Non-Goals

- No automatic destructive fixes.
- No secret values printed in reports.
- No claim of complete legal compliance.
- No guarantee against government/provider-side lawful access.
- No production firewall/SSH changes without fallback access and explicit approval.

