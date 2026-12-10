# Hardware notes

## Original computer

Owner-built Sinclair ZX81 kit, 1982. Reported fully operational including
the membrane keyboard. Preserve all original hardware. Record board
revision and power supply details during physical inspection.

## Existing cartridge

ZX81-JoyFlashAndSD by dikdom. Owner's photographs match the design.
32 KiB SRAM, joystick, flash/SD loading and reset. Its README documents
FAT16/FAT32 single-partition SD cards and .p program loading. The current
firmware does not provide saving files. Do not assume installed serial
flash capacity or GAL revision from the schematic.

Sources:
- https://github.com/dikdom/ZX81-JoyFlashAndSD
- https://github.com/dikdom/ZX81-JoyFlashAndSD/blob/main/doc/Schematic_ZX81-expansion_2024-03-31.pdf
- https://github.com/dikdom/ZX81-JoyFlashAndSD/tree/main/source/GAL

Use a separate SD card for experimental programs. Read-only boot and
loading tests first. SD writing is a later optional firmware research task,
not a requirement for the original cartridge. Never replace its ROM
without a verified backup and explicit authorization.

## Proposed enhanced cartridge: OpenSpand V1.31

The V1.31 design and manual were retrieved from Codeberg on 2026-12-09.
The manual documents an emulated 8251 UART, 32-byte RX and TX FIFOs, 8N1,
1200 to 115200 baud. Configure via ZXpand API before direct I/O.

| Port | Function |
| --- | --- |
| E3h | Read/write data |
| EBh | Read status; bit 1 RX ready, bit 2 TX space |

J5 as documented: pin 2 RX, pin 4 TX, pins 7/8 ground; pins 5/6 supply 5 V
and are NOT to be connected to Pico GPIO. Pins 1/3 are I2C. All serial
signals are 3.3 V TTL, not RS232. Proposed wiring: J5 TX to Pico RX,
J5 RX to Pico TX, shared ground. Independently power boards, verify
orientation and levels, and avoid back-powering either board. Confirm
actual header and hardware revision before connecting anything.

Start at 9600 baud, with bounded packets and flow control at the protocol
level. OpenSpand does not itself supply Wi-Fi; use a separate Pico 2 W.
A classic cassette transport remains optional research.

Sources:
- https://codeberg.org/NollKollTroll/OpenSpand/src/branch/main/OpenSpand_HW/V1.31
- https://codeberg.org/NollKollTroll/OpenSpand/src/branch/main/OpenSpand_manual.md
- https://hackaday.io/project/201943-openspand-zx81-expansion

The upstream repository contains GPL3 and CC BY-SA license texts.
Check the applicable license for each file before incorporating upstream
code or hardware. No upstream files are bundled here.

No hardware manufactured, purchased, connected, programmed or tested
as part of this initial work.
