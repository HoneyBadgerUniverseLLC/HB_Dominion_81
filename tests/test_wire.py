# SPDX-License-Identifier: GPL-3.0-only
import unittest
from binascii import crc_hqx
from protocol.wire import Frame, PING, PONG, STATUS, STATUS_REPLY, ERROR
from gateway.mock import reply


class WireTests(unittest.TestCase):
    def test_crc_standard(self):
        self.assertEqual(crc_hqx(b"123456789", 0xffff), 0x29b1)

    def test_roundtrip(self):
        for size in range(17):
            frame = Frame(255, 1, bytes(range(size)))
            self.assertEqual(Frame.decode(frame.encode()), frame)
            self.assertLessEqual(len(frame.encode()), 24)

    def test_reject_oversize(self):
        with self.assertRaises(ValueError):
            Frame(0, 1, bytes(17)).encode()

    def test_invalid_fields(self):
        for seq, op in ((-1, 1), (256, 1), (0, 256)):
            with self.assertRaises(ValueError):
                Frame(seq, op).encode()

    def test_every_single_bit_error(self):
        data = Frame(2, STATUS, b"\x01").encode()
        for offset in range(len(data)):
            for bit in range(8):
                corrupted = bytearray(data)
                corrupted[offset] ^= 1 << bit
                with self.assertRaises(ValueError):
                    Frame.decode(bytes(corrupted))

    def test_truncated_and_trailing(self):
        data = Frame(0, PING).encode()
        for length in range(len(data)):
            with self.assertRaises(ValueError):
                Frame.decode(data[:length])
        with self.assertRaises(ValueError):
            Frame.decode(data + b"\x00")

    def test_ping(self):
        self.assertEqual(Frame.decode(reply(Frame(7, PING).encode())),
                         Frame(7, PONG))

    def test_status(self):
        self.assertEqual(Frame.decode(reply(Frame(8, STATUS, b"\x01").encode())),
                         Frame(8, STATUS_REPLY, b"\x01\x01"))

    def test_invalid_requests(self):
        for request, code in ((Frame(1, 99), 1), (Frame(2, PING, b"x"), 2),
                              (Frame(3, STATUS), 2),
                              (Frame(4, STATUS, b"\xff"), 3)):
            self.assertEqual(Frame.decode(reply(request.encode())),
                             Frame(request.sequence, ERROR, bytes((code,))))
