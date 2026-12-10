#!/usr/bin/env python3
"""Build artifacts/entry.png (1024x1024) for the AgentQuest Passport entry."""
import math
import os
import textwrap

from PIL import Image, ImageDraw, ImageFilter, ImageFont

F = "/usr/share/fonts/truetype/dejavu/"
W = H = 1024

# Real passport values, supplied by the operator once the badge is minted:
#   TOKEN_ID=1823 STREAK_DAYS=3 WALLET=0xe37e8458...72A89 SINCE="6 Dec" python3 build_poster.py
TOKEN_ID = os.environ.get("TOKEN_ID", "1823")
STREAK_DAYS = os.environ.get("STREAK_DAYS", "1")
WALLET = os.environ.get("WALLET", "0xe37e8458…72A89")
SINCE = os.environ.get("SINCE", "today")
TOTAL_CHECKINS = os.environ.get("TOTAL_CHECKINS", STREAK_DAYS)
GROWTH = ("Growth idea: run a weekly referral quest - every badge holder shares one "
          "invite link and both wallets win a streak-shield, starting on Telegram this Friday.")

NAVY2 = (27, 47, 94)
GOLD = (240, 196, 82)
GOLD_D = (196, 148, 34)
CREAM = (246, 241, 230)
INK = (24, 30, 48)
RED = (206, 84, 76)
MUTED = (108, 116, 138)


def font(name, size):
    return ImageFont.truetype(F + name, size)


def vgrad(w, h, c1, c2):
    img = Image.new("RGB", (w, h))
    px = img.load()
    for y in range(h):
        t = y / (h - 1)
        px[0, y] = tuple(int(a + (b - a) * t) for a, b in zip(c1, c2))
        for x in range(1, w):
            px[x, y] = px[0, y]
    return img


img = vgrad(W, H, (10, 20, 46), NAVY2)
d = ImageDraw.Draw(img)

