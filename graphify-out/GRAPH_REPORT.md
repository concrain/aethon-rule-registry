# Graph Report - rule-registry  (2026-06-15)

## Corpus Check
- 9 files · ~1,949 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 96 nodes · 127 edges · 26 communities (10 shown, 16 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 7 edges (avg confidence: 0.67)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `dd7893f9`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- [[_COMMUNITY_Community 0|Community 0]]
- [[_COMMUNITY_Community 1|Community 1]]
- [[_COMMUNITY_Community 2|Community 2]]
- [[_COMMUNITY_Community 3|Community 3]]
- [[_COMMUNITY_Community 4|Community 4]]
- [[_COMMUNITY_Community 5|Community 5]]
- [[_COMMUNITY_Community 6|Community 6]]
- [[_COMMUNITY_Community 7|Community 7]]
- [[_COMMUNITY_Community 8|Community 8]]
- [[_COMMUNITY_Community 9|Community 9]]
- [[_COMMUNITY_Community 10|Community 10]]
- [[_COMMUNITY_Community 11|Community 11]]
- [[_COMMUNITY_Community 12|Community 12]]
- [[_COMMUNITY_Community 13|Community 13]]
- [[_COMMUNITY_Community 14|Community 14]]
- [[_COMMUNITY_Community 15|Community 15]]
- [[_COMMUNITY_Community 16|Community 16]]
- [[_COMMUNITY_Community 17|Community 17]]
- [[_COMMUNITY_Community 18|Community 18]]
- [[_COMMUNITY_Community 19|Community 19]]
- [[_COMMUNITY_Community 22|Community 22]]
- [[_COMMUNITY_Community 25|Community 25]]

## God Nodes (most connected - your core abstractions)
1. `RuleRegistry` - 10 edges
2. `aethon-rule-registry` - 8 edges
3. `RuleAction` - 7 edges
4. `Rule` - 7 edges
5. `Changelog` - 6 edges
6. `two_rule_registry()` - 5 edges
7. `test_match_returns_none_without_catch_all()` - 5 edges
8. `RuleMatch` - 5 edges
9. `from_yaml()` - 4 edges
10. `test_match_by_reason_code()` - 3 edges

## Surprising Connections (you probably didn't know these)
- `RuleRegistry` --uses--> `RuleAction`  [INFERRED]
  /Users/concrain/aethon/infra/api/rule-registry/src/aethon_rule_registry/registry.py → /Users/concrain/aethon/infra/api/rule-registry/src/aethon_rule_registry/models.py
- `two_rule_registry()` --calls--> `Rule`  [INFERRED]
  /Users/concrain/aethon/infra/api/rule-registry/tests/unit/test_registry.py → /Users/concrain/aethon/infra/api/rule-registry/src/aethon_rule_registry/models.py
- `two_rule_registry()` --calls--> `RuleRegistry`  [INFERRED]
  /Users/concrain/aethon/infra/api/rule-registry/tests/unit/test_registry.py → /Users/concrain/aethon/infra/api/rule-registry/src/aethon_rule_registry/registry.py
- `test_match_returns_none_without_catch_all()` --calls--> `Rule`  [INFERRED]
  /Users/concrain/aethon/infra/api/rule-registry/tests/unit/test_registry.py → /Users/concrain/aethon/infra/api/rule-registry/src/aethon_rule_registry/models.py
- `test_match_returns_none_without_catch_all()` --calls--> `RuleRegistry`  [INFERRED]
  /Users/concrain/aethon/infra/api/rule-registry/tests/unit/test_registry.py → /Users/concrain/aethon/infra/api/rule-registry/src/aethon_rule_registry/registry.py

## Communities (26 total, 16 thin omitted)

### Community 0 - "Community 0"
Cohesion: 0.18
Nodes (12): A single escalation rule: regex pattern mapped to an action.      Attributes:, Result returned by ``RuleRegistry.match()`` when a rule fires.      Attributes:, Rule, RuleMatch, Return first matching RuleMatch, or None if no rule matches.          Matches ag, Return first matching RuleMatch, or None if no rule matches.          Matches ag, First-match-wins escalation rule registry.      Rules are evaluated in declarati, RuleRegistry (+4 more)

### Community 1 - "Community 1"
Cohesion: 0.26
Nodes (7): aethon-rule-registry — declarative escalation rule registry., Data models for the rule registry., Actions the orchestrator can take when a rule matches an error.      Members:, RuleAction, from_yaml(), Enum, str

### Community 2 - "Community 2"
Cohesion: 0.17
Nodes (10): [0.1.0] - 2026-05-09, [0.1.1] - 2026-05-09, [0.2.0] - 2026-05-10, [0.3.0] - 2026-05-10, Added, Added, Added, Added (+2 more)

### Community 3 - "Community 3"
Cohesion: 0.18
Nodes (9): aethon-rule-registry, code:python (from pathlib import Path), code:mermaid (flowchart TD), Configuration, Error handling, How do I use it?, How does it work?, References (+1 more)

### Community 4 - "Community 4"
Cohesion: 0.33
Nodes (5): Specific rules fire before the catch-all — first-match-wins integrity (DEV-164 A, registry(), test_case_insensitive(), test_from_yaml_missing_file(), test_known_pattern_still_wins_over_catch_all()

### Community 5 - "Community 5"
Cohesion: 0.4
Nodes (4): Unit tests for RuleRegistry., test_first_match_wins(), test_from_yaml_loads_real_rules_yml(), test_rule_match_fields()

## Knowledge Gaps
- **35 isolated node(s):** `Registry with two overlapping patterns — first-match-wins test.`, `reason_code containing 'merge_conflict' matches the merge.conflict rule.`, `details containing credit balance text matches ESCALATE_FOUNDER rule.`, `Unrecognised error falls through to catch-all ESCALATE_MONITOR (DEV-164).`, `malformed_verdict reason_code routes to DLQ with retry_allowed=True (AC-8).` (+30 more)
  These have ≤1 connection - possible missing edges or undocumented components.
- **16 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `RuleRegistry` connect `Community 0` to `Community 1`?**
  _High betweenness centrality (0.146) - this node is a cross-community bridge._
- **Why does `two_rule_registry()` connect `Community 0` to `Community 4`, `Community 5`?**
  _High betweenness centrality (0.109) - this node is a cross-community bridge._
- **Why does `test_match_returns_none_without_catch_all()` connect `Community 0` to `Community 4`, `Community 5`?**
  _High betweenness centrality (0.109) - this node is a cross-community bridge._
- **Are the 5 inferred relationships involving `RuleRegistry` (e.g. with `two_rule_registry()` and `test_match_returns_none_without_catch_all()`) actually correct?**
  _`RuleRegistry` has 5 INFERRED edges - model-reasoned connections that need verification._
- **Are the 3 inferred relationships involving `Rule` (e.g. with `two_rule_registry()` and `test_match_returns_none_without_catch_all()`) actually correct?**
  _`Rule` has 3 INFERRED edges - model-reasoned connections that need verification._
- **What connects `Registry with two overlapping patterns — first-match-wins test.`, `reason_code containing 'merge_conflict' matches the merge.conflict rule.`, `details containing credit balance text matches ESCALATE_FOUNDER rule.` to the rest of the system?**
  _35 weakly-connected nodes found - possible documentation gaps or missing edges._