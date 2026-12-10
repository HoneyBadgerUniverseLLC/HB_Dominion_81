# Native ZX81 monitor

First program: a native Z80 title screen drawn directly into an expanded
ZX81 display file. It verifies the screen pointers, row boundaries and
RAM range before writing, then returns to BASIC. No network I/O yet.

## Build

On macOS install z80asm (Homebrew); on Debian/Ubuntu install z80asm via apt.
For the optional CPU-level tests:

    python3 -m venv .venv
    .venv/bin/pip install -r requirements-dev.txt
    make native-test PYTHON=.venv/bin/python

Output: build/DOMINION.P. The wrapper places native code in BASIC line 1
at 16514 (4082h) and line 20 calls it via RAND USR VAL "16514".
The program is not configured to autostart. On a qualified ZX81 with
expanded RAM, load the .P file from a separate FAT16/FAT32 SD card, then
try RUN. Use a separate experimental card and do not replace firmware.

The CPU-level tests execute actual assembled instructions, but do not
emulate the Sinclair ROM, ULA, display timing or BASIC LOAD/RUN. Full
emulator and real-machine qualification remain pending. No ROM included.

## Format references

- https://github.com/maziac/zx81-sample-program
- https://sebastien.andrivet.com/en/posts/my-first-computer-sinclair-zx81/
- https://kliveide.net/en/under-the-hood/emulator-internals/zx81-tape/

The wrapper and monitor are independently written. Reference material was
used to confirm addresses, character codes, BASIC tokens and layout.

## Next

Native keyboard/menu handling, node registry and CRC implementation.
OpenSpand UART configuration via ZXpand API, then E3h/EBh I/O.
Poll bit 1 for receive data, bit 2 for transmit space, with bounded waits.