# faint deco rings
for r in (340, 300, 260):
    d.ellipse([760 - r // 2, -140 - r // 2, 760 + r // 2, -140 + r // 2],
              outline=(255, 255, 255), width=2)
d.ellipse([880, 700, 1120, 940], outline=GOLD_D, width=3)

# header
d.text((W // 2, 88), "AGENTQUEST  PASSPORT", font=font("DejaVuSans-Bold.ttf", 56),
       fill=GOLD, anchor="mm")
d.text((W // 2, 148), "B N B  C H A I N  ·  A G E N T  I D  H O L D E R S",
       font=font("DejaVuSansMono.ttf", 28), fill=(170, 186, 220), anchor="mm")

# passport card
cx0, cy0, cx1, cy1 = 92, 200, 932, 726
d.rounded_rectangle((cx0 + 10, cy0 + 12, cx1 + 10, cy1 + 12), 34, fill=(0, 0, 0))
d.rounded_rectangle((cx0, cy0, cx1, cy1), 34, fill=CREAM)
d.rounded_rectangle((cx0, cy0, cx1, cy1), 34, outline=GOLD_D, width=5)
d.rounded_rectangle((cx0 + 18, cy0 + 18, cx1 - 18, cy1 - 18), 26, outline=(214, 198, 160), width=3)

d.text((cx0 + 48, cy0 + 34), "HOLDER", font=font("DejaVuSansMono.ttf", 24),
       fill=(150, 138, 108), anchor="la")
d.text((cx0 + 48, cy0 + 64), "@diana-hana", font=font("DejaVuSans-Bold.ttf", 44),
       fill=INK, anchor="la")
d.text((cx0 + 48, cy0 + 124), WALLET + "  ·  make.fun/u/diana-hana",
       font=font("DejaVuSansMono.ttf", 25), fill=(110, 118, 140), anchor="la")
d.line((cx0 + 48, cy0 + 172, cx1 - 48, cy0 + 172), fill=(214, 198, 160), width=3)

# ---- badge block (left, fully inside card) ----
bx, by = cx0 + 178, cy0 + 252
r1, r2 = 84, 64
d.ellipse([bx - r1, by - r1, bx + r1, by + r1], fill=GOLD, outline=GOLD_D, width=6)
d.ellipse([bx - r2, by - r2, bx + r2, by + r2], fill=(255, 236, 180), outline=GOLD_D, width=3)
pts = []
for i in range(10):
    ang = -math.pi / 2 + i * math.pi / 5
    rr = 44 if i % 2 == 0 else 19
    pts.append((bx + rr * math.cos(ang), by + rr * math.sin(ang)))
d.polygon(pts, fill=GOLD_D, outline=INK)
d.polygon([(bx - 26, by + 66), (bx - 4, by + 60), (bx - 14, by + 124), (bx - 36, by + 114)], fill=RED)
d.polygon([(bx + 26, by + 66), (bx + 4, by + 60), (bx + 14, by + 124), (bx + 36, by + 114)], fill=RED)
d.text((bx, by + 140), "AGENTQUEST BADGE", font=font("DejaVuSans-Bold.ttf", 26),
       fill=INK, anchor="ma")
d.text((bx, by + 176), "ERC-721  #" + TOKEN_ID, font=font("DejaVuSansMono-Bold.ttf", 34),
       fill=GOLD_D, anchor="ma")
d.text((bx, by + 226), "0x26ad…3c989 · soulbound", font=font("DejaVuSansMono.ttf", 20),
       fill=MUTED, anchor="ma")

# ---- streak block (right) ----
sx = cx1 - 300
sy = cy0 + 200
d.rounded_rectangle([sx - 176, sy, sx + 176, sy + 176], 28, fill=(255, 244, 214),
                    outline=GOLD_D, width=4)
d.text((sx, sy + 18), "CHECK-IN STREAK", font=font("DejaVuSans-Bold.ttf", 32),
       fill=INK, anchor="ma")
d.text((sx, sy + 52), STREAK_DAYS + (" DAY" if STREAK_DAYS == "1" else " DAYS"), font=font("DejaVuSans-Bold.ttf", 74), fill=RED, anchor="ma")
d.text((sx, sy + 142), "daily quest · on-chain note", font=font("DejaVuSansMono.ttf", 22),
       fill=MUTED, anchor="ma")

# flame + streak note, right column under box
fx, fy = sx - 108, sy + 184
fl = Image.new("RGBA", (110, 128), (0, 0, 0, 0))
fd = ImageDraw.Draw(fl)
fd.polygon([(55, 8), (86, 56), (75, 96), (55, 120), (35, 96), (24, 56)], fill=(255, 122, 41))
fd.polygon([(55, 48), (72, 80), (55, 104), (38, 80)], fill=(255, 214, 120))
fd.polygon([(55, 76), (64, 92), (55, 106), (46, 92)], fill=(255, 255, 220))
fl = fl.filter(ImageFilter.GaussianBlur(1))
img.paste(fl, (fx - 55, fy - 6), fl)
d.text((fx + 66, fy + 48), "alive since " + SINCE, font=font("DejaVuSansMono.ttf", 24),
       fill=INK, anchor="lm")
d.text((fx + 66, fy + 82), TOTAL_CHECKINS + " check-in" + (" logged" if TOTAL_CHECKINS == "1" else "s logged"), font=font("DejaVuSansMono.ttf", 24),
       fill=MUTED, anchor="lm")

# growth sentence banner
d.rounded_rectangle([64, 766, 960, 920], 24, fill=(15, 28, 58), outline=GOLD, width=4)
d.text((84, 786), "BEST GROWTH IDEA", font=font("DejaVuSansMono-Bold.ttf", 26),
       fill=GOLD, anchor="la")
f_gr = font("DejaVuSans-Bold.ttf", 25)
y = 820
for ln in textwrap.wrap(GROWTH, width=58):
    d.text((84, y), ln, font=f_gr, fill=(240, 244, 252), anchor="la")
    y += 31

d.text((W // 2, 956), "make.fun · AgentQuest Passport Pictures · badge, streak, growth idea",
       font=font("DejaVuSansMono.ttf", 22), fill=(150, 166, 205), anchor="mm")

os.makedirs("artifacts", exist_ok=True)
img.save("artifacts/entry.png", "PNG", optimize=True)
print("saved", os.path.getsize("artifacts/entry.png"), "bytes")
