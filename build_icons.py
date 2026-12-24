"""生成《帝国扩张》桌面与移动端应用图标。"""
import os
from PIL import Image, ImageDraw

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "icons")
os.makedirs(OUT, exist_ok=True)
S = 1024

img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
d = ImageDraw.Draw(img)

# 圆角深蓝渐变底
mask = Image.new("L", (S, S), 0)
ImageDraw.Draw(mask).rounded_rectangle((0, 0, S - 1, S - 1), radius=220, fill=255)
bg = Image.new("RGBA", (S, S))
bd = ImageDraw.Draw(bg)
for y in range(S):
    t = y / (S - 1)
    r = int(30 + (15 - 30) * t)
    g = int(58 + (23 - 58) * t)
    b = int(95 + (42 - 95) * t)
    bd.line([(0, y), (S, y)], fill=(r, g, b, 255))
img.paste(bg, (0, 0), mask)
d = ImageDraw.Draw(img)

# 金色外框
d.rounded_rectangle((42, 42, S - 43, S - 43), radius=190, outline=(245, 196, 81, 160), width=10)

gold = (250, 204, 104, 255)
gold_hi = (255, 227, 158, 255)
gold_dark = (205, 148, 52, 255)
shadow = (8, 15, 30, 140)

# 地面阴影
d.ellipse((180, 770, 844, 845), fill=shadow)

# 城堡主体（带轻微投影）
def castle(offset, color, hi, dark):
    ox, oy = offset
    # 主城墙
    d.rounded_rectangle((250 + ox, 520 + oy, 774 + ox, 770 + oy), radius=14, fill=color)
    # 城垛
    for x in range(250, 774, 74):
        d.rectangle((x + ox, 488 + oy, x + 48 + ox, 528 + oy), fill=color)
    # 左右塔楼
    for tx in (205, 769):
        d.rectangle((tx + ox, 345 + oy, tx + 110 + ox, 770 + oy), fill=color)
        for cx in range(tx - 4, tx + 114, 30):
            d.polygon([(cx + ox, 345 + oy), (cx + 15 + ox, 305 + oy), (cx + 30 + ox, 345 + oy)], fill=hi)
        d.rectangle((tx + 34 + ox, 410 + oy, tx + 76 + ox, 486 + oy), fill=dark)
    # 中央高塔
    d.rectangle((440 + ox, 275 + oy, 584 + ox, 770 + oy), fill=color)
    for cx in range(435, 589, 36):
        d.polygon([(cx + ox, 275 + oy), (cx + 18 + ox, 230 + oy), (cx + 36 + ox, 275 + oy)], fill=hi)
    d.rectangle((484 + ox, 336 + oy, 540 + ox, 412 + oy), fill=dark)
    # 城门
    d.pieslice((430 + ox, 610 + oy, 594 + ox, 830 + oy), 180, 360, fill=dark)
    d.rectangle((430 + ox, 700 + oy, 594 + ox, 770 + oy), fill=dark)
    # 城墙高光边
    d.line([(250 + ox, 530 + oy), (774 + ox, 530 + oy)], fill=hi, width=8)

castle((8, 10), (10, 16, 30, 110), (10, 16, 30, 110), (10, 16, 30, 110))
castle((0, 0), gold, gold_hi, gold_dark)

# 顶部皇冠
crown = [(400, 178), (432, 112), (480, 152), (512, 88), (544, 152), (592, 112), (624, 178)]
d.polygon(crown, fill=(239, 92, 84, 255))
d.rectangle((400, 172, 624, 202), fill=(220, 70, 66, 255))
for cx, cy in ((432, 112), (512, 88), (592, 112)):
    d.ellipse((cx - 11, cy - 11, cx + 11, cy + 11), fill=gold_hi)

# 左右旗帜
for fx, fc in ((335, (59, 130, 246, 255)), (689, (239, 92, 84, 255))):
    d.line([(fx, 405), (fx, 265)], fill=gold_hi, width=9)
    d.polygon([(fx + 4, 268), (fx + 96, 292), (fx + 4, 322)], fill=fc)

img.save(os.path.join(OUT, "icon-1024.png"))
for sz in (512, 256, 192, 128, 64, 48, 32, 16):
    img.resize((sz, sz), Image.Resampling.LANCZOS).save(os.path.join(OUT, f"icon-{sz}.png"))

# Windows ICO（含多尺寸）
ico_sizes = [(16, 16), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)]
img.resize((256, 256), Image.Resampling.LANCZOS).save(
    os.path.join(OUT, "icon.ico"), format="ICO", sizes=ico_sizes
)
print("icons generated:", sorted(os.listdir(OUT)))
