# HB Dominion/81

The Ultimate ZX81. The smallest computer in the room is in charge.

I assembled this Sinclair ZX81 from a kit in 1982, when I was sixteen.
It still works, including its original membrane keyboard. The idea is to
make it the command console for my collection of computers in 2027.

Dominion/81 will run on the original Z80, with an external expansion
cartridge and a small network gateway. The ZX81 will select machines,
issue commands, track jobs and display results. The gateway handles the
modern network protocols.

This is a research project. The original computer will not be permanently
modified.

## Status

Initial design, host-side protocol prototype and native Z80 title screen.
The native code passes CPU-level emulation tests; full ZX81 and physical
hardware tests are still pending.

- [Architecture](docs/architecture.md)
- [Hardware and references](docs/hardware.md)
- [Wire protocol](docs/protocol.md)
- [Roadmap](docs/roadmap.md)

Run the local protocol tests with `make test`. Try the offline gateway
simulation with `make demo`. Build the Sinclair program with `make native`
and follow [native development notes](firmware/z80/README.md).

Honey Badger Universe LLC — GPLv3.
