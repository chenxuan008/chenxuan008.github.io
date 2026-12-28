# 性取向光谱测试 · Sexuality Spectrum Test

一个参考 arealme 类测试站思路、但内容与视觉完全原创的 18 题自测页。
**题库、权重、结果文案全部写在 Python 里**，网页由 Python 生成，纯静态托管在 GitHub Pages。

在线体验：https://chenxuan008.github.io/sexuality-spectrum/

页面底部挂有 GitHub 项目入口（点击 Octocat 图标或「打开项目」直达本目录源码），
并附站点二维码 `二维码.png`（由 `src/qrcode_card.py` 生成，可重新跑一次换新码）。

## 目录结构

```
sexuality-spectrum/
├── index.html          # 由 build.py 生成，GitHub Pages 的入口（请勿手改）
├── quiz-data.js        # 由 build.py 从 quiz_core.py 生成的题库数据（请勿手改）
├── 二维码.png          # 站点二维码，扫码直达在线页面
├── src/
│   ├── quiz_core.py    # 唯一数据源：18 道题、五维权重、结果文案、计分函数
│   ├── build.py        # 生成 index.html + quiz-data.js（CSS、交互、页脚入口都在这里）
│   ├── qrcode_card.py  # 生成二维码图片（需要 pip install qrcode pillow）
│   └── cli.py          # 终端版，在命令行里做完 18 题
└── README.md
```

## 本地跑起来

```bash
cd src
python build.py            # 生成 dist/index.html（约 28 KB）与 dist/quiz-data.js（约 12 KB）
python -m http.server 8000 # 打开 http://localhost:8000/dist/index.html
```

页面通过 `<script src="quiz-data.js">` 读取题库，所以 index.html 必须和 quiz-data.js 放在同一目录。

终端版不需要任何依赖：

```bash
cd src
python cli.py
```

## 计分逻辑

五个维度：异性恋 `het`、同性恋 `homo`、双性／泛性恋 `bi`、无性恋 `ace`、探索中 `q`。

每道题的每个选项给这五个维度加权（`quiz_core.QUESTIONS` 里的五元组），
累加后归一化成百分比并修正舍入误差，总和恒为 100。
得分最高者为主类型；若第一名与第二名只差 2 分以内，输出「双峰」标题。
光谱位置 = `(homo + bi × 0.5) / (het + homo + bi) × 100`，0 为异性端、100 为同性端。

网页里的 JS 是 `quiz_core.compute()` 的等价实现（静态页面只能在浏览器端算），
改题库时改 `quiz_core.py` 再 `python build.py`，两边数据永远同源。

## 改内容

- 改题目 / 选项 / 权重 / 结果文案：只改 `src/quiz_core.py`，重新 `python build.py`。
- 改配色、版式、交互、页脚：改 `src/build.py` 里的 `CSS` / `APP_JS` / `TEMPLATE`，重新生成。
- 换二维码：改 `src/qrcode_card.py` 里的 `URL` 后 `python qrcode_card.py`。

## 说明

本测试仅供娱乐与自我探索，不构成心理、医学或任何形式的诊断。
所有作答只在浏览器内存中计算，不上传、不记录、不留痕。面向 20 岁以上成年人。

以上信息仅供娱乐，切勿当真。
