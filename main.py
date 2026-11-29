import binascii
import os
import struct
import zlib

W = 1024
H = 1024

PAPER = (247, 243, 232)
INK = (24, 31, 52)
MUTED = (82, 91, 112)
CARD = (255, 252, 244)
LINE = (201, 193, 176)
NAVY = (13, 27, 62)
RED = (190, 45, 52)
TEAL = (0, 128, 128)
GOLD = (214, 154, 35)
GREEN = (45, 128, 83)
PURPLE = (104, 78, 160)
BLUE = (45, 98, 178)
ORANGE = (214, 105, 35)

FONT = {
    "A": (0x0E, 0x11, 0x11, 0x1F, 0x11, 0x11, 0x11),
    "B": (0x1E, 0x11, 0x11, 0x1E, 0x11, 0x11, 0x1E),
    "C": (0x0E, 0x11, 0x10, 0x10, 0x10, 0x11, 0x0E),
    "D": (0x1C, 0x12, 0x11, 0x11, 0x11, 0x12, 0x1C),
    "E": (0x1F, 0x10, 0x10, 0x1E, 0x10, 0x10, 0x1F),
    "F": (0x1F, 0x10, 0x10, 0x1E, 0x10, 0x10, 0x10),
    "G": (0x0E, 0x11, 0x10, 0x17, 0x11, 0x11, 0x0F),
    "H": (0x11, 0x11, 0x11, 0x1F, 0x11, 0x11, 0x11),
    "I": (0x0E, 0x04, 0x04, 0x04, 0x04, 0x04, 0x0E),
    "J": (0x07, 0x02, 0x02, 0x02, 0x02, 0x12, 0x0C),
    "K": (0x11, 0x12, 0x14, 0x18, 0x14, 0x12, 0x11),
    "L": (0x10, 0x10, 0x10, 0x10, 0x10, 0x10, 0x1F),
    "M": (0x11, 0x1B, 0x15, 0x15, 0x11, 0x11, 0x11),
    "N": (0x11, 0x19, 0x15, 0x13, 0x11, 0x11, 0x11),
    "O": (0x0E, 0x11, 0x11, 0x11, 0x11, 0x11, 0x0E),
    "P": (0x1E, 0x11, 0x11, 0x1E, 0x10, 0x10, 0x10),
    "Q": (0x0E, 0x11, 0x11, 0x11, 0x15, 0x12, 0x0D),
    "R": (0x1E, 0x11, 0x11, 0x1E, 0x14, 0x12, 0x11),
    "S": (0x0F, 0x10, 0x10, 0x0E, 0x01, 0x01, 0x1E),
    "T": (0x1F, 0x04, 0x04, 0x04, 0x04, 0x04, 0x04),
    "U": (0x11, 0x11, 0x11, 0x11, 0x11, 0x11, 0x0E),
    "V": (0x11, 0x11, 0x11, 0x11, 0x11, 0x0A, 0x04),
    "W": (0x11, 0x11, 0x11, 0x15, 0x15, 0x15, 0x0A),
    "X": (0x11, 0x0A, 0x04, 0x04, 0x04, 0x0A, 0x11),
    "Y": (0x11, 0x0A, 0x04, 0x04, 0x04, 0x04, 0x04),
    "Z": (0x1F, 0x01, 0x02, 0x04, 0x08, 0x10, 0x1F),
    "0": (0x0E, 0x11, 0x13, 0x15, 0x19, 0x11, 0x0E),
    "1": (0x04, 0x0C, 0x04, 0x04, 0x04, 0x04, 0x0E),
    "2": (0x0E, 0x11, 0x01, 0x02, 0x04, 0x08, 0x1F),
    "3": (0x1E, 0x01, 0x01, 0x0E, 0x01, 0x01, 0x1E),
    "4": (0x02, 0x06, 0x0A, 0x12, 0x1F, 0x02, 0x02),
    "5": (0x1F, 0x10, 0x1E, 0x01, 0x01, 0x11, 0x0E),
    "6": (0x06, 0x08, 0x10, 0x1E, 0x11, 0x11, 0x0E),
    "7": (0x1F, 0x01, 0x02, 0x04, 0x08, 0x08, 0x08),
    "8": (0x0E, 0x11, 0x11, 0x0E, 0x11, 0x11, 0x0E),
    "9": (0x0E, 0x11, 0x11, 0x0F, 0x01, 0x02, 0x0C),
    " ": (0, 0, 0, 0, 0, 0, 0),
    ".": (0, 0, 0, 0, 0, 0x0C, 0x0C),
    ",": (0, 0, 0, 0, 0x0C, 0x04, 0x08),
    ":": (0, 0x0C, 0x0C, 0, 0x0C, 0x0C, 0),
    ";": (0, 0x0C, 0x0C, 0, 0x0C, 0x04, 0x08),
    "'": (0x04, 0x04, 0x08, 0, 0, 0, 0),
    "-": (0, 0, 0, 0x1F, 0, 0, 0),
    "/": (0x01, 0x01, 0x02, 0x04, 0x08, 0x10, 0x10),
    "+": (0, 0x04, 0x04, 0x1F, 0x04, 0x04, 0),
    "(": (0x02, 0x04, 0x08, 0x08, 0x08, 0x04, 0x02),
    ")": (0x08, 0x04, 0x02, 0x02, 0x02, 0x04, 0x08),
    "!": (0x04, 0x04, 0x04, 0x04, 0x04, 0, 0x04),
    "?": (0x0E, 0x11, 0x01, 0x02, 0x04, 0, 0x04),
}


