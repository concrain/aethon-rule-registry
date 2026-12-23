# aethon-rule-registry

A stateless, declarative error-to-action registry: a list of regex rules, first match wins, each rule names what to do and whether a retry is allowed. Load it from YAML or build it in code. Zero dependencies beyond PyYAML.

![Python 3.13](https://img.shields.io/badge/python-3.13-blue) ![pixi](https://img.shields.io/badge/built%20with-pixi-yellow) ![MIT](https://img.shields.io/badge/license-MIT-green)

## What this solves

When a worker fails, "retry" is the wrong answer for half the failures: an exhausted API credit, an invalid schema, a merge conflict. Retrying those loops forever, burns quota, and buries the one error a human needs to see. A rule registry turns the failure text into a deliberate decision — escalate to a person, route to a triage queue, or dead-letter — and keeps that decision in a file instead of in `if` statements scattered across services.

## Install

```toml
# pixi.toml
[pypi-dependencies]
aethon-rule-registry = { path = "../rule-registry", editable = true }
```

Part of the [aethon sidecar family](https://github.com/concrain/aethon-chassis); the chassis README has a one-command bootstrap that clones every package into the expected layout.

## Quick start

```yaml
# rules.yml
rules:
  - pattern: "credit.balance|quota exceeded"
    action: ESCALATE_FOUNDER
    retry_allowed: false
    description: Credit exhausted; a person has to act
  - pattern: "merge.conflict"
    action: ESCALATE_MANAGER
    retry_allowed: false
    description: Needs a human merge
  - pattern: "schema_invalid"
    action: DLQ
    retry_allowed: false
    description: Bad payload; park it
```

```python
from aethon_rule_registry import RuleRegistry, RuleAction

registry = RuleRegistry.from_yaml("rules.yml")

match = registry.match(reason_code="schema_invalid", details="field 'action' missing")
if match is None:
    retry()                                   # no rule: your default
elif match.action is RuleAction.DLQ:
    dead_letter(retry=match.retry_allowed)
elif match.action is RuleAction.ESCALATE_FOUNDER:
    page_someone(match.description)
```

Or build it in code with `RuleRegistry([Rule(pattern=..., action=..., retry_allowed=..., description=...)])`.

## How it works

```mermaid
flowchart TD
    err["reason_code + ' ' + details"] --> loop[rules in declaration order]
    loop --> m{"regex matches? (case-insensitive)"}
    m -- no, next rule --> loop
    m -- yes --> hit["RuleMatch(action, retry_allowed, description)"]
    loop -- none matched --> none["None → caller default"]
```

Patterns are compiled once at construction. Order is the priority: put specific rules before broad ones.

## API

| Symbol | Kind | Notes |
|---|---|---|
| `RuleRegistry(rules)` | class | `match(reason_code="", details="") -> RuleMatch \| None`; `RuleRegistry.from_yaml(path)` |
| `Rule` | frozen dataclass | `pattern`, `action`, `retry_allowed`, `description` |
| `RuleMatch` | frozen dataclass | `action`, `retry_allowed`, `description` of the rule that fired |
| `RuleAction` | `str` enum | `ESCALATE_FOUNDER`, `ESCALATE_MANAGER`, `ESCALATE_MONITOR`, `DLQ` — three escalation tiers and a dead-letter; map them to whatever your system calls those tiers |

## Errors

| Situation | Raised by `from_yaml` |
|---|---|
| file missing | `FileNotFoundError` |
| malformed YAML | `yaml.YAMLError` |
| empty or non-mapping top level | `ValueError` |
| rule missing a field | `KeyError` |
| unknown `action` | `ValueError` |

## Development

```bash
pixi install
pixi run test        # pytest, coverage gate
pixi run lint        # ruff
pixi run typecheck   # pyright
```

## License

MIT. See [LICENSE](LICENSE).
