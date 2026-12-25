# Engineering plan

## Phase 0 — research baseline

- [x] Establish repository structure.
- [x] Record the target profile and feasibility risks.
- [x] Add host-side validation and CI.
- [ ] Verify hardware details against independent technical references.
- [ ] Complete source/license inventory for every contemplated code component.

## Phase 1 — architecture model

- [ ] Define a machine-readable board description with provenance for each value.
- [ ] Document CPU mode, ABI, memory regions, interrupts, and timer requirements.
- [ ] Define platform interfaces without inventing register addresses.
- [ ] Add unit tests for parsers and data validation.

## Phase 2 — host-side prototypes

- [ ] Build a board-description validator.
- [ ] Add binary-format inspection tools that operate on user-provided lawful test fixtures.
- [ ] Add architecture-independent tests for planned kernel interfaces.
- [ ] Keep generated artifacts clearly labeled as host-side experiments.

## Phase 3 — kernel/platform feasibility

- [ ] Audit XNU version history and architecture support.
- [ ] Determine whether the historical kernel architecture can be adapted without relying on unavailable proprietary source.
- [ ] Write a platform design review before implementation.
- [ ] Require a reproducible build and tests before marking any component complete.

## Phase 4 — hardware validation

This phase is blocked until hardware is available and a documented, non-destructive development and recovery path has been established. No bootloader bypass or destructive firmware procedure is part of this plan.

## Definition of done

A task is complete only when its output, test method, and limitations are documented. “Compiles” does not mean “boots”; “boots” does not mean “iOS userland works.”
