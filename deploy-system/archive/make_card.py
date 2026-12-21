#!/usr/bin/env python3
"""시디놀의 아침 뉴스 — 1200x630 OG 카드 생성 (3배 슈퍼샘플링 후 축소)

좌표 단위: 모두 슈퍼샘플 픽셀(S배). 텍스트 길이/잉크박스도 폰트가 S배 크기로
만들어지므로 그대로 슈퍼샘플 단위이며, 기하 좌표만 S를 곱해 쓴다.
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1200, 630
S = 3
FONT = "work/fonts/NotoSansKR-var.ttf"

INK = (23, 24, 28)
PURPLE = (76, 63, 177)
PURPLE_LT = (124, 109, 226)
SOFT = (237, 232, 255)
LINE = (219, 214, 202)
URL_GRAY = (146, 139, 126)
PAPER_TOP = (251, 249, 244)
PAPER_BOT = (242, 239, 230)

LX, RX = 68, W - 68


def font(size, weight):
    f = ImageFont.truetype(FONT, size * S)
    f.set_variation_by_axes([weight])
    return f


def ink(text, f):
    return f.getbbox(text, anchor="ls")


def baseline_for(cy_super, text, f):
    _, y0, _, y1 = ink(text, f)
    return cy_super - (y0 + y1) / 2


def put(d, x_super, cy_super, text, f, fill, align="left"):
    base = baseline_for(cy_super, text, f)
    if align == "left":
        x0 = ink(text, f)[0]
        d.text((x_super - x0, base), text, font=f, fill=fill, anchor="ls")
    elif align == "right":
        d.text((x_super, base), text, font=f, fill=fill, anchor="rs")
    else:  # center on x
        d.text((x_super, base), text, font=f, fill=fill, anchor="ms")


def gradient(size, top, bottom):
    w, h = size
    strip = Image.new("RGB", (1, h))
    sd = ImageDraw.Draw(strip)
    for y in range(h):
        t = y / max(1, h - 1)
        sd.point((0, y), tuple(round(top[i] + (bottom[i] - top[i]) * t) for i in range(3)))
    return strip.resize((w, h), Image.BILINEAR)


img = gradient((W * S, H * S), PAPER_TOP, PAPER_BOT).convert("RGB")
d = ImageDraw.Draw(img, "RGBA")

# 배경 장식 — 우상단 옅은 원
d.ellipse([(W - 130) * S, -240 * S, (W + 270) * S, 160 * S], fill=(76, 63, 177, 14))
d.ellipse([(W - 40) * S, -120 * S, (W + 170) * S, 90 * S], fill=(76, 63, 177, 10))

# 상단 그라데이션 스트립
img.paste(gradient((W * S, 9 * S), PURPLE, PURPLE_LT), (0, 0))

# ---------- 배지 ----------
badge = "DAILY AI BRIEF   \u00b7   2026.12.16 (수)"
bf = font(18, 600)
bw = bf.getlength(badge)          # 슈퍼샘플 단위
pad_x, bh = 22 * S, 40 * S
by0 = 54 * S
bx0 = LX * S
d.rounded_rectangle([bx0, by0, bx0 + bw + 2 * pad_x, by0 + bh], radius=bh / 2, fill=SOFT)
put(d, bx0 + pad_x, by0 + bh / 2, badge, bf, PURPLE)

# ---------- 제목 ----------
tf = font(48, 800)
put(d, LX * S, 137 * S, "시디놀의 아침 뉴스", tf, INK)

# ---------- 구분선 ----------
d.line([LX * S, 190 * S, RX * S, 190 * S], fill=LINE, width=round(1.4 * S))

# ---------- 5개 항목 ----------
items = [
    "파쇄기 문서 4장, AI가 20분 만에 복원",
    "\u201c100m 세차장 걸어갈까?\u201d 모두의 AI 3사 오답",
    "대신 전화\u00b7KTX 예매\u2026직접 써본 \u2018모두의 AI\u2019 명암",
    "구글 \u2018제미나이 에이전트\u2019 한국 포함 무료 출시",
    "오픈AI \u2018스카이다이브\u2019, 말로 컴퓨터 직접 조작",
]
row_top, row_h = 212, 60
badge_w, badge_h = 44, 44
hx = (LX + badge_w + 22) * S
hf = font(34, 600)
max_w = (RX) * S - hx
for i, t in enumerate(items):
    assert hf.getlength(t) < max_w, (i, hf.getlength(t))
    cy = (row_top + i * row_h + row_h / 2) * S
    bx0 = LX * S
    d.rounded_rectangle([bx0, cy - badge_h * S / 2, bx0 + badge_w * S, cy + badge_h * S / 2],
                        radius=14 * S, fill=SOFT)
    put(d, bx0 + badge_w * S / 2, cy, str(i + 1), font(23, 700), PURPLE, align="center")
    put(d, hx, cy, t, hf, INK)

# ---------- 구분선 2 ----------
d.line([LX * S, 530 * S, RX * S, 530 * S], fill=LINE, width=round(1.4 * S))

# ---------- 하단 포인트 ----------
foot = "요약 \u00b7 원문 링크 전체 보기"
ff = font(21, 700)
fw = ff.getlength(foot)
arrow, gap, pad = 18 * S, 12 * S, 30 * S
ph = 50 * S
py0 = 553 * S
pill_r = (LX * S) + pad + fw + gap + arrow + pad
d.rounded_rectangle([LX * S, py0, pill_r, py0 + ph], radius=ph / 2, fill=PURPLE)
put(d, LX * S + pad, py0 + ph / 2, foot, ff, (255, 255, 255))
# 화살표
ax = LX * S + pad + fw + gap
acy = py0 + ph / 2
aw = round(2.8 * S)
d.line([ax, acy, ax + arrow, acy], fill=(255, 255, 255), width=aw)
d.line([ax + arrow * 0.62, acy - 7.5 * S, ax + arrow, acy], fill=(255, 255, 255), width=aw)
d.line([ax + arrow * 0.62, acy + 7.5 * S, ax + arrow, acy], fill=(255, 255, 255), width=aw)

# 오른쪽 작은 주소
put(d, RX * S, acy, "imaimd1308-cell.github.io/sidinol-news", font(16, 500), URL_GRAY,
    align="right")

out = img.resize((W, H), Image.LANCZOS)
out.save("repos/sidinol-news/2026-12-16-card.png", optimize=True)
print("saved", out.size, out.mode)
print("max headline width / limit:", max(hf.getlength(t) for t in items) / S, "/", max_w / S)
