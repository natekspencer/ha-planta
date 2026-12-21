"""Tests for Planta utilities."""

from __future__ import annotations

import pytest

from custom_components.planta.const import PRUNING_TECHNIQUES
from custom_components.planta.util import snakecase

# Generated with stringcase 1.2.0, unique ids depend on these not changing
PRUNING_KEYS = {
    "deadHeadingPinching": "dead_heading_pinching",
    "deadWooding": "dead_wooding",
    "cutBackOneThird": "cut_back_one_third",
    "removeSuckersPinching": "remove_suckers_pinching",
    "removeFlowersPinching": "remove_flowers_pinching",
    "lollipopping": "lollipopping",
    "topping": "topping",
    "thinning": "thinning",
}


def test_pruning_techniques_covered() -> None:
    """Every known pruning technique has an expected key."""
    assert set(PRUNING_KEYS) == set(PRUNING_TECHNIQUES)


@pytest.mark.parametrize(
    ("value", "expected"),
    [
        *PRUNING_KEYS.items(),
        ("custom_schedule", "custom_schedule"),
        ("intervalWarmPeriod", "interval_warm_period"),
        ("intervalColdPeriod", "interval_cold_period"),
        ("", ""),
        ("FooBar", "foo_bar"),
        ("fooBAR", "foo_b_a_r"),
        ("foo-bar.baz qux", "foo_bar_baz_qux"),
        ("foo Bar", "foo__bar"),
    ],
)
def test_snakecase(value: str, expected: str) -> None:
    """Convert strings the same way stringcase did."""
    assert snakecase(value) == expected
