# SPDX-License-Identifier: GPL-3.0-only
"""CPU-level execution tests, not full ZX81 ROM/ULA emulation."""
import unittest
from pathlib import Path
from tools.build_p import BASE, ENTRY, PROGRAM, SCREEN, glyphs, NEWLINE

try:
    import z80
except ImportError:
    z80 = None

IMAGE = Path('build/DOMINION.P')


@unittest.skipUnless(z80 is not None and IMAGE.exists(), 'run make native-test with requirements-dev.txt')
class NativeTests(unittest.TestCase):
    def machine(self):
        m = z80.Z80Machine()
        data = IMAGE.read_bytes()
        m.memory[BASE:BASE+len(data)] = data
        m.pc = ENTRY
        m.sp = 0x7ff0
        m.memory[0x7ff0:0x7ff2] = b'\x00\x80'
        m.set_breakpoint(0x8000)
        m.ticks_to_stop = 200000
        m.af, m.de, m.hl, m.iy = 0x1234, 0x2345, 0x3456, 0x4000
        return m

    @staticmethod
    def word(m, addr):
        return int.from_bytes(m.memory[addr:addr+2], 'little')

    def run_monitor(self, m, result):
        m.run()
        self.assertEqual(m.pc, 0x8000)
        self.assertEqual(m.sp, 0x7ff2)
        self.assertEqual(m.bc, result)
        self.assertEqual((m.af, m.de, m.hl, m.iy),
                         (0x1234, 0x2345, 0x3456, 0x4000))

    def test_wrapper_structure(self):
        m = self.machine()
        self.assertEqual(bytes(m.memory[PROGRAM:PROGRAM+2]), b'\x00\x01')
        length = self.word(m, PROGRAM+2)
        self.assertEqual(m.memory[ENTRY-1], 0xea)
        self.assertEqual(bytes(m.memory[ENTRY:ENTRY+length-2]),
                         Path('build/monitor.bin').read_bytes())
        line20 = PROGRAM+4+length
        self.assertEqual(bytes(m.memory[line20:line20+2]), b'\x00\x14')
        self.assertEqual(bytes(m.memory[line20+4:line20+14]),
                         b'\xf9\xd4\xc5'+glyphs('"16514"'))
        self.assertEqual(line20+4+self.word(m,line20+2), self.word(m,0x400c))
        self.assertEqual(self.word(m,0x4010)-self.word(m,0x400c),793)

    def test_draw_all_rows(self):
        m = self.machine()
        dfile = self.word(m,0x400c)
        self.run_monitor(m, 0)
        for i in range(25):
            self.assertEqual(m.memory[dfile+i*33], NEWLINE)
        for i, row in enumerate(SCREEN):
            start = dfile+1+i*33
            self.assertEqual(bytes(m.memory[start:start+32]), glyphs(row.ljust(32)))
        for i in range(len(SCREEN),24):
            start = dfile+1+i*33
            self.assertEqual(bytes(m.memory[start:start+32]), bytes(32))

    def test_invalid_row_does_not_draw(self):
        m = self.machine()
        dfile = self.word(m,0x400c)
        m.memory[dfile+23*33] = 0
        before = bytes(m.memory[dfile:dfile+793])
        self.run_monitor(m, 1)
        self.assertEqual(bytes(m.memory[dfile:dfile+793]), before)

    def test_bad_pointer_does_not_draw(self):
        for addr in (0, 0x4082, 0x7f00, 0xfff0):
            m = self.machine()
            dfile = self.word(m,0x400c)
            m.memory[0x400c:0x400e] = addr.to_bytes(2,'little')
            before = bytes(m.memory[dfile:dfile+793])
            self.run_monitor(m,1)
            self.assertEqual(bytes(m.memory[dfile:dfile+793]), before)

    def test_wrong_vars_pointer(self):
        m = self.machine()
        dfile = self.word(m,0x400c)
        m.memory[0x4010:0x4012] = (dfile+1).to_bytes(2,'little')
        self.run_monitor(m,1)
