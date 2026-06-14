"""Unit tests for RuleRegistry."""

import pytest
import yaml
from pathlib import Path

from aethon_rule_registry import RuleAction, RuleMatch, RuleRegistry
from aethon_rule_registry.models import Rule

RULES_YML = Path(__file__).parent.parent.parent / "rules.yml"

# ---------------------------------------------------------------------------
# Fixtures
# ---------------------------------------------------------------------------

@pytest.fixture()
def registry() -> RuleRegistry:
    return RuleRegistry.from_yaml(RULES_YML)


@pytest.fixture()
def two_rule_registry() -> RuleRegistry:
    """Registry with two overlapping patterns — first-match-wins test."""
    rules = [
        Rule(
            pattern="conflict",
            action=RuleAction.ESCALATE_MANAGER,
            retry_allowed=False,
            description="First rule — should win",
        ),
        Rule(
            pattern="conflict",
            action=RuleAction.DLQ,
            retry_allowed=True,
            description="Second rule — should lose",
        ),
    ]
    return RuleRegistry(rules)


# ---------------------------------------------------------------------------
# AC-1: Match by reason_code
# ---------------------------------------------------------------------------

def test_match_by_reason_code(registry: RuleRegistry) -> None:
    """reason_code containing 'merge_conflict' matches the merge.conflict rule."""
    result = registry.match(reason_code="merge_conflict")
    assert result is not None
    assert result.action == RuleAction.ESCALATE_MANAGER


# ---------------------------------------------------------------------------
# AC-2: Match by details
# ---------------------------------------------------------------------------

def test_match_by_details(registry: RuleRegistry) -> None:
    """details containing credit balance text matches ESCALATE_FOUNDER rule."""
    result = registry.match(details="Credit balance is too low")
    assert result is not None
    assert result.action == RuleAction.ESCALATE_FOUNDER


# ---------------------------------------------------------------------------
# AC-3: No match returns None
# ---------------------------------------------------------------------------

def test_no_specific_match_falls_through_to_catch_all(registry: RuleRegistry) -> None:
    """Unrecognised error falls through to catch-all ESCALATE_MONITOR (DEV-164)."""
    result = registry.match(reason_code="totally_unrelated", details="nothing here")
    assert result is not None
    assert result.action == RuleAction.ESCALATE_MONITOR


# ---------------------------------------------------------------------------
# AC-4: First-match-wins
# ---------------------------------------------------------------------------

def test_first_match_wins(two_rule_registry: RuleRegistry) -> None:
    result = two_rule_registry.match(reason_code="conflict")
    assert result is not None
    assert result.description == "First rule — should win"
    assert result.action == RuleAction.ESCALATE_MANAGER


# ---------------------------------------------------------------------------
# AC-5: Case-insensitive
# ---------------------------------------------------------------------------

def test_case_insensitive(registry: RuleRegistry) -> None:
    result = registry.match(reason_code="MERGE_CONFLICT")
    assert result is not None
    assert result.action == RuleAction.ESCALATE_MANAGER


# ---------------------------------------------------------------------------
# AC-6: RuleMatch fields are correct
# ---------------------------------------------------------------------------

def test_rule_match_fields(registry: RuleRegistry) -> None:
    result = registry.match(reason_code="schema_invalid")
    assert result is not None
    assert isinstance(result, RuleMatch)
    assert result.action == RuleAction.DLQ
    assert result.retry_allowed is True
    assert "DLQ" in result.description or "schema" in result.description.lower()


# ---------------------------------------------------------------------------
# AC-7: from_yaml raises FileNotFoundError on missing file
# ---------------------------------------------------------------------------

def test_from_yaml_missing_file() -> None:
    with pytest.raises(FileNotFoundError):
        RuleRegistry.from_yaml("/nonexistent/path/rules.yml")


# ---------------------------------------------------------------------------
# AC-8: from_yaml loads real rules.yml without error
# ---------------------------------------------------------------------------

def test_from_yaml_loads_real_rules_yml() -> None:
    reg = RuleRegistry.from_yaml(RULES_YML)
    # Should load 6 rules without error
    assert reg is not None
    # Smoke-check: at least one rule matches a known pattern
    result = reg.match(reason_code="unknown_event_type")
    assert result is not None
    assert result.action == RuleAction.DLQ


def test_malformed_verdict_rule_routes_to_dlq(registry: RuleRegistry) -> None:
    """malformed_verdict reason_code routes to DLQ with retry_allowed=True (AC-8)."""
    result = registry.match(reason_code="malformed_verdict")
    assert result is not None
    assert result.action == RuleAction.DLQ
    assert result.retry_allowed is True


# ---------------------------------------------------------------------------
# DEV-164: ESCALATE_MONITOR catch-all
# ---------------------------------------------------------------------------


