"""配置 Android 工程的图标、启动屏与国内构建镜像。"""
import glob
import os
import shutil
from PIL import Image, ImageDraw

PKG = os.path.dirname(os.path.abspath(__file__))
ICON = os.path.join(PKG, "icons", "icon-1024.png")
RES = os.path.join(PKG, "mobile", "android", "app", "src", "main", "res")
AND = os.path.join(PKG, "mobile", "android")

src = Image.open(ICON).convert("RGBA")
DENS = [
    ("mdpi", 48, 1), ("hdpi", 72, 1.5), ("xhdpi", 96, 2),
    ("xxhdpi", 144, 3), ("xxxhdpi", 192, 4),
]

# 传统启动器图标（方形 + 圆形）
for name, base, _ in DENS:
    sz = base * 3  # 高分辨率源，保证清晰
    im = src.resize((sz, sz), Image.Resampling.LANCZOS)
    d = os.path.join(RES, "mipmap-" + name)
    im.save(os.path.join(d, "ic_launcher.png"))
    mask = Image.new("L", (sz, sz), 0)
    ImageDraw.Draw(mask).ellipse((0, 0, sz - 1, sz - 1), fill=255)
    circ = Image.new("RGBA", (sz, sz), (0, 0, 0, 0))
    circ.paste(im, (0, 0), mask)
    circ.save(os.path.join(d, "ic_launcher_round.png"))
    # Adaptive foreground：108dp 画布，安全区 72dp 居中
    fg_sz = int(108 * (base / 48))
    fg = Image.new("RGBA", (fg_sz, fg_sz), (0, 0, 0, 0))
    safe = int(fg_sz * 72 / 108)
    inner = src.resize((safe, safe), Image.Resampling.LANCZOS)
    fg.paste(inner, ((fg_sz - safe) // 2, (fg_sz - safe) // 2), inner)
    fg.save(os.path.join(d, "ic_launcher_foreground.png"))

# 纯深蓝 adaptive 背景，与图标底色一致
bg_xml = '''<?xml version="1.0" encoding="utf-8"?>
<vector xmlns:android="http://schemas.android.com/apk/res/android"
    android:width="108dp"
    android:height="108dp"
    android:viewportHeight="108"
    android:viewportWidth="108">
    <path android:fillColor="#1e3a5f" android:pathData="M0,0h108v108h-108z" />
</vector>
'''
with open(os.path.join(RES, "drawable", "ic_launcher_background.xml"), "w", encoding="utf-8") as f:
    f.write(bg_xml)

# 启动屏：深蓝底 + 居中应用图标
for path in glob.glob(os.path.join(RES, "drawable*", "splash.png")):
    old = Image.open(path).convert("RGB")
    w, h = old.size
    canvas = Image.new("RGB", (w, h), (20, 36, 60))
    side = int(min(w, h) * 0.42)
    logo = src.resize((side, side), Image.Resampling.LANCZOS)
    canvas.paste(logo, ((w - side) // 2, (h - side) // 2), logo)
    canvas.save(path)

# Gradle 镜像
wrapper = os.path.join(AND, "gradle", "wrapper", "gradle-wrapper.properties")
s = open(wrapper, encoding="utf-8").read()
s = s.replace("https\\://services.gradle.org/distributions/gradle-8.11.1-all.zip",
              "https\\://mirrors.cloud.tencent.com/gradle/gradle-8.11.1-all.zip")
open(wrapper, "w", encoding="utf-8").write(s)

root_gradle = os.path.join(AND, "build.gradle")
s = open(root_gradle, encoding="utf-8").read()
mirrors = """        maven { url 'https://maven.aliyun.com/repository/google' }
        maven { url 'https://maven.aliyun.com/repository/central' }
        maven { url 'https://maven.aliyun.com/repository/gradle-plugin' }
"""
s = s.replace("    repositories {\n        google()\n        mavenCentral()\n    }",
              "    repositories {\n" + mirrors + "        google()\n        mavenCentral()\n    }")
s = s.replace("allprojects {\n    repositories {\n        google()\n        mavenCentral()\n    }\n}",
              "allprojects {\n    repositories {\n" + mirrors + "        google()\n        mavenCentral()\n    }\n}")
open(root_gradle, "w", encoding="utf-8").write(s)
print("android configured; mirrors in build.gradle:", s.count("maven.aliyun.com"))
