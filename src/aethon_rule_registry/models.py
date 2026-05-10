from enum import Enum
from dataclasses import dataclass


class RuleAction(str, Enum):
    ESCALATE_FOUNDER = "ESCALATE_FOUNDER"
    ESCALATE_MANAGER = "ESCALATE_MANAGER"
    ESCALATE_MONITOR = "ESCALATE_MONITOR"  # DEV-164: unknown errors → MONITOR haiku pre-triage
    DLQ = "DLQ"


@dataclass(frozen=True)
class Rule:
    pattern: str  # compiled to regex
    action: RuleAction
    retry_allowed: bool
    description: str


@dataclass(frozen=True)
class RuleMatch:
    action: RuleAction
    retry_allowed: bool
    description: str
