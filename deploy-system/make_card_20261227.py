#!/usr/bin/env python3
"""시디놀의 아침 뉴스 — 2026-12-27 브랜드 표지형 OG 카드 (1200x630)

베이스: work/og_bg_navy_gold.png (1200x630 비율 크롭·리사이즈)
+ rgba(10,22,40,125) 오버레이 + #c8a45d 5px 테두리
텍스트: SIDINOL MORNING AI BRIEF / 시디놀의 / 아침 AI 뉴스 / 날짜 알약 / 부제
폰트: /usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.ttf (굵기는 stroke로 보강)
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1200, 630
S = 3  # 슈퍼샘플 배율
FONT = "/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.ttf"

GOLD = (200, 164, 93)         # #c8a45d
GOLD_LIGHT = (230, 207, 155)  # #e6cf9b
NAVY = (10, 22, 40)           # #0a1628
IVORY = (250, 247, 240)

LX = 92


def font(size):
    return ImageFont.truetype(FONT, size * S)


def text_lm(d, x, cy, text, f, fill, stroke=0):
    """왼쪽 가운데 정렬(anchor=lm)."""
    d.text((x * S, cy * S), text, font=f, fill=fill, anchor="lm",
           stroke_width=stroke, stroke_fill=fill)


def text_tracked(d, x, cy, text, f, fill, tracking_em):
    """자간을 준 왼쪽 가운데 정렬."""
    step = tracking_em * f.size
    cur = x * S
    for ch in text:
        if ch.strip():
            d.text((cur, cy * S), ch, font=f, fill=fill, anchor="lm")
        cur += f.getlength(ch) + step


# ---------- 1. 베이스 배경 크롭·리사이즈 ----------
bg = Image.open("work/og_bg_navy_gold.png").convert("RGB")
bw, bh = bg.size
target = W / H
if bw / bh > target:
    nw = int(round(bh * target))
    x0 = (bw - nw) // 2
    bg = bg.crop((x0, 0, x0 + nw, bh))
else:
    nh = int(round(bw / target))
    y0 = (bh - nh) // 2
    bg = bg.crop((0, y0, bw, y0 + nh))
img = bg.resize((W * S, H * S), Image.LANCZOS).convert("RGB")

# ---------- 2. 어두운 네이비 오버레이 ----------
img = Image.alpha_composite(img.convert("RGBA"),
                            Image.new("RGBA", img.size, (10, 22, 40, 125)))
d = ImageDraw.Draw(img, "RGBA")

# ---------- 3. 텍스트 ----------
# 상단 작은 영문
text_tracked(d, LX, 90, "SIDINOL MORNING AI BRIEF", font(26), GOLD, 0.20)

# 큰 2줄 타이틀
text_lm(d, LX, 200, "시디놀의", font(92), IVORY, stroke=4)
text_lm(d, LX, 300, "아침 AI 뉴스", font(92), GOLD_LIGHT, stroke=4)

# 골드 알약 배지
badge = "2026. 12. 27 (일)"
bf = font(29)
bw_text = bf.getlength(badge) / S
pad_x, ph = 30, 60
py = 392
d.rounded_rectangle([LX * S, py * S, (LX + bw_text + 2 * pad_x) * S, (py + ph) * S],
                    radius=ph * S / 2, fill=GOLD_LIGHT)
text_lm(d, LX + pad_x, py + ph / 2, badge, bf, NAVY)

# 하단 부제
text_lm(d, LX, 520, "AI 에이전트 전문강사가 엄선한 오늘의 AI 소식 5선", font(30), IVORY)

# ---------- 4. 얇은 골드 테두리 ----------
bwpx = 5 * S
d.rectangle([bwpx / 2, bwpx / 2, W * S - bwpx / 2, H * S - bwpx / 2],
            outline=GOLD, width=int(bwpx))

out = img.convert("RGB").resize((W, H), Image.LANCZOS)
out.save("repos/sidinol-news/2026-12-27-card.png", optimize=True)
print("saved", out.size, out.mode)
