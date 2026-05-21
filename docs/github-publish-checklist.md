# GitHub Publish Checklist

Before publishing this project:

## Remove Sensitive Data

- Confirm no `.env` files are committed.
- Confirm no real company names are included unless intentionally public.
- Confirm no API keys, SSH keys, passwords, tokens, or private URLs are included.
- Confirm generated reports are either removed or sanitized.

## Decide License

Recommended options:

- MIT: easiest open-source adoption.
- Apache-2.0: stronger patent language.
- Proprietary: if this is a commercial framework first.

## Repository Setup

- Create repository: `agent-trust-shield`.
- Add short description: `AI-agent security baseline, threat model, and assessment starter kit`.
- Add topics:
  - `ai-security`
  - `agent-governance`
  - `cybersecurity`
  - `data-protection`
  - `server-hardening`

## First Public README Message

Lead with the business fear:

> Companies want AI agents, but they do not know what data can leak. Agent Trust Shield helps define the boundary before agents touch sensitive systems.

## First Issues To Create

- Add server scanner module.
- Add provider data-flow register.
- Add secret scanner.
- Add workspace access inventory template.
- Add report scoring model.
- Add examples for agency, ecommerce, real estate, and SaaS.

