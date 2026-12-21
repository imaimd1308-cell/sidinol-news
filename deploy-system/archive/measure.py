from PIL import ImageFont
F='work/fonts/NotoSansKR-var.ttf'
def font(sz,w):
    f=ImageFont.truetype(F,sz)
    f.set_variation_by_axes([w])
    return f
items=["파쇄기 문서 4장, AI가 20분 만에 복원",
"\"100m 세차장 걸어갈까?\" 모두의 AI 3사 오답",
"대신 전화·KTX 예매…직접 써본 '모두의 AI' 명암",
"구글 '제미나이 에이전트' 한국 포함 무료 출시",
"오픈AI '스카이다이브', 말로 컴퓨터 직접 조작"]
for sz in (30,29,28,27,26):
    f=font(sz,600)
    print(sz,[round(f.getlength(t)) for t in items])
fk=font(19,600)
print('badge',fk.getlength("DAILY AI BRIEF · 2026.12.16 (수)"))
