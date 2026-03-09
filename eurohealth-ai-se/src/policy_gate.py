"""CI policy-validation gate for governance/policies YAML files."""

from __future__ import annotations

import argparse
from pathlib import Path
import sys

import yaml


REQUIRED_FILES = {
    "pii-protection.yaml",
    "scope-limitation.yaml",
    "escalation-rules.yaml",
}
ALLOWED_ACTIONS = {"allow", "block", "redirect", "redact", "escalate"}


def validate_policy_directory(policy_dir: Path) -> list[str]:
    """Return a list of validation errors for policy YAML files."""
    errors: list[str] = []

    if not policy_dir.exists():
        return [f"Policy directory does not exist: {policy_dir}"]

    for required in sorted(REQUIRED_FILES):
        required_path = policy_dir / required
        if not required_path.exists():
            errors.append(f"Missing required policy file: {required}")

    yaml_files = sorted(policy_dir.glob("*.yaml"))
    if not yaml_files:
        errors.append("No .yaml policy files found")
        return errors

    for path in yaml_files:
        try:
            payload = yaml.safe_load(path.read_text(encoding="utf-8"))
        except yaml.YAMLError as exc:
            errors.append(f"{path.name}: invalid YAML ({exc})")
            continue

        if not isinstance(payload, dict):
            errors.append(f"{path.name}: top-level structure must be a mapping")
            continue

        policy = payload.get("policy")
        if not isinstance(policy, dict):
            errors.append(f"{path.name}: missing 'policy' object")
        else:
            if not policy.get("id"):
                errors.append(f"{path.name}: policy.id is required")
            if not policy.get("name"):
                errors.append(f"{path.name}: policy.name is required")

        rules = payload.get("rules")
        if not isinstance(rules, list) or not rules:
            errors.append(f"{path.name}: 'rules' must be a non-empty list")
            continue

        for index, rule in enumerate(rules, start=1):
            if not isinstance(rule, dict):
                errors.append(f"{path.name}: rule #{index} must be an object")
                continue

            if not rule.get("rule_id"):
                errors.append(f"{path.name}: rule #{index} missing rule_id")

            action = rule.get("action")
            if action not in ALLOWED_ACTIONS:
                errors.append(
                    f"{path.name}: rule {rule.get('rule_id', f'#{index}')} has invalid action '{action}'"
                )

            condition = rule.get("condition")
            if not isinstance(condition, dict) or "type" not in condition:
                errors.append(
                    f"{path.name}: rule {rule.get('rule_id', f'#{index}')} missing condition.type"
                )

    return errors


def main() -> int:
    """CLI entrypoint for CI usage."""
    parser = argparse.ArgumentParser(description="Validate governance policy YAML files")
    parser.add_argument(
        "--policy-dir",
        type=Path,
        default=Path("governance/policies"),
        help="Directory containing policy YAML files",
    )
    args = parser.parse_args()

    errors = validate_policy_directory(args.policy_dir)
    if errors:
        print("Policy validation failed:")
        for error in errors:
            print(f"- {error}")
        return 1

    print(f"Policy validation passed for {args.policy_dir}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