def test_escalate_monitor_is_valid_rule_action() -> None:
    """ESCALATE_MONITOR is a valid RuleAction enum value (DEV-164 AC-1)."""
    assert RuleAction.ESCALATE_MONITOR == "ESCALATE_MONITOR"


def test_unknown_error_routes_to_escalate_monitor(registry: RuleRegistry) -> None:
    """Unrecognised error text matches the catch-all ESCALATE_MONITOR rule (DEV-164 AC-1)."""
    result = registry.match(reason_code="completely_unknown_error_xyz", details="some gibberish")
    assert result is not None
    assert result.action == RuleAction.ESCALATE_MONITOR


def test_known_pattern_still_wins_over_catch_all(registry: RuleRegistry) -> None:
    """Specific rules fire before the catch-all — first-match-wins integrity (DEV-164 AC-1)."""
    result = registry.match(reason_code="merge_conflict")
    assert result is not None
    assert result.action == RuleAction.ESCALATE_MANAGER  # not ESCALATE_MONITOR


# ---------------------------------------------------------------------------
# Error-path tests for from_yaml() (HANDOFF-09 R5-02)
# ---------------------------------------------------------------------------


def test_from_yaml_malformed_yaml(tmp_path: Path) -> None:
    """Malformed YAML content raises yaml.YAMLError."""
    bad_file = tmp_path / "bad.yml"
    bad_file.write_text("rules:\n  - pattern: [\n  unmatched bracket")
    with pytest.raises(yaml.YAMLError):
        RuleRegistry.from_yaml(bad_file)


def test_from_yaml_missing_required_field(tmp_path: Path) -> None:
    """Rule entry missing 'pattern' key raises KeyError."""
    bad_file = tmp_path / "missing_field.yml"
    bad_file.write_text(
        "rules:\n"
        "  - action: DLQ\n"
        "    retry_allowed: false\n"
        "    description: missing pattern field\n"
    )
    with pytest.raises(KeyError):
        RuleRegistry.from_yaml(bad_file)


def test_from_yaml_invalid_action(tmp_path: Path) -> None:
    """Rule entry with invalid action value raises ValueError."""
    bad_file = tmp_path / "bad_action.yml"
    bad_file.write_text(
        "rules:\n"
        "  - pattern: '.*'\n"
        "    action: NONEXISTENT\n"
        "    retry_allowed: false\n"
        "    description: invalid action\n"
    )
    with pytest.raises(ValueError):
        RuleRegistry.from_yaml(bad_file)


# ---------------------------------------------------------------------------
# GAP-04: Empty / null / non-dict YAML input
# ---------------------------------------------------------------------------


def test_from_yaml_empty_file(tmp_path: Path) -> None:
    """Empty YAML file (safe_load returns None) raises ValueError."""
    empty_file = tmp_path / "empty.yml"
    empty_file.write_text("")
    with pytest.raises(ValueError, match="Expected YAML mapping"):
        RuleRegistry.from_yaml(empty_file)


def test_from_yaml_null_content(tmp_path: Path) -> None:
    """YAML file containing only 'null' raises ValueError."""
    null_file = tmp_path / "null.yml"
    null_file.write_text("null\n")
    with pytest.raises(ValueError, match="Expected YAML mapping"):
        RuleRegistry.from_yaml(null_file)


def test_from_yaml_non_dict_content(tmp_path: Path) -> None:
    """YAML file with a top-level list raises ValueError."""
    list_file = tmp_path / "list.yml"
    list_file.write_text("- item1\n- item2\n")
    with pytest.raises(ValueError, match="Expected YAML mapping"):
        RuleRegistry.from_yaml(list_file)


# ---------------------------------------------------------------------------
# GAP-06: match() returns None without catch-all
# ---------------------------------------------------------------------------


def test_match_returns_none_without_catch_all() -> None:
    """Registry with only specific patterns returns None for non-matching input."""
    rules = [
        Rule(
            pattern="merge.conflict",
            action=RuleAction.ESCALATE_MANAGER,
            retry_allowed=False,
            description="Merge conflict only",
        ),
        Rule(
            pattern="credit.balance",
            action=RuleAction.ESCALATE_FOUNDER,
            retry_allowed=False,
            description="Credit balance only",
        ),
    ]
    reg = RuleRegistry(rules)
    result = reg.match(reason_code="totally_unrelated", details="nothing matches")
    assert result is None


# ---------------------------------------------------------------------------
# GAP-05: PEP 561 py.typed marker
# ---------------------------------------------------------------------------


def test_py_typed_marker_exists() -> None:
    """py.typed marker file exists in the package directory (PEP 561)."""
    import aethon_rule_registry

    pkg_dir = Path(aethon_rule_registry.__file__).parent
    assert (pkg_dir / "py.typed").exists()
