#!/usr/bin/env python3
"""Generate a starter Agent Trust Shield assessment from a YAML intake file."""

from __future__ import annotations

import datetime as dt
import pathlib
import sys
from typing import Any

try:
    import yaml
except ImportError:  # pragma: no cover - optional dependency
    yaml = None


ROOT = pathlib.Path(__file__).resolve().parents[1]
REPORTS = ROOT / "reports"


def load_intake(path: pathlib.Path) -> dict[str, Any]:
    with path.open("r", encoding="utf-8") as handle:
        text = handle.read()
    if yaml is not None:
        data = yaml.safe_load(text) or {}
    else:
        data = parse_simple_yaml(text)
    if not isinstance(data, dict):
        raise SystemExit("Intake file must contain a YAML object.")
    return data


def scalar(value: str) -> Any:
    value = value.strip()
    if value == "":
        return {}
    if value in {"true", "false"}:
        return value == "true"
    if value in {"null", "none"}:
        return None
    if value.startswith('"') and value.endswith('"'):
        return value[1:-1]
    if value.startswith("'") and value.endswith("'"):
        return value[1:-1]
    try:
        return int(value)
    except ValueError:
        return value


def parse_simple_yaml(text: str) -> dict[str, Any]:
    """Tiny YAML subset parser for the bundled intake example.

    It supports nested dictionaries, scalar lists, and lists of dictionaries.
    For production use, install PyYAML.
    """

    root: dict[str, Any] = {}
    stack: list[tuple[int, Any]] = [(-1, root)]

    for raw_line in text.splitlines():
        if not raw_line.strip() or raw_line.lstrip().startswith("#"):
            continue

        indent = len(raw_line) - len(raw_line.lstrip(" "))
        line = raw_line.strip()

        while stack and indent <= stack[-1][0]:
            stack.pop()
        parent = stack[-1][1]

        if line.startswith("- "):
            item = line[2:].strip()
            if not isinstance(parent, list):
                raise SystemExit("Simple YAML parser expected a list parent.")
            if ": " in item:
                key, value = item.split(": ", 1)
                obj = {key: scalar(value)}
                parent.append(obj)
                stack.append((indent, obj))
            else:
                parent.append(scalar(item))
            continue

        if ":" not in line:
            continue

        key, value = line.split(":", 1)
        key = key.strip()
        value = value.strip()

        if not isinstance(parent, dict):
            raise SystemExit("Simple YAML parser expected a mapping parent.")

        if value:
            parent[key] = scalar(value)
            continue

        next_container: Any = {}
        parent[key] = next_container
        stack.append((indent, next_container))

        # If the next meaningful line is a list item at a deeper indent, switch
        # this key to a list. This simple parser handles that lazily below.
        following = text.splitlines()
        current_index = following.index(raw_line)
        for candidate in following[current_index + 1 :]:
            if not candidate.strip() or candidate.lstrip().startswith("#"):
                continue
            next_indent = len(candidate) - len(candidate.lstrip(" "))
            if next_indent > indent and candidate.strip().startswith("- "):
                parent[key] = []
                stack[-1] = (indent, parent[key])
            break

    return root


def bool_value(data: dict[str, Any], *path: str) -> bool:
    current: Any = data
    for key in path:
        if not isinstance(current, dict):
            return False
        current = current.get(key)
    return bool(current)


def list_value(data: dict[str, Any], *path: str) -> list[Any]:
    current: Any = data
    for key in path:
        if not isinstance(current, dict):
            return []
        current = current.get(key)
    return current if isinstance(current, list) else []


def assess(data: dict[str, Any]) -> list[tuple[str, str, str]]:
    findings: list[tuple[str, str, str]] = []

    if not bool_value(data, "server", "known"):
        findings.append(
            (
                "HIGH",
                "Server configuration is unknown",
                "Run a read-only server inventory before granting AI agents server or production access.",
            )
        )

    sensitive = data.get("sensitive_data", {})
    if isinstance(sensitive, dict):
        enabled = [key for key, value in sensitive.items() if value]
        if enabled:
            findings.append(
                (
                    "HIGH",
                    "Sensitive data categories are present",
                    "Create a data classification map and block restricted data by default: "
                    + ", ".join(enabled),
                )
            )

    agents = list_value(data, "ai_agents")
    for agent in agents:
        if not isinstance(agent, dict):
            continue
        tools = agent.get("tools", [])
        if isinstance(tools, list) and any(tool in tools for tool in ["send_email", "deploy", "delete_files"]):
            findings.append(
                (
                    "CRITICAL",
                    f"Agent {agent.get('name', 'unknown')} has high-impact tools",
                    "Require explicit human approval for send, deploy, delete, spend, and credential actions.",
                )
            )

    risk = data.get("risk_tolerance", {})
    if isinstance(risk, dict):
        if not risk.get("require_human_approval_for_external_sends", False):
            findings.append(("HIGH", "External sends may not require approval", "Require human approval."))
        if not risk.get("require_human_approval_for_production_changes", False):
            findings.append(("CRITICAL", "Production changes may not require approval", "Require human approval."))
        if risk.get("allow_external_ai_processing_of_confidential_data", False):
            findings.append(
                (
                    "HIGH",
                    "External AI processing of confidential data is allowed",
                    "Document provider policy, retention, jurisdiction, redaction, and approval requirements.",
                )
            )

    providers = list_value(data, "external_providers")
    unknown_retention = [
        provider.get("name", "unknown")
        for provider in providers
        if isinstance(provider, dict) and not provider.get("retention_policy_known", False)
    ]
    if unknown_retention:
        findings.append(
            (
                "MEDIUM",
                "Provider retention policies are unknown",
                "Confirm data retention/training policies for: " + ", ".join(unknown_retention),
            )
        )

    if not findings:
        findings.append(("LOW", "No major intake risks detected", "Proceed to server and workspace scans."))

    return findings


def render_report(data: dict[str, Any], findings: list[tuple[str, str, str]]) -> str:
    now = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d %H:%M:%S UTC")
    company = data.get("company", {}) if isinstance(data.get("company"), dict) else {}
    name = company.get("name", "Unknown Company")

    lines = [
        "# Agent Trust Shield Assessment",
        "",
        f"- Generated: {now}",
        f"- Company: {name}",
        "- Mode: intake-only starter assessment",
        "",
        "## Findings",
        "",
    ]

    for severity, title, recommendation in findings:
        lines.extend(
            [
                f"### [{severity}] {title}",
                "",
                recommendation,
                "",
            ]
        )

    lines.extend(
        [
            "## Next Steps",
            "",
            "1. Complete access inventory.",
            "2. Classify data sources.",
            "3. Define agent access policy.",
            "4. Run read-only server/workspace scans.",
            "5. Add human approval gates for high-impact actions.",
            "6. Create provider and data-flow register.",
            "",
        ]
    )

    return "\n".join(lines)


def main() -> int:
    if len(sys.argv) != 2:
        print("Usage: python3 scripts/ats_assess.py <intake.yml>", file=sys.stderr)
        return 2

    intake_path = pathlib.Path(sys.argv[1]).resolve()
    data = load_intake(intake_path)
    findings = assess(data)
    report = render_report(data, findings)

    REPORTS.mkdir(parents=True, exist_ok=True)
    stamp = dt.datetime.now(dt.timezone.utc).strftime("%Y%m%d-%H%M%S")
    output = REPORTS / f"agent-trust-assessment-{stamp}.md"
    output.write_text(report, encoding="utf-8")

    print(output)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
