# Roadmap

2027 research project; no deadlines or release promises.

1. Preserve and inventory the 1982 machine and existing cartridge.
2. Set up Z80 assembler and ZX81 emulator, using lawfully obtained ROMs.
3. Build a standalone SD-loadable .p monitor; verify on emulator and actual
   ZX81 without changing firmware.
4. Implement native command parsing, screen and registry. Verify RAM use.
5. Obtain or build OpenSpand only with approval. Confirm J5, establish
   bounded UART loopback, then a mock gateway session.
6. Implement native protocol client and Pico 2 W gateway. Verify lost
   packets, full FIFO, timeouts, duplicates and restart recovery.
7. Add read-only HB Link status adapters. Keep live commands disabled.
8. Add allowlisted job dispatch and result retrieval, with durable IDs.
9. Add optional SD log support, graphics, audio and joystick UI.
10. Integrate Colossus/3090 and Phoenix/OS when available.

Acceptance for first real network milestone: the physical ZX81 selects
a node, sends a request via UART, checks its response and displays status.
Demonstrate recovery from a disconnected gateway without a reboot.