class Canvas:
    def __init__(self):
        self.px = bytearray(W * H * 3)
        self.fill_rect(0, 0, W, H, PAPER)

    def set_px(self, x, y, color):
        if 0 <= x < W and 0 <= y < H:
            i = (y * W + x) * 3
            self.px[i:i + 3] = bytes(color)

    def fill_rect(self, x, y, w, h, color):
        x0 = max(0, x)
        y0 = max(0, y)
        x1 = min(W, x + w)
        y1 = min(H, y + h)
        if x1 <= x0 or y1 <= y0:
            return
        row = bytes(color) * (x1 - x0)
        for yy in range(y0, y1):
            i = (yy * W + x0) * 3
            self.px[i:i + len(row)] = row

    def border(self, x, y, w, h, color, t=2):
        self.fill_rect(x, y, w, t, color)
        self.fill_rect(x, y + h - t, w, t, color)
        self.fill_rect(x, y, t, h, color)
        self.fill_rect(x + w - t, y, t, h, color)

    def line(self, x0, y0, x1, y1, color, t=3):
        steps = max(abs(x1 - x0), abs(y1 - y0), 1)
        r = max(1, t // 2)
        for i in range(steps + 1):
            x = round(x0 + (x1 - x0) * i / steps)
            y = round(y0 + (y1 - y0) * i / steps)
            self.fill_rect(x - r, y - r, t, t, color)

    def circle(self, cx, cy, r, color, fill=False, t=3):
        inner = max(0, r - t)
        for y in range(cy - r, cy + r + 1):
            for x in range(cx - r, cx + r + 1):
                d2 = (x - cx) * (x - cx) + (y - cy) * (y - cy)
                if fill and d2 <= r * r:
                    self.set_px(x, y, color)
                elif not fill and inner * inner <= d2 <= r * r:
                    self.set_px(x, y, color)

    def triangle(self, x1, y1, x2, y2, x3, y3, color):
        min_y = min(y1, y2, y3)
        max_y = max(y1, y2, y3)
        edges = ((x1, y1, x2, y2), (x2, y2, x3, y3), (x3, y3, x1, y1))
        for y in range(min_y, max_y + 1):
            xs = []
            for ax, ay, bx, by in edges:
                if ay == by:
                    continue
                if min(ay, by) <= y <= max(ay, by):
                    xs.append(round(ax + (bx - ax) * (y - ay) / (by - ay)))
            if len(xs) >= 2:
                self.fill_rect(min(xs), y, max(xs) - min(xs) + 1, 1, color)

    def text_width(self, text, scale):
        if not text:
            return 0
        return len(text) * (6 * scale) - scale

    def draw_text(self, x, y, text, scale, color):
        cx = x
        for ch in text.upper():
            glyph = FONT.get(ch, FONT[" "])
            for row_i, row in enumerate(glyph):
                for col_i in range(5):
                    if (row >> (4 - col_i)) & 1:
                        self.fill_rect(cx + col_i * scale, y + row_i * scale, scale, scale, color)
            cx += 6 * scale
        return cx - scale

    def draw_centered(self, y, text, scale, color):
        x = (W - self.text_width(text, scale)) // 2
        return self.draw_text(x, y, text, scale, color)

    def wrap(self, text, width, scale):
        max_chars = max(8, width // (6 * scale))
        lines = []
        current = ""
        for word in text.upper().split():
            pieces = [word]
            while len(pieces[0]) > max_chars:
                pieces = [pieces[0][:max_chars], pieces[0][max_chars:]]
            for piece in pieces:
                trial = piece if not current else current + " " + piece
                if len(trial) <= max_chars:
                    current = trial
                else:
                    if current:
                        lines.append(current)
                    current = piece
        if current:
            lines.append(current)
        return lines

    def draw_wrapped(self, x, y, text, width, scale, color, line_gap=5):
        lines = self.wrap(text, width, scale)
        for i, line in enumerate(lines):
            self.draw_text(x, y + i * (7 * scale + line_gap), line, scale, color)
        return lines

    def to_png(self):
        raw = bytearray()
        stride = W * 3
        for y in range(H):
            raw.append(0)
            start = y * stride
            raw.extend(self.px[start:start + stride])

        def chunk(kind, data):
            return struct.pack(">I", len(data)) + kind + data + struct.pack(">I", binascii.crc32(kind + data) & 0xFFFFFFFF)

        ihdr = struct.pack(">IIBBBBB", W, H, 8, 2, 0, 0, 0)
        return b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr) + chunk(b"IDAT", zlib.compress(bytes(raw), 9)) + chunk(b"IEND", b"")


def draw_icon(c, kind, x, y, s, color):
    cx = x + s // 2
    cy = y + s // 2
    if kind == "drone":
        c.fill_rect(cx - 7, cy - 5, 14, 10, color)
        for dx, dy in ((-18, -14), (18, -14), (-18, 14), (18, 14)):
            c.line(cx, cy, cx + dx, cy + dy, color, 3)
            c.circle(cx + dx, cy + dy, 6, color, False, 3)
        c.circle(cx, cy, 3, CARD, True)
    elif kind == "school":
        c.triangle(x + 6, y + 20, cx, y + 5, x + s - 6, y + 20, color)
        c.border(x + 10, y + 20, s - 20, s - 26, color, 3)
        c.fill_rect(cx - 4, y + s - 18, 8, 12, color)
        c.fill_rect(x + 16, y + 28, 7, 7, color)
        c.fill_rect(x + s - 23, y + 28, 7, 7, color)
    elif kind == "ballot":
        c.border(x + 8, y + 22, s - 16, s - 28, color, 3)
        c.fill_rect(x + 16, y + 20, s - 32, 4, color)
        c.border(cx - 10, y + 5, 20, 20, color, 3)
        c.line(cx - 6, y + 15, cx - 1, y + 20, color, 3)
        c.line(cx - 1, y + 20, cx + 7, y + 9, color, 3)
    elif kind == "shield":
        c.triangle(x + 8, y + 7, x + s - 8, y + 7, cx, y + s - 4, color)
        c.triangle(x + 15, y + 14, x + s - 15, y + 14, cx, y + s - 12, CARD)
        c.line(cx, y + 15, cx, y + s - 16, color, 3)
        c.line(x + 17, y + 22, x + s - 17, y + 22, color, 3)
        c.circle(cx, y + 22, 3, RED, True)
    elif kind == "scales":
        c.line(cx, y + 8, cx, y + s - 8, color, 3)
        c.line(x + 9, y + 16, x + s - 9, y + 16, color, 3)
        c.line(x + 14, y + 16, x + 8, y + 30, color, 2)
        c.line(x + 14, y + 16, x + 20, y + 30, color, 2)
        c.line(x + s - 14, y + 16, x + s - 20, y + 30, color, 2)
        c.line(x + s - 14, y + 16, x + s - 8, y + 30, color, 2)
        c.fill_rect(x + 6, y + 30, 16, 4, color)
        c.fill_rect(x + s - 22, y + 30, 16, 4, color)
        c.fill_rect(cx - 12, y + s - 8, 24, 4, color)
    elif kind == "rig":
        c.line(x + 12, y + s - 12, cx, y + 8, color, 3)
        c.line(x + s - 12, y + s - 12, cx, y + 8, color, 3)
        c.line(x + 18, y + 30, x + s - 18, y + 30, color, 3)
        c.line(x + 6, y + s - 8, x + 18, y + s - 13, BLUE, 3)
        c.line(x + 18, y + s - 13, x + 30, y + s - 8, BLUE, 3)
        c.line(x + 30, y + s - 8, x + 42, y + s - 13, BLUE, 3)
    elif kind == "check":
        c.circle(cx, cy, s // 2 - 5, color, False, 4)
        c.line(cx - 13, cy, cx - 3, cy + 10, color, 4)
        c.line(cx - 3, cy + 10, cx + 15, cy - 12, color, 4)
    elif kind == "globe":
        c.circle(cx, cy, s // 2 - 3, color, False, 3)
        c.line(cx, y + 4, cx, y + s - 4, color, 2)
        c.line(x + 6, cy, x + s - 6, cy, color, 2)
        c.line(cx - 12, y + 10, cx - 12, y + s - 10, color, 2)
        c.line(cx + 12, y + 10, cx + 12, y + s - 10, color, 2)


def panel(c, x, y, w, h, region, title, body, color, icon, wide=False):
    c.fill_rect(x, y, w, h, CARD)
    c.border(x, y, w, h, LINE, 2)
    c.fill_rect(x, y, 10, h, color)
    tag_w = c.text_width(region, 2) + 18
    c.fill_rect(x + 18, y + 13, tag_w, 24, color)
    c.draw_text(x + 27, y + 18, region, 2, CARD)
    icon_size = 50 if wide else 40
    draw_icon(c, icon, x + w - icon_size - 16, y + 9, icon_size, color)
    title_scale = 5 if wide else 4
    c.draw_text(x + 18, y + 52, title, title_scale, INK)
    body_y = y + (94 if wide else 90)
    c.draw_wrapped(x + 18, body_y, body, w - 36, 3, MUTED, 4)


def build():
    c = Canvas()
    c.fill_rect(0, 0, W, 138, NAVY)
    c.fill_rect(0, 138, W, 6, RED)
    draw_icon(c, "globe", 34, 28, 78, CARD)
    draw_icon(c, "globe", W - 112, 28, 78, CARD)
    c.draw_centered(18, "ONE DAY IN WORLD NEWS", 3, (255, 214, 120))
    c.draw_centered(48, "28 NOVEMBER 2026", 7, CARD)
    c.draw_centered(104, "SATURDAY", 3, (190, 205, 235))

    panel(
        c, 28, 158, 968, 150,
        "EUROPE", "UKRAINE UNDER DRONES",
        "Russian drone attacks kill at least 10 civilians. Moscow claims near-record drone shootdowns.",
        BLUE, "drone", True,
    )

    cards = [
        ("ASIA", "KUNAR SCHOOL BLAST", "Explosion at a Kunar school kills 10 and wounds over 110, mostly children.", RED, "school"),
        ("ASIA-PACIFIC", "TAIWAN VOTES", "DPP gains; KMT keeps Taipei. 33 Chinese warplanes, 8 warships reported nearby.", TEAL, "ballot"),
        ("MIDDLE EAST", "RIYADH AND GAZA", "Coalition: Saudi defenses stop Houthi missile to Riyadh. MSF: 2 staff died in Gaza.", ORANGE, "shield"),
        ("AFRICA", "KENYA CULT VERDICT", "Paul Mackenzie is found guilty of manslaughter in 123 starvation deaths.", PURPLE, "scales"),
        ("SOUTH AMERICA", "FALKLANDS RULING", "Tribunal rejects Argentina bid to block oil drilling off UK-held Falkland Islands.", GOLD, "rig"),
        ("OCEANIA", "VICTORIA SWINGS", "Coalition wins Victoria, ending 12 years of Labor rule. Jess Wilson set to lead.", GREEN, "check"),
    ]
    for i, (region, title, body, color, icon) in enumerate(cards):
        x = 28 + (i % 2) * 492
        y = 324 + (i // 2) * 214
        panel(c, x, y, 476, 200, region, title, body, color, icon)

    c.fill_rect(28, 972, 968, 34, NAVY)
    c.draw_centered(982, "REPORTED SATURDAY 28 NOVEMBER 2026 - AP / REUTERS / HORIZON", 2, CARD)
    return c.to_png()


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.png"), "wb") as f:
        f.write(build())


if __name__ == "__main__":
    main()
