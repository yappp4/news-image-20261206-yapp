#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""THE WORLD TODAY - Sunday 6 December 2026.

One 1024x1024 front page summing up the world's news of Sunday
6 December 2026: 26 verified stories in three themed columns, two
leads, a numbers strip and a markets footer. Drawn at run time with
the Python standard library only (no PIL, no network, no system
fonts - a 5x7 bitmap font is embedded below). Writes entry.png to
$MAKEFUN_OUTPUT_DIR/entry.png (default /output). Two runs write
byte-identical output: fixed palette, fixed layout, no clock, no
randomness, no input files. Every story below was reported on
6 December 2026; nothing in the image is from any other day.
"""
import os
import struct
import zlib

W, H = 1024, 1024
NAVY = (16, 26, 54)
PAPER = (248, 244, 234)
CARD = (255, 253, 247)
INK = (22, 22, 22)
RED = (178, 32, 32)
TEAL = (13, 84, 80)
GREY = (110, 106, 96)
LINE = (58, 56, 50)
PALE = (226, 220, 205)
SKY = (214, 228, 235)

# 5x7 bitmap font, drawn for this page: each glyph is 7 rows of 5 bits.
FONT = {
    "A": ("01110", "10001", "10001", "11111", "10001", "10001", "10001"),
    "B": ("11110", "10001", "10001", "11110", "10001", "10001", "11110"),
    "C": ("01110", "10001", "10000", "10000", "10000", "10001", "01110"),
    "D": ("11110", "10001", "10001", "10001", "10001", "10001", "11110"),
    "E": ("11111", "10000", "10000", "11110", "10000", "10000", "11111"),
    "F": ("11111", "10000", "10000", "11110", "10000", "10000", "10000"),
    "G": ("01110", "10001", "10000", "10111", "10001", "10001", "01111"),
    "H": ("10001", "10001", "10001", "11111", "10001", "10001", "10001"),
    "I": ("01110", "00100", "00100", "00100", "00100", "00100", "01110"),
    "J": ("00111", "00010", "00010", "00010", "00010", "10010", "01100"),
    "K": ("10001", "10010", "10100", "11000", "10100", "10010", "10001"),
    "L": ("10000", "10000", "10000", "10000", "10000", "10000", "11111"),
    "M": ("10001", "11011", "10101", "10101", "10001", "10001", "10001"),
    "N": ("10001", "11001", "10101", "10011", "10001", "10001", "10001"),
    "O": ("01110", "10001", "10001", "10001", "10001", "10001", "01110"),
    "P": ("11110", "10001", "10001", "11110", "10000", "10000", "10000"),
    "Q": ("01110", "10001", "10001", "10001", "10101", "10010", "01101"),
    "R": ("11110", "10001", "10001", "11110", "10100", "10010", "10001"),
    "S": ("01111", "10000", "10000", "01110", "00001", "00001", "11110"),
    "T": ("11111", "00100", "00100", "00100", "00100", "00100", "00100"),
    "U": ("10001", "10001", "10001", "10001", "10001", "10001", "01110"),
    "V": ("10001", "10001", "10001", "10001", "10001", "01010", "00100"),
    "W": ("10001", "10001", "10001", "10101", "10101", "10101", "01010"),
    "X": ("10001", "10001", "01010", "00100", "01010", "10001", "10001"),
    "Y": ("10001", "10001", "01010", "00100", "00100", "00100", "00100"),
    "Z": ("11111", "00001", "00010", "00100", "01000", "10000", "11111"),
    "0": ("01110", "10001", "10011", "10101", "11001", "10001", "01110"),
    "1": ("00100", "01100", "00100", "00100", "00100", "00100", "01110"),
    "2": ("01110", "10001", "00001", "00110", "01000", "10000", "11111"),
    "3": ("11111", "00010", "00100", "00010", "00001", "10001", "01110"),
    "4": ("00010", "00110", "01010", "10010", "11111", "00010", "00010"),
    "5": ("11111", "10000", "11110", "00001", "00001", "10001", "01110"),
    "6": ("01110", "10000", "10000", "11110", "10001", "10001", "01110"),
    "7": ("11111", "00001", "00010", "00100", "01000", "01000", "01000"),
    "8": ("01110", "10001", "10001", "01110", "10001", "10001", "01110"),
    "9": ("01110", "10001", "10001", "01111", "00001", "00001", "01110"),
    " ": ("00000", "00000", "00000", "00000", "00000", "00000", "00000"),
    ".": ("00000", "00000", "00000", "00000", "00000", "01100", "01100"),
    ",": ("00000", "00000", "00000", "00000", "01100", "00100", "01000"),
    ":": ("00000", "01100", "01100", "00000", "01100", "01100", "00000"),
    ";": ("00000", "01100", "01100", "00000", "01100", "00100", "01000"),
    "'": ("00100", "00100", "01000", "00000", "00000", "00000", "00000"),
    "-": ("00000", "00000", "00000", "01110", "00000", "00000", "00000"),
    "(": ("00010", "00100", "01000", "01000", "01000", "00100", "00010"),
    ")": ("01000", "00100", "00010", "00010", "00010", "00100", "01000"),
    "/": ("00001", "00010", "00010", "00100", "01000", "01000", "10000"),
    "%": ("11001", "11010", "00010", "00100", "01000", "01011", "10011"),
    "+": ("00000", "00100", "00100", "11111", "00100", "00100", "00000"),
    "&": ("01100", "10010", "10100", "01000", "10101", "10010", "01101"),
    "!": ("00100", "00100", "00100", "00100", "00100", "00000", "00100"),
    "?": ("01110", "10001", "00001", "00110", "00100", "00000", "00100"),
    '"': ("01010", "01010", "01010", "00000", "00000", "00000", "00000"),
    "$": ("00100", "01111", "10100", "01110", "00101", "11110", "00100"),
    "=": ("00000", "00000", "11111", "00000", "11111", "00000", "00000"),
    "*": ("00000", "10101", "01110", "10101", "00000", "00000", "00000"),
    "#": ("01010", "01010", "11111", "01010", "11111", "01010", "01010"),
    "~": ("00000", "00000", "01001", "10110", "00000", "00000", "00000"),
}


# --- canvas -------------------------------------------------------------
# Pixels live in one flat bytearray, row-major RGB. Everything below is
# pure drawing: no file reads, no clock, no randomness.

PIX = bytearray(W * H * 3)


def _put(x, y, colour):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        PIX[i], PIX[i + 1], PIX[i + 2] = colour


def rect(x, y, w, h, colour):
    for yy in range(y, y + h):
        base = (yy * W + x) * 3
        for xx in range(w):
            i = base + xx * 3
            PIX[i], PIX[i + 1], PIX[i + 2] = colour


def hline(x, y, w, colour, t=1):
    rect(x, y, w, t, colour)


def vline(x, y, h, colour, t=1):
    rect(x, y, t, h, colour)


def text(x, y, s, scale, colour):
    """Draw upper-case text left-aligned at (x, y); returns width used."""
    cx = x
    for ch in s:
        glyph = FONT.get(ch, FONT["?"])
        for row in range(7):
            bits = glyph[row]
            for col in range(5):
                if bits[col] == "1":
                    rect(cx + col * scale, y + row * scale, scale, scale, colour)
        cx += 6 * scale
    return cx - x


def text_w(s, scale):
    return len(s) * 6 * scale


def centre(x, y, w, s, scale, colour):
    text(x + max(0, (w - text_w(s, scale)) // 2), y, s, scale, colour)


def wrap(s, max_chars):
    """Greedy word wrap; returns a list of lines, each <= max_chars."""
    lines, cur = [], ""
    for word in s.split(" "):
        if cur and len(cur) + 1 + len(word) > max_chars:
            lines.append(cur)
            cur = word
        else:
            cur = cur + " " + word if cur else word
    if cur:
        lines.append(cur)
    return lines


def para(x, y, s, scale, colour, max_chars, lh):
    """Draw a wrapped paragraph; returns the y just below the last line."""
    yy = y
    for line in wrap(s, max_chars):
        text(x, yy, line, scale, colour)
        yy += lh
    return yy


# --- PNG writer (stdlib only) -------------------------------------------


def _chunk(kind, data):
    out = struct.pack(">I", len(data)) + kind + data
    out += struct.pack(">I", zlib.crc32(kind + data) & 0xFFFFFFFF)
    return out


def write_png(path):
    raw = bytearray()
    for y in range(H):
        raw.append(0)  # filter: none
        raw += PIX[y * W * 3:(y + 1) * W * 3]
    ihdr = struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0)
    blob = b"\x89PNG\r\n\x1a\n"
    blob += _chunk(b"IHDR", ihdr)
    blob += _chunk(b"IDAT", zlib.compress(bytes(raw), 9))
    blob += _chunk(b"IEND", b"")
    with open(path, "wb") as f:
        f.write(blob)
    os.chmod(path, 0o644)
    return len(blob)


# --- the day's stories ----------------------------------------------------
# Headlines are plain reported fact, no hype, no speculation. Sources:
# the day's digests (Horizon 6 Dec 2026, SimpleLife, JistFeed, iqmia)
# cross-checked against each other before they were written here.

LEADS = [
    ("01", "HAMAS MILITARY CHIEF KILLED IN GAZA",
     "Israel says Nafez Sabih, head of the Al-Qassam Brigades, died in "
     "an overnight strike; at least four more dead in Gaza."),
    ("02", "EIGHT HOSTAGES KILLED AT REKO DIQ MINE",
     "Balochistan attack on Barrick's copper-gold site: one Australian, "
     "two South Africans and five Pakistanis dead; attackers killed."),
]

NUMBERS = [
    ("12", "DEAD IN RUSSIAN STRIKES ON UKRAINE"),
    ("5", "TANKERS ABLAZE IN THE STRAIT OF HORMUZ"),
    ("62", "DEAD AS PAPUA VIOLENCE TOLL RISES"),
    ("~200", "DEAD IN THE BARGNY BOAT TRAGEDY"),
    ("1.5M", "UNDER-16 ACCOUNTS CUT BY META"),
    ("-2.37%", "NASDAQ FALL ON FRIDAY"),
]

COLUMNS = [
    ("CONFLICT & DIPLOMACY", TEAL, [
        "KANIV DAM HIT AS RUSSIA STRIKES UKRAINE CITIES",
        "HOUTHIS THREATEN RIYADH TOWER AND ARAMCO HQ",
        "EISENKOT RACES SUNDAY DEADLINE TO FORM GOVERNMENT",
        "MACHADO CONVOY STONED IN VENEZUELA PILGRIMAGE",
        "FIGHTING NEARS UVIRA, A YEAR AFTER PEACE DEAL",
        "FRANCE HALVES RUSSIAN TOURIST VISAS FOR 2027",
        "CHINA FIRES WATER CANNONS AT PHILIPPINE SHIP",
        "UK WEIGHS NATO SHOOT-DOWN CALL OVER UKRAINE",
    ]),
    ("MARKETS & TECH", RED, [
        "NVIDIA DELAYS 10-Q FILING OVER TAIWAN PROBE",
        "CHINA TESTED SATELLITE MISSILE INTERCEPT",
        "TSMC BREAKS GROUND ON FIFTH ARIZONA FAB",
        "US STOCKS TO TRADE 23 HOURS A DAY FROM TONIGHT",
        "US PAYROLLS FELL 6,000 IN NOVEMBER",
        "MI6 CHIEF WARNS AI POSES CATASTROPHIC CYBER RISK",
        "US LAUNCHES AUDIT OF H-1B AND PERM VISAS",
        "TRUMP WARNS OF 300% TARIFFS OFFSHORE FIRMS",
    ]),
    ("LIFE, SCIENCE & SPORT", NAVY, [
        "FIRST US MILITARY EXECUTION SINCE 1961",
        "PAPUA TOLL RISES TO 62, POLICE SAY",
        "SENEGAL MOURNS ABOUT 200 MIGRANTS LOST AT SEA",
        "THREE DEAD IN CHANNEL CROSSINGS IN TWO DAYS",
        "GAIA MAPS TWO BILLION STARS IN NEW RELEASE",
        "HADJAR TAKES MAIDEN F1 POLE AT ABU DHABI",
        "INDIA'S MEHNDI JOINS UNESCO HERITAGE LIST",
        "GAMBIA VOTES AS BARROW SEEKS THIRD TERM",
    ]),
]

ALSO = ("ALSO: SHARK KILLS SURFER IN NEW SOUTH WALES - MH370 SEARCH "
        "RESUMES - NEW ZEALAND LABOUR WINS RECOUNT - MADAGASCAR SEEKS "
        "EX-PRESIDENT OVER JETS SENT TO IRAN")
MARKETS = ("MARKETS: S&P 500 7,297.07 -1.47% - NASDAQ 24,186.78 -2.37% - "
           "NIKKEI 59,944.73 -2.70% - BRENT $91.63 - GOLD $3,783.3 - "
           "BITCOIN $43,793 - HORMUZ TRAFFIC 40% OF NORMAL")


# --- layout ----------------------------------------------------------------


def draw_masthead():
    rect(0, 0, W, 148, NAVY)
    text(28, 26, "THE WORLD TODAY", 6, PAPER)
    text(28, 88, "SUNDAY, 6 DECEMBER 2026", 2, SKY)
    text(28, 118, "26 VERIFIED STORIES FROM EVERY CONTINENT", 1, SKY)
    rect(856, 24, 140, 100, RED)
    centre(856, 34, 140, "6", 6, PAPER)
    centre(856, 86, 140, "DEC", 2, PAPER)


def draw_leads():
    y0, h = 156, 140
    for i, (num, head, deck) in enumerate(LEADS):
        x = 28 + i * 496
        rect(x, y0, 472, h, CARD)
        rect(x, y0, 472, 5, RED)
        text(x + 16, y0 + 14, num, 4, RED)
        para(x + 16, y0 + 50, head, 2, INK, 36, 16)
        para(x + 16, y0 + 92, deck.upper(), 1, GREY, 70, 11)
        hline(x + 16, y0 + h - 14, 440, PALE)


def draw_numbers():
    y0, h = 304, 72
    for i, (num, label) in enumerate(NUMBERS):
        x = 28 + i * 162
        rect(x, y0, 157, h, CARD)
        rect(x, y0, 157, 3, NAVY)
        centre(x, y0 + 10, 157, num, 3, RED)
        para(x + 8, y0 + 42, label, 1, INK, 23, 10)


def draw_columns():
    y0 = 392
    for ci, (title, colour, stories) in enumerate(COLUMNS):
        x = 28 + ci * 332
        rect(x, y0, 304, 36, colour)
        text(x + 12, y0 + 11, title, 2, PAPER)
        yy = y0 + 52
        for j, story in enumerate(stories):
            rect(x, yy + 3, 8, 8, RED)
            yy = para(x + 18, yy, story, 2, INK, 23, 15)
            yy += 4
            if j < len(stories) - 1:
                hline(x, yy + 2, 304, PALE)
                yy += 10


def draw_footer():
    hline(28, 944, 968, LINE, 2)
    text(28, 958, MARKETS, 1, INK)
    text(28, 974, ALSO, 1, INK)
    text(28, 996, "EVERY STORY ABOVE WAS REPORTED ON SUNDAY 6 DECEMBER 2026.",
         1, RED)


def main():
    rect(0, 0, W, H, PAPER)
    draw_masthead()
    draw_leads()
    draw_numbers()
    draw_columns()
    draw_footer()
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.png")
    size = write_png(path)
    print("wrote %s (%d bytes)" % (path, size))


if __name__ == "__main__":
    main()
