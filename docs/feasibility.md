# Feasibility assessment

## Initial assessment

Porting iPhone OS 3.1.3 to the Zune HD is a highly speculative research project. The two platforms differ in board support, boot flow, peripheral integration, memory layout, and software distribution.

A kernel that merely compiles for a compatible ARM instruction set would still not be a Zune HD port. It would need a working platform layer, memory and interrupt setup, timer support, storage, display, input, audio, and a viable way to load and execute it.

## Major blockers

1. **Boot and trust chain:** the device's documented boot process and security restrictions must be understood. No undocumented bypass is assumed.
2. **Kernel source baseline:** public XNU source is not the exact complete iPhone OS 3.1.3 tree.
3. **Board support:** XNU expects platform-specific initialization and drivers that do not exist for this Zune target.
4. **Memory constraints:** the device's reported 128 MiB RAM imposes severe limits on a full OS environment.
5. **Userland:** the proprietary iPhone OS frameworks, services, and applications are not supplied by public XNU source.
6. **Testing and recovery:** no physical Zune HD is currently available for this project, so hardware claims cannot yet be validated.

## What can be done now

- Maintain a sourced hardware inventory.
- Audit source availability and licenses.
- Build host-side parsers, validators, and test fixtures.
- Define abstract interfaces for memory, interrupts, timers, display, input, and storage.
- Create emulator-independent unit tests for those abstractions.
- Keep a clear boundary between verified facts, hypotheses, and unknowns.

## iOS 12 comparison

iOS 12 is not a practical upgrade target for this hardware. It targets substantially newer 64-bit Apple devices and a much newer platform environment. The Zune HD is an older 32-bit ARM11-class device with very limited RAM. This repository records iOS 12 only as a comparison point; it is not part of the Zune HD implementation plan.

## Exit criteria for any hardware experiment

Do not proceed to a device-side experiment until the exact target hardware, documented execution mechanism, recovery path, and test objective are reviewed and recorded. A successful host-side test is not a device boot test.
