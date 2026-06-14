# Graph Report - rule-registry  (2026-06-14)

## Corpus Check
- 9 files · ~1,781 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 80 nodes · 84 edges · 22 communities (5 shown, 17 thin omitted)
- Extraction: 92% EXTRACTED · 8% INFERRED · 0% AMBIGUOUS · INFERRED: 7 edges (avg confidence: 0.67)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `124ec14f`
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
- [[_COMMUNITY_Community 21|Community 21]]

## God Nodes (most connected - your core abstractions)
1. `RuleRegistry` - 8 edges
2. `aethon-rule-registry` - 7 edges
3. `RuleAction` - 5 edges
4. `Rule` - 5 edges
5. `Changelog` - 5 edges
6. `two_rule_registry()` - 4 edges
7. `test_match_returns_none_without_catch_all()` - 4 edges
8. `RuleMatch` - 3 edges
9. `from_yaml()` - 3 edges
10. `[0.1.1] - 2026-05-09` - 3 edges

## Surprising Connections (you probably didn't know these)
- `two_rule_registry()` --calls--> `Rule`  [INFERRED]
  tests/unit/test_registry.py → src/aethon_rule_registry/models.py
- `two_rule_registry()` --calls--> `RuleRegistry`  [INFERRED]
  tests/unit/test_registry.py → src/aethon_rule_registry/registry.py
- `test_match_returns_none_without_catch_all()` --calls--> `Rule`  [INFERRED]
  tests/unit/test_registry.py → src/aethon_rule_registry/models.py
- `test_match_returns_none_without_catch_all()` --calls--> `RuleRegistry`  [INFERRED]
  tests/unit/test_registry.py → src/aethon_rule_registry/registry.py
- `RuleRegistry` --uses--> `RuleAction`  [INFERRED]
  src/aethon_rule_registry/registry.py → src/aethon_rule_registry/models.py

## Communities (22 total, 17 thin omitted)

### Community 0 - "Community 0"
Cohesion: 0.18
Nodes (13): aethon-rule-registry — declarative escalation rule registry., Rule, RuleAction, RuleMatch, from_yaml(), Return first matching RuleMatch, or None if no rule matches.          Matches ag, RuleRegistry, Enum (+5 more)

### Community 1 - "Community 1"
Cohesion: 0.18
Nodes (10): [0.1.0] - 2026-05-09, [0.1.1] - 2026-05-09, [0.2.0] - 2026-05-10, [0.3.0] - 2026-05-10, Added, Added, Added, Added (+2 more)

### Community 2 - "Community 2"
Cohesion: 0.2
Nodes (9): aethon-rule-registry, code:python (from pathlib import Path), code:mermaid (flowchart TD), Configuration, Error handling, How do I use it?, How does it work?, References (+1 more)

## Knowledge Gaps
- **32 isolated node(s):** `conftest.py — add src/ to sys.path so tests resolve the package.`, `Unit tests for RuleRegistry.`, `Registry with two overlapping patterns — first-match-wins test.`, `reason_code containing 'merge_conflict' matches the merge.conflict rule.`, `details containing credit balance text matches ESCALATE_FOUNDER rule.` (+27 more)
  These have ≤1 connection - possible missing edges or undocumented components.
- **17 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `two_rule_registry()` connect `Community 0` to `Community 3`?**
  _High betweenness centrality (0.099) - this node is a cross-community bridge._
- **Why does `test_match_returns_none_without_catch_all()` connect `Community 0` to `Community 3`?**
  _High betweenness centrality (0.099) - this node is a cross-community bridge._
- **Are the 5 inferred relationships involving `RuleRegistry` (e.g. with `Rule` and `RuleAction`) actually correct?**
  _`RuleRegistry` has 5 INFERRED edges - model-reasoned connections that need verification._
- **Are the 3 inferred relationships involving `Rule` (e.g. with `RuleRegistry` and `two_rule_registry()`) actually correct?**
  _`Rule` has 3 INFERRED edges - model-reasoned connections that need verification._
- **What connects `conftest.py — add src/ to sys.path so tests resolve the package.`, `Unit tests for RuleRegistry.`, `Registry with two overlapping patterns — first-match-wins test.` to the rest of the system?**
  _32 weakly-connected nodes found - possible documentation gaps or missing edges._