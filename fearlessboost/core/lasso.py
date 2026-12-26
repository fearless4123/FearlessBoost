"""Rules of one program inside Process Lasso's configuration.

Format: https://bitsum.com/apps/process-lasso/docs/reference/ini-config/
Only the entry of the named program is read or written. Every other rule stays byte for byte.
"""

from __future__ import annotations

import re
from dataclasses import dataclass

from .model import State, Step

COMMA = re.compile(r"(?<!\\),")


def _find(text: str, key: str):
    """The first line of a key decides, whichever group it is in."""
    return re.search(rf"(?im)^[ \t]*{re.escape(key)}[ \t]*=[ \t]*(?P<value>[^\r\n]*?)[ \t]*$", text.replace("\r", " "))


def _entries(raw: str, fields: int, key: str) -> list[list[str]]:
    """Split a rule list. ``fields`` is 1 for 'match;value' and otherwise the commas-separated length."""
    parts = COMMA.split(raw) if raw else []
    if fields == 1:
        return [part.split(";", 1) for part in parts]
    if len(parts) % fields:
        raise ValueError(f"Process Lasso rule list cannot be read: {key}")
    return [parts[i:i + fields] for i in range(0, len(parts), fields)]


def get_rule(text: str, key: str, program: str, fields: int) -> str | None:
    line = _find(text, key)
    if not line:
        return None
    if not fields:
        return line["value"] or None
    for match, *rest in _entries(line["value"], fields, key):
        if match.strip().lower() == program:
            return (";" if fields == 1 else ",").join(rest)
    return None


def set_rule(text: str, key: str, program: str, fields: int, value: str | None) -> str:
    """Return the text with this one rule set, or removed when ``value`` is None."""
    line = _find(text, key)
    if not fields:
        raw = value or ""
    else:
        entries = _entries(line["value"] if line else "", fields, key)
        at = next((i for i, entry in enumerate(entries) if entry[0].strip().lower() == program), None)
        new = [] if value is None else [[program, value]]
        if at is None:
            entries = new + entries  # before wildcard rules that could match first
        else:
            entries[at:at + 1] = new
        raw = ",".join((";" if fields == 1 else ",").join(entry) for entry in entries)
    if line:
        return text[:line.start("value")] + raw + text[line.end("value"):]
    ending = "" if not text or text.endswith("\n") else "\r\n"
    return f"{text}{ending}{key}={raw}\r\n"


@dataclass(frozen=True)
class LassoRuleStep(Step):
    key_name: str
    program: str  # lower case; empty for a plain setting
    fields: int  # 0 plain value, 1 'match;value', 2 or 3 comma-separated
    value: str

    kind = "process_lasso"

    @property
    def desired(self) -> State:
        return {"rule": self.value}

    @property
    def target(self) -> dict:
        return {"key": self.key_name, "program": self.program}

    def read(self, system) -> State:
        return {"rule": get_rule(system.lasso_config(), self.key_name, self.program, self.fields)}

    def write(self, system, state: State) -> None:
        system.lasso_save(set_rule(system.lasso_config(), self.key_name, self.program, self.fields, state["rule"]))

    def same(self, left: State, right: State) -> bool:
        return (left["rule"] or "").lower() == (right["rule"] or "").lower()

    def label(self) -> str:
        return f"Process Lasso : {self.key_name}" + (f" : {self.program}" if self.program else "")

    def show(self, state: State) -> str:
        return state["rule"] or "not set"
