"""Switch platform (IR LEDs) for Local S02000 Camera."""

from __future__ import annotations

from typing import Any

from homeassistant.components.switch import SwitchEntity
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant
from homeassistant.helpers.entity_platform import AddEntitiesCallback
from homeassistant.helpers.update_coordinator import CoordinatorEntity

from .const import DOMAIN
from .coordinator import S02000CameraCoordinator


async def async_setup_entry(
    hass: HomeAssistant,
    entry: ConfigEntry,
    async_add_entities: AddEntitiesCallback,
) -> None:
    coordinator: S02000CameraCoordinator = hass.data[DOMAIN][entry.entry_id]
    async_add_entities([S02000IrLedSwitch(coordinator)])


class S02000IrLedSwitch(CoordinatorEntity[S02000CameraCoordinator], SwitchEntity):
    """Enable/disable camera IR illumination LEDs (GPIO 68)."""

    _attr_has_entity_name = True
    _attr_name = "IR LEDs"

    def __init__(self, coordinator: S02000CameraCoordinator) -> None:
        super().__init__(coordinator)
        self._attr_unique_id = f"{coordinator.entry.entry_id}_ir_led"
        self._attr_device_info = coordinator.device_info

    @property
    def is_on(self) -> bool:
        return bool((self.coordinator.data or {}).get("ir_led", True))

    @property
    def icon(self) -> str:
        return "mdi:led-on" if self.is_on else "mdi:led-off"

    async def async_turn_on(self, **kwargs: Any) -> None:
        await self.coordinator.async_set_ir_led(True)

    async def async_turn_off(self, **kwargs: Any) -> None:
        await self.coordinator.async_set_ir_led(False)
