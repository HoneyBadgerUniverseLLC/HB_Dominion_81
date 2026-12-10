# Dominion Link v0 — offline prototype

This is a proposed transport protocol, not an existing HB Link wire
format. All multi-byte integers are little endian.

| Field | Size |
| --- | --- |
| Sync | 2 bytes, D8 81 |
| Version | 1 byte, 0 |
| Sequence | 1 byte |
| Operation | 1 byte |
| Payload length | 1 byte, 0..16 |
| Payload | 0..16 bytes |
| CRC | 2 bytes, CRC-16/CCITT-FALSE over version through payload |

A complete frame is at most 24 bytes, below the 32-byte UART FIFO size.
There is at most one request in flight. A reply echoes the sequence.
For the first prototype, PING (01) returns PONG (81); STATUS (02) takes a
single numeric node ID and returns STATUS_REPLY (82) with node ID and
state (0 unavailable, 1 ready). ERROR (FF) carries a one-byte code
(1 unknown operation, 2 invalid payload, 3 unknown node).
No command executes on real systems.

CRC detects transmission errors, not authentication. Timeout, retry,
serial framing, bounded queues and duplicate protection need native and
gateway implementation before real job dispatch. Never retry a mutation
without durable duplicate protection. Start with 9600 8N1 and explicit
FIFO-ready checks. No assumptions of end-to-end throughput.
