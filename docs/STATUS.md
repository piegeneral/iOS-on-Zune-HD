# Project status

**Overall phase:** 0 — research baseline  
**Bootable:** No  
**Physical hardware tested:** No  
**Kernel build:** Not implemented  
**Drivers:** Not implemented

## Completed in this repository

- [x] Select Microsoft Zune HD as the initial hardware research target.
- [x] Select iPhone OS 3.1.3 as the historical software baseline.
- [x] Record initial hardware and feasibility constraints.
- [x] Add host-side target metadata validation and unit tests.
- [x] Add continuous integration for host-side checks.

## Not completed

- [ ] Verify all hardware details against primary or specialist documentation.
- [ ] Produce a complete per-component source and licensing audit.
- [ ] Establish a documented, non-destructive execution path on real hardware.
- [ ] Implement or build any kernel component.
- [ ] Implement display, input, storage, audio, or power drivers.
- [ ] Boot any experimental code on a Zune HD.

A passing CI run means only that the repository's host-side checks pass. It is not evidence of iOS compatibility or device boot.
