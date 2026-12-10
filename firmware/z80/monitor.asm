; SPDX-License-Identifier: GPL-3.0-only
; First native monitor. Called from BASIC with RAND USR 16514.
; Validate the expanded display before writing. No ROM calls or I/O yet.
org 0x4082
entry:
    push af
    push de
    push hl
    ; Reject pointers outside the first 16K of expansion RAM.
    ld hl,(0x400c)
    ld de,screen_end
    or a
    sbc hl,de
    jr c,bad_screen
    ld hl,(0x400c)
    ld de,793
    add hl,de
    jr c,bad_screen
    ld a,h
    cp 0x80
    jr nc,bad_screen
    ld de,(0x4010)
    or a
    sbc hl,de
    jr nz,bad_screen
    ld hl,(0x400c)
    ld de,33
    ld b,25
check_rows:
    ld a,(hl)
    cp 0x76
    jr nz,bad_screen
    add hl,de
    djnz check_rows
    ld hl,(0x400c)
    inc hl
    ex de,hl
    ld hl,screen
    ld b,9
draw_row:
    push bc
    ld bc,32
    ldir
    inc de
    pop bc
    djnz draw_row
    ld bc,0
    jr done
bad_screen:
    ld bc,1
done:
    pop hl
    pop de
    pop af
    ret
screen:
    include 'screen.inc'
screen_end:
