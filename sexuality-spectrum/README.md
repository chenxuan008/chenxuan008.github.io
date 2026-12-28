# 性取向光谱测试 · Sexuality Spectrum Test

一个参考 arealme 类测试站思路、但内容与视觉完全原创的 18 题自测页。
**题库、权重、结果文案全部写在 Python 里**，网页由 Python 生成，纯静态托管在 GitHub Pages。

在线体验：https://chenxuan008.github.io/sexuality-spectrum/

## 目录结构

```
sexuality-spectrum/
├── index.html          # 由 build.py 生成，GitHub Pages 的入口（请勿手改）
├── src/
│   ├── quiz_core.py    # 唯一数据源：18 道题、五维权重、结果文案、计分函数
│   ├── build.py        # 生成 index.html（HTML 模板 + CSS + 交互脚本都在这里）
│   └── cli.py          # 终端版，在命令行里做完 18 题
└── README.md
```

## 本地跑起来

```bash
cd src
python build.py            # 生成 dist/index.html（约 37 KB）
python -m http.server 8000 # 打开 http://localhost:8000/dist/index.html
```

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
- 改配色、版式、交互：改 `src/build.py` 里的 `CSS` / `APP_JS` / `TEMPLATE`，重新生成。

## 说明

本测试仅供娱乐与自我探索，不构成心理、医学或任何形式的诊断。
所有作答只在浏览器内存中计算，不上传、不记录、不留痕。面向 20 岁以上成年人。
