# Architecture

    Original ZX81 (Z80)
      Dominion monitor / keyboard / display / job registry
             |
      External expansion cartridge
             |
      Bounded request/response transport
             |
      Pico 2 W gateway (proposed)
             |
      HB Link adapters, individually authorized
             |
      Mac Studio, Vega, Pico, Gizmo, Neo, Mellivora,
      future Colossus/3090 and Phoenix/OS

The original ZX81 is the Founder. Its own code makes decisions and tracks
jobs; a modern gateway does networking and cryptography. The first target
is the existing 32 KiB cartridge for SD-loaded standalone software.
OpenSpand is a proposed enhanced target, not hardware currently confirmed
in the owner's possession.

## Components

- Monitor: command entry, display, node registry and status.
- Dispatch: submit predefined jobs, poll results, handle timeouts.
- Transport: independent of the physical cartridge; start with mock
  serial messages, then use OpenSpand's documented UART.
- Gateway: translate known operations, maintain bounded queues,
  authenticate to individual HB systems with separate credentials.
- Adapters: read-only status first; explicitly authorized job dispatch later.

No arbitrary shell, firmware writes, or destructive operations. The gateway
must not treat the local serial protocol as authentication. Live operations
require a configured gateway allowlist and authenticated downstream access.
The initial gateway is entirely offline and returns simulated node status.

## Memory

The existing cartridge offers 32 KiB SRAM. Actual usable memory depends on
ROM, BASIC variables, display file and memory mapping. Initial planning
budget: 8 KiB native code, 4 KiB display/ROM workspace, 4 KiB node/job state,
2 KiB transport and command buffers, 2 KiB stack, 12 KiB reserve. These are
estimates, not measured footprints. Determine the actual layout before
linking a native program.

OpenSpand supports additional memory configurations; do not rely on more
than the baseline until its configuration is verified.
