# Graphify — Dependency Graph Report
## `aethon-rule-registry` v0.1.0

Generated: 2026-05-09

---

## Module dependency graph

```mermaid
graph TD
    registry["aethon_rule_registry.registry\nRuleRegistry"] --> models["aethon_rule_registry.models\nRuleAction · Rule · RuleMatch"]
    registry --> re["stdlib: re"]
    registry --> pathlib["stdlib: pathlib"]
    registry --> yaml["pyyaml: yaml"]

    tests["tests/unit/test_registry.py"] --> registry
    tests --> models
```

---

## Summary

| Layer | Module | Responsibility |
|-------|--------|----------------|
| Models | `aethon_rule_registry.models` | `RuleAction` enum, `Rule` frozen dataclass, `RuleMatch` frozen dataclass |
| Registry | `aethon_rule_registry.registry` | Load rules from YAML, compile patterns, match on (reason_code, details) |
| Config | `rules.yml` | Declarative escalation rules (5 built-in) |
| Tests | `tests/unit/test_registry.py` | 8 unit tests — all pass |

## External dependencies

| Package | Version | Purpose |
|---------|---------|---------|
| `pyyaml` | `>=6.0` | YAML parsing for `rules.yml` |
| `re` (stdlib) | — | Compiled regex pattern matching |
| `pathlib` (stdlib) | — | File path resolution in `from_yaml` |

## Circular dependencies

None.

## Key invariants

- `RuleRegistry` is immutable after `__init__`: `_rules` list and `_compiled` patterns are set once and never mutated.
- `match()` iterates patterns in declaration order; first match wins.
- All models are frozen dataclasses — safe to share across threads.
