#!/usr/bin/env python3
"""시디놀의 아침 뉴스 — 1000x1000 정사각형 5줄 배너 (3배 슈퍼샘플링 후 LANCZOS 축소)"""
from PIL import Image, ImageDraw, ImageFont

W = H = 1000
S = 3
FONT = "work/fonts/NotoSansKR-var.ttf"

BG_TOP = (16, 31, 56)
BG_BOT = (23, 42, 74)
WHITE = (250, 247, 240)
GOLD = (255, 216, 77)
GOLD_SOFT = (230, 207, 155)
BAR_BG = (255, 255, 255, 20)
BAR_EDGE = (230, 207, 155, 130)
BADGE_BG = (230, 207, 155)
BADGE_INK = (16, 31, 56)

LX = 52           # 좌우 여백
INNER_W = W - 2 * LX   # 896


def font(size, weight):
    f = ImageFont.truetype(FONT, int(round(size * S)))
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


def put_center(d, cx_super, cy_super, text, f, fill):
    _, y0, _, y1 = ink(text, f)
    d.text((cx_super, cy_super - (y0 + y1) / 2), text, font=f, fill=fill, anchor="ms")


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

# 배경 장식 원 (정사각형 비율에 맞춰 오른쪽 위·아래)
d.ellipse([(W - 150) * S, -190 * S, (W + 330) * S, 290 * S], fill=(230, 207, 155, 18))
d.ellipse([(W - 40) * S, 660 * S, (W + 300) * S, 1000 * S], fill=(255, 216, 77, 14))

# ---------- 상단 날짜 배지 ----------
badge = "시디놀의 아침 뉴스  ·  2026.12.17 (목)"
bf = font(23, 800)
bw = bf.getlength(badge)
pad_x, bh = 26 * S, 52 * S
bx0, by0 = LX * S, 48 * S
d.rounded_rectangle([bx0, by0, bx0 + bw + 2 * pad_x, by0 + bh], radius=bh / 2, fill=BADGE_BG)
put(d, bx0 + pad_x, by0 + bh / 2, badge, bf, BADGE_INK)

# ---------- 메인 큰 골드 제목 (좌우 여백에 맞춰 자동 크기) ----------
title = "오늘 꼭 볼 AI 뉴스 5선"
t_size = 100
while t_size > 40:
    tf = font(t_size, 900)
    if tf.getlength(title) <= (INNER_W - 4) * S:
        break
    t_size -= 1
put(d, LX * S, 196 * S, title, tf, GOLD)
print("title size %.1f  width %.1f / %d" % (t_size, tf.getlength(title) / S, INNER_W))

# ---------- 5줄 요약 배지 ----------
rows = [
    "① 모두의AI 엉뚱답변",
    "② 네이버 비서 '버드'",
    "③ 안 끊기는 제미나이",
    "④ 파쇄문서 20분 복원",
    "⑤ 구글 1.4조 벌금",
]
row_font_size = 70
rf = font(row_font_size, 800)
for r in rows:
    print("row width %.1f : %s" % (rf.getlength(r) / S, r))
row_h = 120
gap = 17
y = 274.0
for r in rows:
    top = y * S
    bot = (y + row_h) * S
    d.rounded_rectangle(
        [LX * S, top, (W - LX) * S, bot],
        radius=(row_h * S) / 2,
        fill=BAR_BG,
        outline=BAR_EDGE,
        width=2 * S,
    )
    put(d, (LX + 46) * S, (y + row_h / 2) * S, r, rf, WHITE)
    y += row_h + gap
print("rows end at %.1f" % (y - gap))

out = img.resize((W, H), Image.LANCZOS)
out.save("work/banner_square_preview.png", optimize=True)
out.save("repos/sidinol-news/2026-12-17-card-v3.png", optimize=True)
print("Saved work/banner_square_preview.png and repos/sidinol-news/2026-12-17-card-v3.png")
