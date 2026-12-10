# SPDX-License-Identifier: GPL-3.0-only
"""Generate a ROM-free ZX81 .p wrapper for our native monitor."""
import argparse
from pathlib import Path

BASE = 0x4009
PROGRAM = 0x407d
ENTRY = 0x4082
NEWLINE = 0x76
ROWS, COLS = 24, 32
CHARSET = '0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZ'
SCREEN = (
    'HB DOMINION/81',
    'THE ULTIMATE ZX81',
    '',
    'NATIVE Z80 MONITOR',
    'OFFLINE - NO NETWORK',
    '',
    '1982 - 2027',
    'THE FOUNDER AWAKENS',
    'RETURN TO BASIC',
)


def glyphs(text):
    table = {c: 0x1c + i for i, c in enumerate(CHARSET)}
    table.update({' ': 0, '"': 0x0b, '-': 0x16, '/': 0x18, '.': 0x1b})
    return bytes(table[c] for c in text)


def screen_include(path):
    lines = []
    for row in SCREEN:
        assert len(row) <= COLS
        lines.append('    defb ' + ','.join(str(n) for n in glyphs(row.ljust(COLS))))
    path.write_text('\n'.join(lines) + '\n')


def word(n):
    return n.to_bytes(2, 'little')


def basic_line(number, body):
    body += bytes((NEWLINE,))
    return number.to_bytes(2, 'big') + word(len(body)) + body


def build(code):
    if not code or len(code) > 4096:
        raise ValueError('native code must contain 1..4096 bytes')
    # REM embeds code at 4082h. VAL avoids encoding a ZX81 FP literal.
    program = basic_line(1, b'\xea' + code)
    program += basic_line(20, b'\xf9\xd4\xc5' + glyphs('"16514"'))
    dfile = PROGRAM + len(program)
    display = bytes((NEWLINE,)) + (bytes(COLS) + bytes((NEWLINE,))) * ROWS
    variables = dfile + len(display)
    end = variables + 1
    header = bytearray(PROGRAM - BASE)

    def put(address, value, length=2):
        offset = address - BASE
        header[offset:offset+length] = value.to_bytes(length, 'little')

    for address, value in {
        0x400a: 1, 0x400c: dfile, 0x400e: dfile + 1,
        0x4010: variables, 0x4014: end, 0x4016: end + 4,
        0x401a: end + 5, 0x401c: end + 5, 0x401f: 0x405d,
        0x4023: 2, 0x4025: 0xfdbf, 0x4029: dfile,
        0x4030: 0x0c8d, 0x4034: 0xf5a3, 0x4039: 0x1821,
    }.items():
        put(address, value)
    for address, value in {0x4022: 2, 0x4027: 15, 0x4028: 55,
                           0x4038: 0xbc, 0x403b: 0x40, 0x405c: NEWLINE}.items():
        put(address, value, 1)
    return bytes(header) + program + display + b'\x80'


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--screen', type=Path)
    parser.add_argument('--binary', type=Path)
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    if args.screen:
        screen_include(args.screen)
    elif args.binary and args.output:
        data = build(args.binary.read_bytes())
        args.output.write_bytes(data)
        print(f'{args.output}: {len(data)} bytes; native entry {ENTRY:04X}h')
    else:
        parser.error('use --screen or --binary and --output')


if __name__ == '__main__':
    main()
