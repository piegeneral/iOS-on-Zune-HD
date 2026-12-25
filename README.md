# iOS-on-Zune-HD

**An experimental research project investigating whether legacy Apple iPhone OS can be adapted to the Microsoft Zune HD.**

> **Status: research scaffold only.** This repository does not contain a bootable image, a working iOS kernel, Zune hardware drivers, or a verified device boot. No physical Zune HD has been tested by this project yet.

## Project goal

The initial software target is **iPhone OS 3.1.3** (commonly referred to as iOS 3.1.3), investigated as a historical software baseline. The hardware target is the **Microsoft Zune HD**, an ARM-based portable media player running a Windows CE-derived Zune software stack.

The project will proceed in small, testable stages:

1. Document the Zune HD hardware and known software interfaces.
2. Establish an accurate ARM/SoC and memory-map research baseline from public documentation.
3. Audit the availability and licensing of relevant Darwin/XNU source code.
4. Build host-side tools and architecture-independent tests.
5. Design a clearly separated experimental kernel/platform layer.
6. Only consider device-side experiments when a documented, non-destructive development path is established.

## Important feasibility notes

- The Zune HD uses an older 32-bit ARM platform and has very limited memory by modern operating-system standards.
- Public Apple source releases are not a complete source tree for the proprietary iPhone OS 3.1.3 distribution. A public XNU checkout must not be represented as the exact original iPhone OS kernel source.
- The Zune HD platform has documented boot-chain and security constraints. This project will document them, not assume they can be bypassed.
- **iOS 12 is not a realistic follow-on target for the Zune HD.** Its supported hardware generation is substantially newer; it is tracked only as a compatibility comparison, not as a planned Zune build.

## Repository layout

- `docs/` — hardware research, software baseline, feasibility, and engineering notes.
- `platform/zune-hd/` — target-specific platform notes and future interfaces.
- `boot/` — boot architecture research; no bootloader modification is provided.
- `kernel/` — kernel-port design notes and source-baseline audit.
- `drivers/` — planned driver inventory and interface documentation.
- `tools/` — safe host-side metadata and consistency checks.
- `tests/` — automated host-side tests.
- `.github/workflows/` — continuous integration for host-side checks.

## Quick start

Requires Python 3.10 or newer. No Zune hardware or firmware files are required for the current checks.

```sh
python3 tools/check_target.py
python3 -m unittest discover -s tests -v
```

These commands validate project metadata only. They do **not** compile a kernel, create firmware, or test a physical device.

## Research references

- [Project Lyra — Zune HD platform](https://wiki.zune.moe/device/zune-hd/platform/)
- [Project Lyra — Zune device documentation](https://wiki.zune.moe/device/)
- [OpenZDK quick-start kit](https://github.com/ZuneRedux/openZDK-quick-start-kit)
- [Apple XNU source releases](https://github.com/apple-oss-distributions/xnu)
- [Winocm — Porting the XNU kernel to ARM](https://winocm.com/xnu/projects/2013/07/16/porting_xnu_to_arm/index.html)

All third-party materials remain subject to their respective licenses. This project is an independent research effort and is not affiliated with Apple or Microsoft.

## Development principles

- Prefer verifiable documentation and reproducible host-side tests over speculative patches.
- Keep target-specific assumptions explicit and cite their sources.
- Never label a feature as working without a test that demonstrates it.
- Do not publish proprietary firmware, keys, credentials, or copyrighted Apple system images.
- Keep experiments non-destructive unless a safe, documented test procedure exists.

## Current milestone

**Milestone 0 — repository and research baseline.** The first milestone is complete only when the target metadata, source-availability audit, and host-side checks are in place. Device boot is a separate, much later milestone.
