"""Data models for the rule registry."""

from enum import Enum
from dataclasses import dataclass


class RuleAction(str, Enum):
    """Actions the orchestrator can take when a rule matches an error.

    Members:
        ESCALATE_FOUNDER: Alert the founder immediately (e.g. credit exhausted).
        ESCALATE_MANAGER: Route to MANAGER queue for triage.
        ESCALATE_MONITOR: Route to MONITOR for haiku pre-triage (DEV-164).
        DLQ: Dead-letter the message; retry governed by the rule.
    """

    ESCALATE_FOUNDER = "ESCALATE_FOUNDER"
    ESCALATE_MANAGER = "ESCALATE_MANAGER"
    ESCALATE_MONITOR = "ESCALATE_MONITOR"
    DLQ = "DLQ"


@dataclass(frozen=True)
class Rule:
    """A single escalation rule: regex pattern mapped to an action.

    Attributes:
        pattern: Regex pattern matched case-insensitively against error text.
        action: The escalation action to take on match.
        retry_allowed: Whether the caller may retry after this match.
        description: Human-readable summary for logs and alerts.
    """

    pattern: str
    action: RuleAction
    retry_allowed: bool
    description: str


@dataclass(frozen=True)
class RuleMatch:
    """Result returned by ``RuleRegistry.match()`` when a rule fires.

    Attributes:
        action: The escalation action dictated by the matched rule.
        retry_allowed: Whether the caller may retry.
        description: Human-readable summary from the matched rule.
    """

    action: RuleAction
    retry_allowed: bool
    description: str
