# 前尘音频工作室 · 站点

GitHub Pages 用户站点，承载「前尘音频工作室」的音乐官网与在线下单页。

## 在线地址

- 音乐官网：https://chenxuan008.github.io/music/
- 混音下单页（站点根）：https://chenxuan008.github.io/
- 下单页项目副本：https://chenxuan008.github.io/qianchen-audio/
- 下单页主仓库：https://github.com/chenxuan008/qianchen-audio

## 目录

- `music/index.html`：音乐官网（单文件，手改本文件即可，publish 工作流不会覆盖）
- `index.html`：下单页（由 publish 工作流从 `site.url` 拉取，请勿手改）
- `qianchen-audio/index.html`：下单页的项目页副本
- `site.url`：下单页源地址（每次更新只改这一行）
- `.github/scripts/inject_music_link.py`：向拉取后的下单页注入「音乐官网」入口（幂等）

## 相互跳转

- 音乐官网 → 混音下单页：页头「立即下单」、套餐卡片、作品试听、页脚下单入口与友情链接
- 混音下单页 → 音乐官网：页脚「🎧 前尘音频工作室 · 音乐官网」入口（由工作流自动注入）
- 两页 → GitHub：页头 GitHub 图标、页脚 GitHub 项目卡片

最近更新：2026-12-31 · 新增音乐官网 `/music/`，并与下单页双向跳转。
