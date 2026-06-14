"""aethon-rule-registry — declarative escalation rule registry."""

from .models import Rule, RuleAction, RuleMatch
from .registry import RuleRegistry

__version__ = "0.3.0"

__all__ = ["Rule", "RuleAction", "RuleMatch", "RuleRegistry", "__version__"]
