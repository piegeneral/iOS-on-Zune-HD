# Microsoft Zune HD hardware research

## Initial target profile

| Item | Working research value | Confidence / note |
|---|---|---|
| Device | Microsoft Zune HD | Selected target |
| Platform | NVIDIA Tegra APX 2600 / AP16 family | Confirm exact silicon/revision from specialist documentation |
| CPU | ARM11-class, 32-bit | Instruction-set details must be verified before code generation |
| CPU clock | Commonly reported around 600 MHz | Treat as reported, not a measured value |
| RAM | 128 MiB | Verify memory layout and reserved regions |
| Display | 3.3-inch OLED, 480 × 272 | Panel controller and interface still need research |
| Original software | Zune software stack based on Windows CE 6.0 | Exact build and component versions need confirmation |
| Storage | Internal flash | Layout and partition details require a separate audit |

## Required follow-up research

- Exact SoC part number, stepping, CPU architecture level, and supported ARM/Thumb modes.
- Physical memory map, RAM reservations, and peripheral address ranges.
- Interrupt controller, timers, clock/reset controller, DMA, and GPIO.
- Display controller and panel timing/interface.
- NAND/eMMC/flash controller and documented storage layout.
- Audio codec, headphone path, buttons, touch controller, and battery/power management.
- USB behavior and documented development interfaces.

## Safety and evidence policy

This document is a research checklist, not a hardware modification guide. Do not infer undocumented register addresses or claim a boot path based on guesswork. Any future hardware experiment must have a documented recovery plan and must avoid destructive changes.

## References

- [Project Lyra — Zune HD platform](https://wiki.zune.moe/device/zune-hd/platform/)
- [Project Lyra — device documentation](https://wiki.zune.moe/device/)
- [OpenZDK quick-start kit](https://github.com/ZuneRedux/openZDK-quick-start-kit)
