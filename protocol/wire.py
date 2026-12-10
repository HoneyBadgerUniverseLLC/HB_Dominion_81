# SPDX-License-Identifier: GPL-3.0-only
"""Small, bounded Dominion Link v0 frames."""
from dataclasses import dataclass
from binascii import crc_hqx

SYNC = b"\xd8\x81"
VERSION = 0
MAX_PAYLOAD = 16
PING, STATUS, PONG, STATUS_REPLY, ERROR = 1, 2, 0x81, 0x82, 0xff


@dataclass(frozen=True)
class Frame:
    sequence: int
    operation: int
    payload: bytes = b""

    def encode(self) -> bytes:
        if not (0 <= self.sequence <= 255 and 0 <= self.operation <= 255):
            raise ValueError("byte field out of range")
        if len(self.payload) > MAX_PAYLOAD:
            raise ValueError("payload too large")
        body = bytes((VERSION, self.sequence, self.operation, len(self.payload))) + self.payload
        return SYNC + body + crc_hqx(body, 0xffff).to_bytes(2, "little")

    @classmethod
    def decode(cls, data: bytes) -> "Frame":
        if len(data) < 8 or data[:2] != SYNC:
            raise ValueError("invalid sync or length")
        version, sequence, operation, size = data[2:6]
        if version != VERSION or size > MAX_PAYLOAD or len(data) != 8 + size:
            raise ValueError("invalid version or length")
        if crc_hqx(data[2:-2], 0xffff) != int.from_bytes(data[-2:], "little"):
            raise ValueError("invalid CRC")
        return cls(sequence, operation, data[6:-2])
