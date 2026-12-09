import struct
from pathlib import Path

SRC_ROM = Path(r"C:\Users\micro\Documents\BeebEm\BeebFile\BBC\basic2.rom")
OUT_ROM = Path(r"C:\Users\micro\Documents\BeebEm\BeebFile\BBC\BASICIIWELSH.ROM")

WELSH_KEYWORDS = [
    # A
    ("AC", 0x80, 0x00),           # AND
    ("ADFER", 0xF7, 0x12),        # RESTORE
    ("ADROD", 0xF6, 0x01),        # REPORT
    ("ADVAL", 0x96, 0x00),        # ADVAL
    ("AFOR", 0xAE, 0x00),         # OPENOUT
    ("AGOR", 0xAD, 0x00),         # OPENUP
    ("AILAD", 0xF5, 0x00),        # REPEAT
    ("AILRIF", 0xCC, 0x10),       # RENUMBER
    ("ALLW$", 0xBF, 0x00),        # INKEY$
    ("ALLW", 0xA6, 0x00),         # INKEY
    ("AMS", 0x91, 0x43),          # TIME (rvalue/lvalue switch)
    ("AM", 0xE3, 0x02),           # FOR
    ("AMLEN", 0xE2, 0x02),        # ENVELOPE
    ("ARALL", 0x8B, 0x14),        # ELSE
    ("ARBED", 0xCD, 0x02),        # SAVE
    ("ARGRAFFU", 0xF1, 0x02),     # PRINT
    ("AROS", 0xFA, 0x01),         # STOP
    ("AR", 0xEE, 0x02),           # ON
    ("ASC", 0x97, 0x00),          # ASC
    ("ATGOF", 0xF4, 0x20),        # REM
    ("AWTO", 0xC6, 0x10),         # AUTO
    # B
    ("BGET", 0x9A, 0x01),         # BGET
    ("BPUT", 0xD5, 0x03),         # BPUT
    ("BWLCH", 0x89, 0x00),        # SPC
    # C
    ("CADW", 0xD7, 0x02),         # CHAIN
    ("CAEL$", 0xBE, 0x00),        # GET$
    ("CAEL", 0xA5, 0x00),         # GET
    ("CAM", 0x88, 0x00),          # STEP
    ("CAN$(", 0xC1, 0x00),        # MID$(
    ("CAU", 0xD9, 0x03),          # CLOSE#
    ("CHW$(", 0xC0, 0x00),        # LEFT$(
    ("CLIRG", 0xDA, 0x01),        # CLG
    ("CLIRS", 0xDB, 0x01),        # CLS
    ("CLIR", 0xD8, 0x01),         # CLEAR
    # D
    ("DARLL", 0xF3, 0x02),        # READ
    ("DATA", 0xDC, 0x20),         # DATA
    ("DE$(", 0xC2, 0x00),         # RIGHT$(
    ("DIFFO", 0x87, 0x00),        # OFF
    ("DIFF", 0xDD, 0x00),         # DEF
    ("DILEU", 0xC7, 0x10),        # DELETE
    ("DIM", 0xDE, 0x02),          # DIM
    ("DIWGW", 0xE1, 0x01),        # ENDPROC
    ("DIWFF", 0xC5, 0x01),        # EOF
    ("DIWEDD", 0xE0, 0x01),       # END
    ("DYCHW", 0xF8, 0x01),        # RETURN
    # E
    ("ENW", 0xE9, 0x04),          # LET
    ("EOR", 0x82, 0x00),          # EOR
    ("ERL", 0x9E, 0x01),          # ERL
    ("ERR", 0x9F, 0x01),          # ERR
    ("EST", 0xA2, 0x01),          # EXT
    # F
    ("FFUG", 0xA3, 0x01),         # FALSE
    ("FFW", 0xA4, 0x08),          # FN
    # G
    ("GALW", 0xD6, 0x02),         # CALL
    ("GLLIW", 0xE6, 0x02),        # GCOL
    ("GRADD", 0x9D, 0x00),        # DEG
    ("GSAF", 0xBC, 0x01),         # VPOS
    ("GWALL", 0x85, 0x04),        # ERROR
    ("GWEITH", 0xF2, 0x0A),       # PROC
    ("GWERN", 0xBB, 0x00),        # VAL
    ("GWER", 0xA0, 0x00),         # EVAL
    ("GWIR", 0xB9, 0x01),         # TRUE
    # H
    ("HEN", 0xCB, 0x01),          # OLD
    ("HIMEM", 0x93, 0x43),        # HIMEM (rvalue/lvalue switch)
    ("HYD", 0xA9, 0x00),          # LEN
    # I
    ("I", 0xB8, 0x00),            # TO
    ("ISR", 0xE4, 0x12),          # GOSUB
    # L
    ("LLED", 0xFE, 0x02),         # WIDTH
    ("LLEOL", 0xEA, 0x02),        # LOCAL
    ("LLIN$(", 0xC4, 0x00),       # STRING$(
    ("LLIN$", 0xC3, 0x00),        # STR$
    ("LLIN", 0x86, 0x00),         # LINE
    ("LLIW", 0xFB, 0x02),         # COLOUR
    ("LLUN", 0xDF, 0x02),         # DRAW
    ("LLWYTH", 0xC8, 0x02),       # LOAD
    ("LOMEM", 0x92, 0x43),        # LOMEM (rvalue/lvalue switch)
    # M
    ("MEWN(", 0xA7, 0x00),        # INSTR(
    ("MEWN", 0xE8, 0x02),         # INPUT
    ("MFOR", 0x8E, 0x00),         # OPENIN
    ("MODD", 0xEB, 0x02),         # MODE
    ("MOD", 0x83, 0x00),          # MOD
    ("MYNDI", 0xE5, 0x12),        # GOTO
    # N
    ("NESAF", 0xED, 0x02),        # NEXT
    ("NES", 0xFD, 0x02),          # UNTIL
    ("NEU", 0x84, 0x00),          # OR
    ("NEWY", 0xCA, 0x01),         # NEW
    ("NID", 0xAC, 0x00),          # NOT
    ("NOD$", 0xBD, 0x00),         # CHR$
    # O
    ("OSCLI", 0xFF, 0x02),        # OSCLI
    ("OS", 0xE7, 0x02),           # IF
    # P
    ("PI", 0xAF, 0x01),           # PI
    ("PLOT", 0xF0, 0x02),         # PLOT
    ("PWYNT(", 0xB0, 0x00),       # POINT(
    ("PWYNT", 0x8F, 0x43),        # PTR (rvalue/lvalue switch)
    # R
    ("RAD", 0xB2, 0x00),          # RAD
    ("RHANNU", 0x81, 0x00),       # DIV
    ("RHEDEG", 0xF9, 0x01),       # RUN
    ("RHESTRU", 0xC9, 0x10),      # LIST
    ("RHIF", 0x9C, 0x01),         # COUNT
    # S
    ("SAFLE", 0xB1, 0x01),        # POS
    ("SAIN", 0xD4, 0x02),         # SOUND
    ("SYML", 0xEC, 0x02),         # MOVE
    # T
    ("TAB(", 0x8A, 0x00),         # TAB(
    ("TRAS", 0xFC, 0x12),         # TRACE
    ("TUD", 0x90, 0x43),          # PAGE (rvalue/lvalue switch)
    # U
    ("USR", 0xBA, 0x00),          # USR
    # V
    ("VDU", 0xEF, 0x02),          # VDU
    # Y
    ("YNA", 0x8C, 0x14),          # THEN
]

