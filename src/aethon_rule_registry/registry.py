import re
import yaml
from pathlib import Path
from .models import Rule, RuleAction, RuleMatch


class RuleRegistry:
    """First-match-wins escalation rule registry.

    Rules are evaluated in declaration order. The first rule whose regex
    pattern matches the concatenation of ``reason_code`` and ``details``
    wins. If no rule matches, ``match()`` returns ``None``.

    Construct directly from a list of ``Rule`` objects, or use
    ``from_yaml()`` to load from a YAML file.
    """

    def __init__(self, rules: list[Rule]) -> None:
        self._rules = rules
        self._compiled = [
            (re.compile(r.pattern, re.IGNORECASE), r) for r in rules
        ]

    @classmethod
    def from_yaml(cls, path: str | Path) -> "RuleRegistry":
        """Load rules from a YAML file.

        Raises FileNotFoundError or yaml.YAMLError on failure.
        """
        resolved = Path(path)
        if not resolved.exists():
            raise FileNotFoundError(f"Rules file not found: {resolved}")

        with resolved.open() as fh:
            data = yaml.safe_load(fh)

        if not isinstance(data, dict):
            raise ValueError(
                f"Expected YAML mapping at top level, got {type(data).__name__}"
            )

        rules: list[Rule] = []
        for entry in data.get("rules", []):
            rules.append(
                Rule(
                    pattern=entry["pattern"],
                    action=RuleAction(entry["action"]),
                    retry_allowed=bool(entry["retry_allowed"]),
                    description=entry["description"],
                )
            )
        return cls(rules)

    def match(self, reason_code: str = "", details: str = "") -> RuleMatch | None:
        """Return first matching RuleMatch, or None if no rule matches.

        Matches against concatenation of reason_code and details.
        Case-insensitive. First match wins.
        """
        haystack = f"{reason_code} {details}"
        for pattern, rule in self._compiled:
            if pattern.search(haystack):
                return RuleMatch(
                    action=rule.action,
                    retry_allowed=rule.retry_allowed,
                    description=rule.description,
                )
        return None
