# Changelog

All notable changes to aethon-rule-registry are documented here.
Format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).
Versioning follows [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.3.0] - 2026-05-10

### Added
- [DEV-187] `cancelled` rule: routes to ESCALATE_MANAGER (close-and-refile or abandon)

## [0.2.0] - 2026-05-10

### Added
- [DEV-164] `ESCALATE_MONITOR` enum value for haiku pre-triage of unknown errors
- [DEV-164] Catch-all `.*` rule at end of registry routes unrecognised errors to MONITOR

## [0.1.1] - 2026-05-09

### Added
- [DEV-175] `malformed_verdict` built-in DLQ rule with retry_allowed=true

### Fixed
- [DEV-175] Stale comment referencing 5 rules updated to 6

## [0.1.0] - 2026-05-09

### Added
- [DEV-154] Initial release: declarative escalation rule registry (ARCH-43-C)
- `RuleRegistry` class with `from_yaml()` loader and `match()` first-match-wins evaluator
- `Rule`, `RuleAction`, `RuleMatch` data models
- Built-in rules: credit_balance (ESCALATE_FOUNDER), merge_conflict (ESCALATE_MANAGER),
  python_version_mismatch (ESCALATE_MANAGER), unknown_event_type (DLQ),
  schema_invalid (DLQ)
- Case-insensitive regex matching against `reason_code + details`
- `rules.yml` declarative configuration file
