"""Tests for Planta device info."""

from __future__ import annotations

from collections.abc import Callable
from typing import Any

import pytest

from custom_components.planta.const import DOMAIN
from homeassistant.core import HomeAssistant
from homeassistant.helpers import device_registry as dr


@pytest.mark.parametrize(
    ("scientific", "variety", "model"),
    [
        ("Monstera deliciosa", None, "Monstera deliciosa"),
        (
            "Monstera deliciosa",
            "Thai Constellation",
            "Monstera deliciosa 'Thai Constellation'",
        ),
        (None, None, None),
        (None, "Thai Constellation", "'Thai Constellation'"),
        ("", "", None),
        (42, [], None),
        ("  Monstera deliciosa  ", "   ", "Monstera deliciosa"),
    ],
)
async def test_device_model(
    hass: HomeAssistant,
    device_registry: dr.DeviceRegistry,
    plants: list[dict[str, Any]],
    setup_integration: Callable[[], Any],
    scientific: Any,
    variety: Any,
    model: str | None,
) -> None:
    """Build the device model from valid scientific and variety names."""
    plants[0]["names"]["scientific"] = scientific
    plants[0]["names"]["variety"] = variety
    await setup_integration()

    [device] = device_registry.async_get_devices(identifiers={(DOMAIN, "plant1")})
    assert device.model == model
