#!/usr/bin/env python3
"""시디놀의 아침 뉴스 — 1200x630 큰 제목 배너형 OG 시안 (3배 슈퍼샘플링 후 축소)"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1200, 630
S = 3
FONT = "work/fonts/NotoSansKR-var.ttf"

BG_TOP = (16, 31, 56)
BG_BOT = (23, 42, 74)
WHITE = (250, 247, 240)
GOLD = (255, 216, 77)
GOLD_SOFT = (230, 207, 155)
CHIP_BG = (255, 255, 255, 22)
CHIP_EDGE = (230, 207, 155, 120)
BADGE_BG = (230, 207, 155)
BADGE_INK = (16, 31, 56)

LX = 76


def font(size, weight):
    f = ImageFont.truetype(FONT, size * S)
    f.set_variation_by_axes([weight])
    return f


def ink(text, f):
    return f.getbbox(text, anchor="ls")


def baseline_for(cy_super, text, f):
    _, y0, _, y1 = ink(text, f)
    return cy_super - (y0 + y1) / 2


def put(d, x_super, cy_super, text, f, fill):
    base = baseline_for(cy_super, text, f)
    x0 = ink(text, f)[0]
    d.text((x_super - x0, base), text, font=f, fill=fill, anchor="ls")


def gradient(size, top, bottom):
    w, h = size
    strip = Image.new("RGB", (1, h))
    sd = ImageDraw.Draw(strip)
    for y in range(h):
        t = y / max(1, h - 1)
        sd.point((0, y), tuple(round(top[i] + (bottom[i] - top[i]) * t) for i in range(3)))
    return strip.resize((w, h), Image.BILINEAR)


img = gradient((W * S, H * S), BG_TOP, BG_BOT).convert("RGB")
d = ImageDraw.Draw(img, "RGBA")

# 배경 장식 원
d.ellipse([(W - 220) * S, -180 * S, (W + 260) * S, 300 * S], fill=(230, 207, 155, 20))
d.ellipse([(W - 100) * S, 260 * S, (W + 200) * S, 560 * S], fill=(255, 216, 77, 16))

# 상단 배지
badge = "시디놀의 아침 뉴스  ·  2026.12.16 (수)"
bf = font(24, 800)
bw = bf.getlength(badge)
pad_x, bh = 26 * S, 50 * S
bx0, by0 = LX * S, 68 * S
d.rounded_rectangle([bx0, by0, bx0 + bw + 2 * pad_x, by0 + bh], radius=bh / 2, fill=BADGE_BG)
put(d, bx0 + pad_x, by0 + bh / 2, badge, bf, BADGE_INK)

# 메인 큰 제목 2줄
f1 = font(78, 900)
f2 = font(78, 900)
put(d, LX * S, 232 * S, "파쇄 문서 20분 복원!", f1, GOLD)
put(d, LX * S, 344 * S, "오늘 꼭 볼 AI 뉴스 5선", f2, WHITE)

# 하단 키워드 칩 3개
tags = ["#모두의AI", "#제미나이무료", "#스카이다이브"]
tf = font(26, 700)
cx = LX * S
cy = 492 * S
th = 56 * S
for t in tags:
    tw = tf.getlength(t)
    tpad = 24 * S
    d.rounded_rectangle([cx, cy - th / 2, cx + tw + 2 * tpad, cy + th / 2], radius=th / 2, fill=CHIP_BG, outline=CHIP_EDGE, width=2 * S)
    put(d, cx + tpad, cy, t, tf, WHITE)
    cx += tw + 2 * tpad + 18 * S

out = img.resize((W, H), Image.LANCZOS)
out.save("work/banner-preview.png", optimize=True)
out.save("repos/sidinol-news/2026-12-16-card.png", optimize=True)
print("Saved work/banner-preview.png and repos/sidinol-news/2026-12-16-card.png")
