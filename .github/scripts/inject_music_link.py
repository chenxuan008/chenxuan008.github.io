"""在下单页里注入「音乐官网」入口（幂等，重复执行无副作用）。

用法：python3 .github/scripts/inject_music_link.py index.html qianchen-audio/index.html
"""

import pathlib
import sys

MARK = "qc-music-entry"
BLOCK = (
    "<!-- qc-music-entry -->\n"
    '<a class="qc-music-entry" href="https://chenxuan008.github.io/music/" target="_blank" rel="noopener noreferrer"\n'
    '   style="display:flex;align-items:center;justify-content:center;gap:7px;margin:16px auto 0;max-width:420px;'
    "height:40px;padding:0 16px;border-radius:999px;border:1px solid rgba(46,230,200,.42);"
    "background:rgba(46,230,200,.12);color:#63efd8;font-size:12.5px;font-weight:700;text-decoration:none\">\n"
    "  🎧 前尘音频工作室 · 音乐官网 ↗\n"
    "</a>"
)


def inject(path):
    p = pathlib.Path(path)
    if not p.exists():
        print(f"skip (missing): {p}")
        return
    s = p.read_text(encoding="utf-8")
    if MARK in s:
        print(f"skip (already injected): {p}")
        return
    if "</footer>" in s:
        s = s.replace("</footer>", BLOCK + "\n</footer>", 1)
    elif "</body>" in s:
        s = s.replace("</body>", BLOCK + "\n</body>", 1)
    else:
        print(f"skip (no anchor): {p}")
        return
    p.write_text(s, encoding="utf-8")
    print(f"injected: {p}")


targets = sys.argv[1:] or ["index.html", "qianchen-audio/index.html"]
for t in targets:
    inject(t)
