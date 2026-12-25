# iOS-on-Zune-HD

**An experimental research project investigating whether legacy Apple iPhone OS can be adapted to the Microsoft Zune HD.**

> **Status: research scaffold only.** This repository does not contain a bootable image, a working iOS kernel, Zune hardware drivers, or a verified device boot. No physical Zune HD has been tested by this project yet.

## Project goal

The initial software target is **iPhone OS 3.1.3**, studied as a historical software baseline. The hardware target is the **Microsoft Zune HD (Pavo)**, based on NVIDIA Tegra APX 2600 / AP16 and Windows CE 6.0 firmware 4.5.

The project is being developed in small, verifiable stages:

1. Maintain a sourced hardware inventory with explicit confidence labels.
2. Validate board metadata automatically so unsupported guesses are caught.
3. Audit source availability and licenses.
4. Build host-side tools and architecture-independent tests.
5. Design a platform layer only after CPU, memory, interrupt, timer, and peripheral assumptions are supported by evidence.
6. Consider device-side experiments only if a documented, non-destructive development and recovery path exists.

## Important feasibility notes

- The Zune HD has an ARM11 application core, a GeForce ULP GPU, and a separate audio/video coprocessor. It has 128 MiB RAM.
- Public Apple source releases are not a complete source tree for the proprietary iPhone OS 3.1.3 distribution. A public XNU checkout must not be represented as the exact original iPhone OS kernel source.
- The Zune HD boot storage includes signed metadata and encrypted bootloader copies. This project does not assume a bootloader bypass or undocumented execution path.
- **iOS 12 is not a realistic follow-on target for the Zune HD.** It is tracked only as a compatibility comparison, not as a planned Zune build.

## Repository layout

- `docs/` — hardware research, feasibility, source audit, and engineering plan.
- `platform/zune-hd/board.json` — machine-readable, evidence-backed board profile.
- `platform/zune-hd/` — target-specific platform notes and future interfaces.
- `boot/` — boot architecture research; no bootloader modification is provided.
- `kernel/` — kernel-port design notes and source-baseline audit.
- `drivers/` — planned driver inventory and interface documentation.
- `tools/` — host-side metadata and evidence validators.
- `tests/` — automated host-side tests.
- `.github/workflows/` — continuous integration for host-side checks.

## Quick start

Requires Python 3.10 or newer. No Zune hardware or firmware files are required.

```sh
python3 tools/check_target.py
python3 tools/validate_board.py
python3 -m unittest discover -s tests -v
```

These commands validate repository metadata and tests only. They do **not** compile a kernel, create firmware, access a Zune, or prove device compatibility.

## Research references

- [Project Lyra — Zune HD platform](https://wiki.zune.moe/device/zune-hd/platform/)
- [Project Lyra — Zune device documentation](https://wiki.zune.moe/device/)
- [Project Lyra — storage overview](https://wiki.zune.moe/device/zune-hd/storage/overview/)
- [Project Lyra — storage internals](https://wiki.zune.moe/device/zune-hd/storage/internals/)
- [OpenZDK quick-start kit](https://github.com/ZuneRedux/openZDK-quick-start-kit)
- [Apple XNU source releases](https://github.com/apple-oss-distributions/xnu)
- [Winocm — Porting the XNU kernel to ARM](https://winocm.com/xnu/projects/2013/07/16/porting_xnu_to_arm/index.html)

Third-party materials remain subject to their respective licenses. This project is independent and is not affiliated with Apple or Microsoft.

## Development principles

- Prefer reproducible tests and documented facts over speculative patches.
- Every board fact must include its source and confidence status.
- Do not turn virtual addresses into physical addresses without evidence.
- Do not invent register offsets, interrupt numbers, or memory regions.
- Do not publish proprietary firmware, keys, credentials, or copyrighted system images.
- Never label a feature as working without a test that demonstrates it.

## Current milestone

**Milestone 0 — research baseline and validation tooling.** The board profile is machine-readable and checked in CI. Kernel, drivers, and device boot remain unimplemented.
