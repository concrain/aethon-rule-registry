---
module: infra/sidecar/rule-registry
type: library
owner: god-node
depends: []
consumers: [infra/sidecar/state-machine, infra/sidecar/chassis]
related: [rules:rule:test-coverage-gates, knowledge:arch:distributed-patterns]
last-verified: 2026-12-21T12:11:15Z
---

# aethon-rule-registry

Declarative escalation rule registry for the MANAGER orchestration state machine.

---

## What breaks without this?

The state machine calls `transition()` with `rule_match=None` on every failure.
Without a registry, every error is treated identically: unconditional retry.
Non-retryable errors (credit exhausted, schema invalid) loop forever,
exhausting API quota and burying actionable signals in noise. The registry
breaks the loop — each error class gets a deliberate action: escalate founder,
escalate manager, or dead-letter queue.

---

## Install

This package is part of the aethon sidecar family. Clone it beside the other packages with the one-command bootstrap in the [aethon-chassis README](https://github.com/concrain/aethon-chassis#workspace-layout), then add it to your `pixi.toml` as a path dependency:

```toml
[pypi-dependencies]
aethon-rule-registry = { path = "../rule-registry", editable = true }
```

Or take it through the chassis, which re-exports every sidecar from one install:

```toml
[pypi-dependencies]
aethon-chassis = { path = "../chassis", editable = true }
```

Source: https://github.com/concrain/aethon-rule-registry

---

## How do I use it?

```python
from pathlib import Path
from aethon_rule_registry import RuleRegistry, RuleAction

# Load from the built-in rules file (or a custom path)
registry = RuleRegistry.from_yaml(Path("rules.yml"))

# Match a verdict's reason_code and details
match = registry.match(reason_code="schema_invalid", details="field 'action' missing")

if match is None:
    # No rule matched — apply default handling
    ...
elif match.action == RuleAction.ESCALATE_FOUNDER:
    # Notify founder immediately
    ...
elif match.action == RuleAction.ESCALATE_MANAGER:
    # Route to MANAGER queue
    ...
elif match.action == RuleAction.ESCALATE_MONITOR:
    # Route to MONITOR for haiku pre-triage (DEV-164)
    ...
elif match.action == RuleAction.DLQ:
    # Dead-letter the message; retry if match.retry_allowed
    ...
```

### Programmatic construction (no YAML)

```python
from aethon_rule_registry import Rule, RuleAction, RuleRegistry

rules = [
    Rule(
        pattern="merge.conflict",
        action=RuleAction.ESCALATE_MANAGER,
        retry_allowed=False,
        description="Merge conflict — route to MANAGER",
    ),
    Rule(
        pattern="credit.balance",
        action=RuleAction.ESCALATE_FOUNDER,
        retry_allowed=False,
        description="Credit exhausted — alert founder",
    ),
]
registry = RuleRegistry(rules)

result = registry.match(reason_code="merge_conflict")
assert result is not None
assert result.action == RuleAction.ESCALATE_MANAGER

# No match returns None
result = registry.match(reason_code="totally_unrelated")
assert result is None
```

---

## How does it work?

```mermaid
flowchart TD
    V[Verdict\nreason_code + details] --> M[registry.match]
    M --> |pattern loop\nfirst match wins| R{RuleMatch?}
    R -- None --> D[default handling\nno rule matched]
    R -- ESCALATE_FOUNDER --> F[alert founder\nno retry]
    R -- ESCALATE_MANAGER --> MGR[route to MANAGER\nretry per rule]
    R -- ESCALATE_MONITOR --> MON[haiku pre-triage\nDEV-164 catch-all]
    R -- DLQ --> Q[dead-letter queue\nretry per rule]
```

Matching is case-insensitive. The concatenation of `reason_code` and `details`
is searched against each rule's regex pattern in declaration order. The first
match wins. If no rule matches, `match()` returns `None` and the caller applies
its own fallback.

---

## Error handling

| Error | Cause | Result |
|-------|-------|--------|
| `FileNotFoundError` | YAML path does not exist | raised from `from_yaml` |
| `yaml.YAMLError` | Malformed YAML | raised from `from_yaml` |
| `ValueError` | Empty, null, or non-dict YAML top level | raised from `from_yaml` |
| `KeyError` | Rule entry missing required field | raised during parse |
| `ValueError` | Unknown `action` string | raised by `RuleAction(...)` |

---

## Configuration

| Field | Type | Description |
|-------|------|-------------|
| `pattern` | `str` (regex) | Case-insensitive pattern matched against `reason_code + " " + details` |
| `action` | `ESCALATE_FOUNDER \| ESCALATE_MANAGER \| ESCALATE_MONITOR \| DLQ` | Action to take on match |
| `retry_allowed` | `bool` | Whether the caller may retry after this match |
| `description` | `str` | Human-readable summary for logs and alerts |

---

## References

- Story: DEV-154
- ARCH epic: ARCH-43-C
- Schema: `src/aethon_rule_registry/models.py`
- Built-in rules: `rules.yml`

<!-- no diagram: trivial internal flow shown above -->


Last verified: 2026-08-24

## License

MIT. See [LICENSE](LICENSE).
