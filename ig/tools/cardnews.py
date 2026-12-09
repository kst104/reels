#!/usr/bin/env python3
"""인스타 운영시키기 카드뉴스 생성기 (1080x1350 JPEG, 3D 캐릭터).

사용: python3 cardnews.py spec.json OUT_DIR
spec.json 예시:
{
 "channel": "잘.의.정.바",
 "cards": [
  {"type":"cover","kicker":"추운 날 밖에서 걷기 전","title":"이 3가지만\\n먼저 챙기세요","char":"pogeun"},
  {"type":"item","no":1,"title":"체감온도 확인","body":"너무 추운 날은 밖 대신 실내에서 걸어요.","char":"neuti"},
  {"type":"summary","title":"정리","items":["체감온도 확인","몸 먼저 데우기","젖은 옷 갈아입기"],"char":"doctor"}
 ],
 "source": "출처: 질병관리청 국가건강정보포털"
}
캐릭터: geongtae(겅태, 선글라스) doctor(닥터 온) boram gaon mongi kongi neuti pogeun
캐릭터 PNG는 같은 저장소 ig/characters/transparent/<이름>.png
규칙: 한 장에 한 가지 말, 큰 글자, 모든 장 같은 색·같은 캐릭터 체계, 표지에서 개수 약속.
글꼴: Black Han Sans, 나눔고딕 (SIL OFL, 이 폴더 fonts/)
"""
import json, os, sys
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
CHAR_DIR = os.path.join(HERE, '..', 'characters', 'transparent')
F_HEAD = os.path.join(HERE, 'fonts', 'BlackHanSans-Regular.ttf')
F_BOLD = os.path.join(HERE, 'fonts', 'NanumGothic-ExtraBold.ttf')
F_BODY = os.path.join(HERE, 'fonts', 'NanumGothic-Bold.ttf')
W, H = 1080, 1350
BG = (255, 246, 233); INK = (34, 30, 28); ACC = (240, 110, 40); SOFT = (255, 226, 196); MUTE = (120, 106, 96)

def font(p, s): return ImageFont.truetype(p, s)

def wrap(d, text, f, maxw):
    out = []
    for para in str(text).split('\n'):
        line = ''
        for ch in para:
            t = line + ch
            if d.textlength(t, font=f) <= maxw: line = t
            else:
                # 띄어쓰기 기준으로 끊기
                sp = line.rfind(' ')
                if sp > 0: out.append(line[:sp]); line = line[sp+1:] + ch
                else: out.append(line); line = ch
        out.append(line)
    return out

def draw_lines(d, xy, lines, f, fill, gap=1.25):
    x, y = xy
    for ln in lines:
        d.text((x, y), ln, font=f, fill=fill); y += int(f.size * gap)
    return y

def paste_char(img, name, h, anchor_xy):
    p = os.path.join(CHAR_DIR, f'{name}.png')
    if not name or not os.path.exists(p): return
    c = Image.open(p).convert('RGBA')
    bb = c.getbbox()
    if bb: c = c.crop(bb)
    c = c.resize((int(c.width * h / c.height), h), Image.LANCZOS)
    x, y = anchor_xy  # 오른쪽 아래 기준
    img.alpha_composite(c, (x - c.width, y - c.height))

def frame(spec, i, n):
    img = Image.new('RGBA', (W, H), BG + (255,))
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 96], fill=ACC)
    d.text((56, 24), spec.get('channel', ''), font=font(F_BOLD, 40), fill=(255, 255, 255))
    pg = f'{i+1} / {n}'; fp = font(F_BOLD, 34)
    d.text((W - 56 - d.textlength(pg, font=fp), 30), pg, font=fp, fill=(255, 255, 255))
    return img, d

def render(spec, out):
    os.makedirs(out, exist_ok=True)
    cards = spec['cards']; n = len(cards); paths = []
    for i, c in enumerate(cards):
        img, d = frame(spec, i, n); t = c.get('type', 'item')
        if t == 'cover':
            y = 190
            if c.get('kicker'):
                fk = font(F_BOLD, 56)
                y = draw_lines(d, (64, y), wrap(d, c['kicker'], fk, W - 128), fk, MUTE) + 24
            fh = font(F_HEAD, 120)
            y = draw_lines(d, (64, y), wrap(d, c['title'], fh, W - 128), fh, INK, 1.18)
            d.rectangle([64, y + 18, 64 + 220, y + 30], fill=ACC)
            paste_char(img, c.get('char'), 700, (W - 30, H - 70))
            if c.get('note'):
                fn = font(F_BODY, 34); d.text((64, H - 120), c['note'], font=fn, fill=MUTE)
        elif t == 'item':
            d.ellipse([64, 170, 64 + 170, 170 + 170], fill=ACC)
            fnum = font(F_HEAD, 120); s = str(c.get('no', ''))
            d.text((64 + 85 - d.textlength(s, font=fnum) / 2, 170 + 14), s, font=fnum, fill=(255, 255, 255))
            fh = font(F_HEAD, 96)
            y = draw_lines(d, (64, 390), wrap(d, c['title'], fh, W - 128), fh, INK, 1.18) + 30
            fb = font(F_BODY, 50)
            draw_lines(d, (64, y), wrap(d, c.get('body', ''), fb, W - 128 - 40), fb, INK, 1.45)
            paste_char(img, c.get('char'), 520, (W - 30, H - 40))
        elif t == 'summary':
            fh = font(F_HEAD, 100)
            y = draw_lines(d, (64, 180), wrap(d, c.get('title', '정리'), fh, W - 128), fh, INK) + 30
            fi = font(F_BOLD, 54)
            for k, it in enumerate(c.get('items', []), 1):
                d.rounded_rectangle([64, y, W - 64, y + 110], radius=24, fill=SOFT)
                d.text((100, y + 26), f'{k}. {it}', font=fi, fill=INK); y += 136
            fs = font(F_BOLD, 46)
            d.text((64, y + 20), c.get('cta', '저장해 두고 필요할 때 다시 보세요'), font=fs, fill=ACC)
            paste_char(img, c.get('char'), 460, (W - 30, H - 70))
        if spec.get('source') and i == n - 1:
            d.text((64, H - 60), spec['source'], font=font(F_BODY, 28), fill=MUTE)
        p = os.path.join(out, f'card{i+1}.jpg')
        img.convert('RGB').save(p, 'JPEG', quality=90, optimize=True); paths.append(p)
    return paths

if __name__ == '__main__':
    spec = json.load(open(sys.argv[1], encoding='utf-8'))
    for p in render(spec, sys.argv[2]): print(p)
