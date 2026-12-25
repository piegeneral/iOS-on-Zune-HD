# Source and license audit

## Current baseline

| Material | Intended use | Included here? | Notes |
|---|---|---:|---|
| Apple XNU public source | Study kernel architecture and source history | No | Public XNU releases are not a complete exact iPhone OS 3.1.3 source tree. Review each release's license before reuse. |
| Project Lyra documentation | Zune HD hardware/firmware research | No | Linked as external technical documentation; no firmware blobs copied into this repository. |
| OpenZDK | Historical Zune application development reference | No | Review repository license and compatibility before using code. |
| Proprietary Apple firmware/userland | Not part of the plan to redistribute | No | Do not commit copyrighted system images, private keys, or proprietary binaries. |
| Zune firmware images and blobs | Not part of the plan to redistribute | No | Keep proprietary firmware and device-specific blobs out of Git. |

## Required metadata for any future source import

Before adding external code, record:
- upstream project and exact URL;
- version, tag, or commit;
- copyright holder;
- license identifier and license text location;
- files copied or modified;
- local modifications;
- whether the code is buildable for this target;
- test evidence.

## Important limitation

A public source tree that resembles the historical kernel is not proof that it is the exact source used in iPhone OS 3.1.3. No exactness claim is permitted without a matching build manifest and provenance.
