#!/usr/bin/env python3
"""
从 _assets/icon_1024.png 生成 quotes.app 的 icon.icns
- 源图：_assets/icon_1024.png（1024x1024 RGBA 透明底墨绿金引号图标）
- 调 sips 生成 .iconset 10 个标准尺寸，iconutil 转 ../icon.icns
"""
import os
import subprocess

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
SRC_PNG = os.path.join(SCRIPT_DIR, "icon_1024.png")
OUT_ICONSET = os.path.join(SCRIPT_DIR, "icon.iconset")
OUT_ICNS = os.path.join(os.path.dirname(SCRIPT_DIR), "icon.icns")


def make_icns():
    """用 sips 从 icon_1024.png 生成各尺寸 PNG，iconutil 转 .icns"""
    if not os.path.exists(SRC_PNG):
        raise FileNotFoundError(f"缺少源图标: {SRC_PNG}")

    if os.path.exists(OUT_ICONSET):
        subprocess.run(["rm", "-rf", OUT_ICONSET], check=False)
    os.makedirs(OUT_ICONSET)

    sizes = [
        (16, "icon_16x16.png"),
        (32, "icon_16x16@2x.png"),
        (32, "icon_32x32.png"),
        (64, "icon_32x32@2x.png"),
        (128, "icon_128x128.png"),
        (256, "icon_128x128@2x.png"),
        (256, "icon_256x256.png"),
        (512, "icon_256x256@2x.png"),
        (512, "icon_512x512.png"),
        (1024, "icon_512x512@2x.png"),
    ]
    for size, name in sizes:
        out = os.path.join(OUT_ICONSET, name)
        subprocess.run(
            ["sips", "-z", str(size), str(size), SRC_PNG, "--out", out],
            check=True,
            stdout=subprocess.DEVNULL,
        )

    subprocess.run(
        ["iconutil", "-c", "icns", OUT_ICONSET, "-o", OUT_ICNS],
        check=True,
    )
    print(f"✅ ICNS: {OUT_ICNS}")
    subprocess.run(["rm", "-rf", OUT_ICONSET], check=False)


if __name__ == "__main__":
    make_icns()
