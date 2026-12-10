# Lab notes

## 2026-12-09

Owner reports original kit-built 1982 ZX81 still operational, including
its keyboard. Existing cartridge identified as ZX81-JoyFlashAndSD.
OpenSpand V1.31 is a candidate enhanced expansion; its manual and
schematic were reviewed. No physical tests were performed.

Host protocol prototype: nine unit tests passed, including CRC, all
single-bit frame corruptions, bounds and mock request handling. Offline
demo returned simulated node status. Native assembler and emulator not
yet installed.

## Native monitor baseline

Installed Homebrew z80asm 1.8 and z80 1.2.0 in a project-local Python
virtual environment. Assembled native monitor: 373 bytes. ZX81 .P image:
1304 bytes; SHA256
4c30f6a01716e97615b5ef6c598b9ef8299214dc26388d18fc4477ec9c503d07.
Five CPU-level tests passed (wrapper layout, all display rows, invalid
row, out-of-range pointers, incorrect VARS pointer); nine protocol tests
passed. Actual BASIC loader, ROM, ULA and physical hardware not tested.
No changes to original computer or cartridge.
