"""The reviewed allowlist. If a change is not described here, FearlessBoost cannot make it."""

from __future__ import annotations

from .core.model import Action, PowerPlanStep, RegistryStep
from . import reviewed, startup

HIGH_PERFORMANCE = "8c5e7fda-e8bf-4a96-9a85-a6e23a8c635c"


def registry(hive: str, path: str, name: str, kind: str, value: object):
    """Steps for one fixed registry value."""
    return lambda system: [RegistryStep(hive, path, name, kind, value)]


def _high_performance(system):
    # Modern Standby devices ship without this plan. Then the action is simply unavailable.
    plans = system.power_plans()
    if HIGH_PERFORMANCE not in plans:
        return []
    return [PowerPlanStep(HIGH_PERFORMANCE, plans[HIGH_PERFORMANCE])]


BASE_ACTIONS = [
    Action(
        id="windows.game_mode",
        title="Turn on Game Mode",
        summary="Lets Windows prioritise the active game and hold back update installs while you play.",
        benefit="Fewer background interruptions. The effect on frame rate varies by system.",
        risk="A few games behave better without it. You can restore the previous setting.",
        category="Windows",
        steps=registry("HKCU", r"Software\Microsoft\GameBar", "AutoGameModeEnabled", "REG_DWORD", 1),
    ),
    Action(
        id="power.high_performance",
        title="Use the High performance power plan",
        summary="Switches the active Windows power plan.",
        benefit="The processor leaves low-power states sooner.",
        risk="Higher power use, heat and fan noise. Shorter battery life on laptops.",
        category="Power",
        steps=_high_performance,
        tier="optional",
        conflicts=("power.gaming_plan",),
    ),
]


ACTIONS = [*BASE_ACTIONS, *reviewed.ACTIONS]


class Catalog:
    def __init__(self, actions: list[Action] = ACTIONS):
        self.actions = list(actions)
        self._by_id = {action.id: action for action in self.actions}
        if len(self._by_id) != len(self.actions):
            raise ValueError("Duplicate action identifier in the catalogue")

    def tier(self, *names: str) -> list[Action]:
        return [action for action in self.actions if action.tier in names]

    def get(self, action_id: str, params: dict | None = None) -> Action | None:
        if action_id == startup.ACTION_ID:
            return startup.action(params or {})
        return self._by_id.get(action_id)
