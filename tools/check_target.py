#!/usr/bin/env python3
"""Validate the repository's target metadata; this does not build or boot anything."""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TARGET_FILE = ROOT / "tools" / "target.json"


def load_target() -> dict:
    with TARGET_FILE.open("r", encoding="utf-8") as stream:
        return json.load(stream)


def validate_target(target: dict) -> list[str]:
    errors: list[str] = []
    if target.get("project") != "iOS-on-Zune-HD":
        errors.append("unexpected project name")

    software = target.get("software_target", {})
    if software.get("name") != "iPhone OS 3.1.3":
        errors.append("unexpected software target")

    hardware = target.get("hardware_target", {})
    if hardware.get("name") != "Microsoft Zune HD":
        errors.append("unexpected hardware target")

    display = hardware.get("display", {})
    if display.get("width") != 480 or display.get("height") != 272:
        errors.append("unexpected display dimensions")

    if hardware.get("ram_mib") != 128:
        errors.append("unexpected RAM profile")

    # This repository is intentionally a research scaffold at this stage.
    state = target.get("project_state", {})
    for key in ("bootable", "physical_hardware_tested", "kernel_implemented", "drivers_implemented"):
        if state.get(key) is not False:
            errors.append(f"{key} must remain false until verified")

    return errors


def main() -> int:
    target = load_target()
    errors = validate_target(target)
    if errors:
        for error in errors:
            print(f"ERROR: {error}")
        return 1

    hardware = target["hardware_target"]
    print("Target metadata: PASS")
    print(f"Device: {hardware['name']}")
    print(f"Reported RAM: {hardware['ram_mib']} MiB")
    print(f"Display: {hardware['display']['width']}x{hardware['display']['height']}")
    print("Build status: research scaffold only; no kernel or firmware generated")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
