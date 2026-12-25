#!/usr/bin/env python3
"""Validate the evidence-backed Zune HD board profile; no device access is performed."""

from __future__ import annotations

import json
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
BOARD_FILE = ROOT / "platform" / "zune-hd" / "board.json"
VALID_STATUSES = {"documented", "reported", "unknown", "blocked", "planned"}


def load_board() -> dict:
    with BOARD_FILE.open("r", encoding="utf-8") as stream:
        return json.load(stream)


def validate_board(board: dict) -> list[str]:
    errors: list[str] = []
    if board.get("schema_version") != 1:
        errors.append("schema_version must be 1")
    if board.get("target") != "Microsoft Zune HD (Pavo)":
        errors.append("unexpected board target")

    components = board.get("components")
    if not isinstance(components, dict) or not components:
        return errors + ["components must be a non-empty object"]

    for name, component in components.items():
        if not isinstance(component, dict):
            errors.append(f"{name}: component must be an object")
            continue
        status = component.get("status")
        if status not in VALID_STATUSES:
            errors.append(f"{name}: invalid or missing status")
        source = component.get("source")
        if status == "documented":
            parsed = urlparse(source or "")
            if parsed.scheme != "https" or not parsed.netloc:
                errors.append(f"{name}: documented component requires an HTTPS source")
        if status in {"unknown", "planned"} and component.get("value") is not None:
            errors.append(f"{name}: unknown/planned component must not claim a value")
        if status == "blocked" and not component.get("notes"):
            errors.append(f"{name}: blocked component requires an explanation")

    for required in ("soc", "application_cpu", "ram", "display", "operating_system"):
        if required not in components:
            errors.append(f"missing required component: {required}")
    return errors


def main() -> int:
    errors = validate_board(load_board())
    if errors:
        for error in errors:
            print(f"ERROR: {error}")
        return 1
    components = load_board()["components"]
    counts = {status: sum(c["status"] == status for c in components.values())
              for status in sorted(VALID_STATUSES)}
    print("Board profile: PASS")
    print(f"Components tracked: {len(components)}")
    print("Status counts: " + ", ".join(f"{key}={value}" for key, value in counts.items() if value))
    print("This validates documentation metadata only; it does not probe hardware.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
