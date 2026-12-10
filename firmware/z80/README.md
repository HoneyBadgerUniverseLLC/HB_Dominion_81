# Native ZX81 monitor

The Z80 monitor will be assembled on the Mac and packaged as a ZX81 .p
program. The first implementation should run with the existing cartridge
and no network interface. Confirm ROM routines, display file, RAMTOP,
load address and USR entry before building. No ROM images included.

The enhanced UART transport will use OpenSpand's ZXpand configuration
API followed by E3h/EBh data/status I/O. Poll bit 1 for received data
and bit 2 for transmit space, with bounded waits.

No assembler is installed or native binary produced yet.
