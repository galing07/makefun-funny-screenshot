"""Render a funny phone-chat screenshot as a 1024x1024 PNG.

Standard library only. A tiny 5x7 bitmap font draws the chat text so
the joke reads at a glance: Mom demands photo proof of dinner, and the
phone answers with a storage-full warning full of food photos.
"""

import os  # MAKEFUN_OUTPUT_DIR overrides /output for local tests
import struct
import zlib

W = H = 1024
px = bytearray(W * H * 3)

FONT = {
    'A': '01110 10001 10001 11111 10001 10001 10001', 'B': '11110 10001 10001 11110 10001 10001 11110',
    'C': '01110 10001 10000 10000 10000 10001 01110', 'D': '11100 10010 10001 10001 10001 10010 11100',
    'E': '11111 10000 10000 11110 10000 10000 11111', 'F': '11111 10000 10000 11110 10000 10000 10000',
    'G': '01110 10001 10000 10111 10001 10001 01111', 'H': '10001 10001 10001 11111 10001 10001 10001',
    'I': '01110 00100 00100 00100 00100 00100 01110', 'J': '00111 00010 00010 00010 00010 10010 01100',
    'K': '10001 10010 10100 11000 10100 10010 10001', 'L': '10000 10000 10000 10000 10000 10000 11111',
    'M': '10001 11011 10101 10101 10001 10001 10001', 'N': '10001 11001 10101 10011 10001 10001 10001',
    'O': '01110 10001 10001 10001 10001 10001 01110', 'P': '11110 10001 10001 11110 10000 10000 10000',
    'Q': '01110 10001 10001 10001 10101 10010 01101', 'R': '11110 10001 10001 11110 10100 10010 10001',
    'S': '01111 10000 10000 01110 00001 00001 11110', 'T': '11111 00100 00100 00100 00100 00100 00100',
    'U': '10001 10001 10001 10001 10001 10001 01110', 'V': '10001 10001 10001 10001 10001 01010 00100',
    'W': '10001 10001 10001 10101 10101 11011 10001', 'X': '10001 01010 00100 00100 00100 01010 10001',
    'Y': '10001 01010 00100 00100 00100 00100 00100', 'Z': '11111 00001 00010 00100 01000 10000 11111',
    '0': '01110 10001 10011 10101 11001 10001 01110', '1': '00100 01100 00100 00100 00100 00100 01110',
    '2': '01110 10001 00001 00110 01000 10000 11111', '3': '11110 00001 00001 01110 00001 00001 11110',
    '4': '00010 00110 01010 10010 11111 00010 00010', '5': '11111 10000 11110 00001 00001 10001 01110',
    '6': '01110 10000 10000 11110 10001 10001 01110', '7': '11111 00001 00010 00100 01000 01000 01000',
    '8': '01110 10001 10001 01110 10001 10001 01110', '9': '01110 10001 10001 01111 00001 00001 01110',
    '?': '01110 10001 00001 00110 00100 00000 00100', ':': '00000 00100 00000 00000 00000 00100 00000',
    ',': '00000 00000 00000 00000 00100 00100 01000', ' ': '00000 00000 00000 00000 00000 00000 00000',
}


def set_px(x, y, c):
    if 0 <= x < W and 0 <= y < H:
        i = (y * W + x) * 3
        px[i:i + 3] = bytes(c)


def rect(x0, y0, x1, y1, c):
    for y in range(y0, y1):
        for x in range(x0, x1):
            set_px(x, y, c)


def circle(cx, cy, r, c):
    for y in range(cy - r, cy + r + 1):
        for x in range(cx - r, cx + r + 1):
            if (x - cx) ** 2 + (y - cy) ** 2 <= r * r:
                set_px(x, y, c)


def rounded(x0, y0, x1, y1, r, c):
    rect(x0 + r, y0, x1 - r, y1, c)
    rect(x0, y0 + r, x1, y1 - r, c)
    for cx, cy in ((x0 + r, y0 + r), (x1 - r - 1, y0 + r), (x0 + r, y1 - r - 1), (x1 - r - 1, y1 - r - 1)):
        circle(cx, cy, r, c)


def text(x, y, s, c, scale=5):
    cx = x
    for ch in s.upper():
        rows = FONT.get(ch, FONT[' ']).split()
        for ry, row in enumerate(rows):
            for rx, bit in enumerate(row):
                if bit == '1':
                    rect(cx + rx * scale, y + ry * scale, cx + (rx + 1) * scale, y + (ry + 1) * scale, c)
        cx += 6 * scale
    return cx


def text_w(s, scale=5):
    return len(s) * 6 * scale - scale


# Backdrop and phone frame.
rect(0, 0, W, H, (24, 26, 34))
rounded(212, 32, 812, 992, 48, (8, 8, 10))
rounded(232, 52, 792, 972, 36, (246, 247, 249))

# Status bar and chat header.
text(262, 78, '9:41', (20, 20, 24), 4)
rect(690, 82, 716, 96, (20, 20, 24))
rect(720, 78, 756, 100, (20, 20, 24))
rect(232, 120, 792, 196, (255, 255, 255))
circle(292, 158, 24, (244, 168, 184))
text(332, 142, 'MOM', (20, 20, 24), 5)
text(332, 180, 'ONLINE', (110, 116, 128), 3)

# Chat bubbles.
rounded(262, 240, 262 + text_w('DID YOU EAT?') + 44, 322, 24, (232, 234, 238))
text(284, 262, 'DID YOU EAT?', (24, 24, 28), 5)
rounded(792 - text_w('YES') - 44, 350, 792, 432, 24, (64, 170, 92))
text(792 - text_w('YES') - 22, 372, 'YES', (255, 255, 255), 5)
rounded(262, 460, 262 + text_w('SEND PHOTO') + 44, 542, 24, (232, 234, 238))
text(284, 482, 'SEND PHOTO', (24, 24, 28), 5)

# The phone answers for itself: storage full of food photos.
rounded(262, 600, 762, 760, 24, (255, 224, 130))
circle(312, 650, 20, (214, 84, 40))
text(348, 624, 'STORAGE FULL', (120, 62, 10), 5)
text(284, 686, '4382 FOOD PHOTOS', (120, 62, 10), 5)
text(284, 790, 'MOM: PROOF ENOUGH', (24, 24, 28), 4)

# Message bar.
rounded(262, 884, 640, 944, 30, (232, 234, 238))
text(292, 906, 'MESSAGE', (140, 146, 158), 4)
circle(716, 914, 30, (64, 170, 92))
text(706, 900, '>', (255, 255, 255), 4)


def chunk(kind, data):
    return struct.pack('>I', len(data)) + kind + data + struct.pack('>I', zlib.crc32(kind + data) & 0xffffffff)


raw = b''.join(b'\x00' + bytes(px[y * W * 3:(y + 1) * W * 3]) for y in range(H))
png = (b'\x89PNG\r\n\x1a\n'
       + chunk(b'IHDR', struct.pack('>IIBBBBB', W, H, 8, 2, 0, 0, 0))
       + chunk(b'IDAT', zlib.compress(raw, 9))
       + chunk(b'IEND', b''))

out = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, 'entry.png'), 'wb') as f:
    f.write(png)
