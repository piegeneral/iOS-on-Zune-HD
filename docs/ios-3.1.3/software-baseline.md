# iPhone OS 3.1.3 software baseline

## Scope

The initial historical target is **iPhone OS 3.1.3**, released for several distinct Apple device families. It is not a single universal binary that can be assumed to run on any ARM device.

## Architecture caution

Different iPhone and iPod touch models used different SoCs, kernel configurations, and build targets. In particular, an ARMv6-era iPhone 3G target must not be confused with an iPhone 3GS ARMv7 target. A build identifier or XNU source branch associated with one model is not proof of the exact kernel configuration for another.

Before writing platform code, record for every source artifact:
- exact device/model association, if known;
- OS version and build identifier;
- CPU architecture and ABI;
- source release and commit/tag;
- license and redistribution constraints;
- whether it is original Apple source, a later open-source release, or independent research.

## Source availability

Apple's public XNU repositories are useful for studying kernel design and source history, but they do **not** provide a complete, exact, buildable source tree for the proprietary iPhone OS 3.1.3 distribution. The project must not claim otherwise.

The initial work is therefore an architecture and compatibility study, not a direct rebuild of Apple's original firmware.

## References

- [Apple XNU source releases](https://github.com/apple-oss-distributions/xnu)
- [Winocm — Porting the XNU kernel to ARM](https://winocm.com/xnu/projects/2013/07/16/porting_xnu_to_arm/index.html)