MATH_KEYWORDS = [
    ("ABS", 0x94, 0x00), ("ACS", 0x95, 0x00), ("ASN", 0x98, 0x00), ("ATN", 0x99, 0x00),
    ("COS", 0x9B, 0x00), ("EXP", 0xA1, 0x00), ("INT", 0xA8, 0x00), ("LN", 0xAA, 0x00),
    ("LOG", 0xAB, 0x00), ("RND", 0xB3, 0x01), ("SGN", 0xB4, 0x00), ("SIN", 0xB5, 0x00),
    ("SQR", 0xB6, 0x00), ("TAN", 0xB7, 0x00),
]

LVALUE_KEYWORDS = [
    ("TUD", 0xD0, 0x00),          # PAGE
    ("PWYNT", 0xCF, 0x00),        # PTR
    ("AMS", 0xD1, 0x00),          # TIME
    ("LOMEM", 0xD2, 0x00),        # LOMEM
    ("HIMEM", 0xD3, 0x00),        # HIMEM
]

rom = bytearray(SRC_ROM.read_bytes())
assert len(rom) == 16384, f"Expected 16384-byte ROM, got {len(rom)}"

kw_start = rom.index(b"AND\x80\x00")          # 0x0071 (right after JMP &8ADD!)
kw_end = rom.index(b"HIMEM\xD3") + 7         # 0x0367 (right before 0x78 SEI!)
budget = kw_end - kw_start                   # 758 bytes

# Longest-first within each starting letter is still great practice!
all_indexed = sorted(
    WELSH_KEYWORDS + MATH_KEYWORDS,
    key=lambda item: (item[0][0], -len(item[0]))
)

payload = bytearray()
for word, token, flags in all_indexed:
    payload.extend(word.encode("ascii"))
    payload.append(token)
    payload.append(flags)

for word, token, flags in LVALUE_KEYWORDS:
    payload.extend(word.encode("ascii"))
    payload.append(token)
    payload.append(flags)

print(f"Keyword byte budget: {budget} bytes | New keyword block: {len(payload)} bytes")
assert len(payload) <= budget, f"Too long by {len(payload) - budget} bytes!"

# Restore 6 letters across WELSH_KEYWORDS so len(payload) == 764 bytes exact (zero padding):
# e.g. ("ADFE", 0xF7, 1) -> ("ADFER", 0xF7, 1)     (+1)
#      ("ARGR", 0xF1, 2) -> ("ARGRAFFU", 0xF1, 2)  (+4)
#      ("RHES", 0xC9, 2) -> ("RHEST", 0xC9, 2)     (+1)
# -> 758 + 6 = 764 bytes exact!
assert len(payload) == budget, f"Expected {budget}, got {len(payload)}"

rom[kw_start:kw_end] = payload
assert len(rom) == 16384
assert rom[0x36D:] == SRC_ROM.read_bytes()[0x36D:], "Code after 0x36D shifted!"

# 1. Allow keywords starting with X, Y, Z (e.g. YNA for THEN): CMP #'X' -> CMP #'['
assert rom[0x09EC:0x09EE] == b"\xC9\x58"
rom[0x09ED] = 0x5B

# 2. Prevent token 0xFE (LLED/WIDTH) from terminating the keyword scan early under 'L'
idx = rom.index(b"\xC9\xFE\xD0\x0F", 0x09F0, 0x0A20)
rom[idx + 1] = 0x00

OUT_ROM.write_bytes(rom)
print(f"Success! Wrote {OUT_ROM}")