"""
Policy Enforcement Point (PEP) — EuroHealth AI Helpdesk

Reads governance rules from governance/policies/*.yaml and enforces them
on every query-response pair BEFORE the user sees the response.

This is the bridge between Pillar 2 (governance/) and Pillar 3 (code).
"""

import re
from pathlib import Path

import yaml


class PolicyEnforcementPoint:
    """PEP: checks every response against governance policy rules.

    Loads YAML policy files from governance/policies/ and applies rules
    in order. First matching rule wins.
    """

    def __init__(self, policies_folder: str):
        """Load all YAML policy files from the given folder.

        Args:
            policies_folder: Path to folder containing .yaml policy files.
        """
        self.rules = []
        policies_path = Path(policies_folder)

        if not policies_path.exists():
            print(f"[PEP] Warning: policies folder not found: {policies_folder}")
            return

        for yaml_file in sorted(policies_path.glob("*.yaml")):
            try:
                with open(yaml_file, "r", encoding="utf-8") as f:
                    policy = yaml.safe_load(f)

                if policy and "rules" in policy:
                    for rule in policy["rules"]:
                        rule["_source_file"] = yaml_file.name
                        self.rules.append(rule)
            except yaml.YAMLError as e:
                print(f"[PEP] Error loading {yaml_file.name}: {e}")

        print(f"[PEP] Loaded {len(self.rules)} rules from {policies_path}")

    @property
    def rule_count(self) -> int:
        """Return the number of loaded policy rules."""
        return len(self.rules)

    def check(self, query: str, response: str) -> dict:
        """Check a query-response pair against all loaded policy rules.

        Args:
            query: The user's original query.
            response: The generated response (before user sees it).

        Returns:
            Dict with 'action', 'rule_id', 'reason', 'redirect_message'.
            Action is 'allow' if no rules triggered.
        """
        combined_text = f"{query} {response}".lower()

        for rule in self.rules:
            condition = rule.get("condition", {})
            condition_type = condition.get("type", "")

            triggered = False

            if condition_type == "keyword_match":
                patterns = condition.get("patterns", [])
                for pattern in patterns:
                    if pattern.lower() in combined_text:
                        triggered = True
                        break

            elif condition_type == "regex":
                regex_pattern = condition.get("pattern", "")
                try:
                    if re.search(regex_pattern, combined_text):
                        triggered = True
                except re.error:
                    print(f"[PEP] Invalid regex in rule {rule.get('rule_id')}")

            elif condition_type == "confidence_threshold":
                # Confidence-based rules are handled at pipeline level
                pass

            if triggered:
                return {
                    "action": rule.get("action", "block"),
                    "rule_id": rule.get("rule_id", "unknown"),
                    "reason": rule.get("description", "Policy rule triggered"),
                    "redirect_message": rule.get(
                        "redirect_message",
                        "This request has been blocked by governance policy.",
                    ),
                }

        # No rules triggered — allow the response
        return {
            "action": "allow",
            "rule_id": None,
            "reason": None,
            "redirect_message": None,
        }
