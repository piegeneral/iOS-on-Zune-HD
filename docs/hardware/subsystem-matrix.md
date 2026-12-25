# Hardware subsystem matrix

This matrix separates known platform facts from implementation work. A documented hardware feature does not mean this project has a working driver for it.

| Subsystem | Current evidence | Work still required |
|---|---|---|
| SoC | Tegra APX 2600 / AP16 family | Verify exact revision and board integration |
| CPU | ARM11 application core | Exact ARM architecture level, ABI, exception modes, cache/TLB behavior |
| GPU | GeForce ULP | Display pipeline, memory carveouts, safe initialization model |
| AVP | Separate audio/video coprocessor | Interfaces, firmware dependency boundaries, audio routing |
| RAM | 128 MiB reported/documented | Physical map, reservations, boot-time layout |
| Display | 480 x 272 capacitive OLED | Panel interface, timing, orientation, framebuffer ownership |
| Storage | Managed NAND presented as eMMC | Read-only layout parser and partition metadata model |
| OS | Windows CE 6.0, firmware 4.5 baseline | Process/driver boundary documentation |
| Wi-Fi | 802.11 b/g | Chip identification, firmware dependency and interface audit |
| Input | Capacitive touchscreen | Controller, event path, calibration, button mapping |
| Interrupts | Not established | Identify controller and verified interrupt map |
| Timers/clocks | Not established | Identify timer blocks and clock tree from evidence |
| Power | Not established | PMIC, battery telemetry, charging and safe power sequencing |

## Rules

- Do not turn a CE virtual address into a physical MMIO address.
- Do not invent register offsets, interrupt numbers, or clock rates.
- Every new board fact belongs in `platform/zune-hd/board.json` with source and status.
- Driver status remains “not implemented” until there is code and a test.
- Hardware experiments are blocked until a documented recovery path exists.

## Source references

- [Project Lyra platform overview](https://wiki.zune.moe/device/zune-hd/platform/)
- [Project Lyra device reference](https://wiki.zune.moe/device/)
- [Project Lyra storage overview](https://wiki.zune.moe/device/zune-hd/storage/overview/)
- [Project Lyra storage internals](https://wiki.zune.moe/device/zune-hd/storage/internals/)
