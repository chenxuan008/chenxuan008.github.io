"""在下单页里注入「音乐官网」入口（幂等，重复执行无副作用）。

用法：python3 .github/scripts/inject_music_link.py index.html qianchen-audio/index.html
"""

import pathlib
import sys

MARK = "qc-music-entry"
BLOCK = (
    "<!-- qc-music-entry -->\n"
    '<a class="qc-music-entry" href="https://chenxuan008.github.io/music/" target="_blank" rel="noopener noreferrer"\n'
    '   style="display:flex;align-items:center;justify-content:center;gap:8px;margin:18px auto 0;max-width:420px;'
    "height:44px;padding:0 18px;border-radius:999px;"
    "background:linear-gradient(140deg,#7bf5df,#2ee6c8 60%,#14c4a8);color:#04120f;"
    "font-size:13px;font-weight:800;letter-spacing:.3px;text-decoration:none;"
    'box-shadow:0 14px 30px -18px rgba(46,230,200,.85)">\n'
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
