# 前尘音频工作室 · 站点

GitHub Pages 用户站点，承载「前尘音频工作室」的音乐官网与在线下单页。

## 在线地址

- 音乐官网：https://chenxuan008.github.io/music/
- 混音下单页（站点根）：https://chenxuan008.github.io/
- 下单页项目副本：https://chenxuan008.github.io/qianchen-audio/
- 下单页主仓库：https://github.com/chenxuan008/qianchen-audio

## 目录

- `music/index.html`：音乐官网（单文件，手改本文件即可，publish 工作流不会覆盖）
- `music/i18n.js`：基础三语文案（简体原文兜底 / 繁體 / 粵語，英文基线）
- `music/i18n-langs.js`：新增 16 语种词典（ja/ko/th/vi/id/ms/fil/es/fr/it/de/pt/nl/ru/pl/sv），页面默认英文并可下拉切换 20 语种
- `index.html`：下单页（由 publish 工作流从 `site.url` 拉取，请勿手改）
- `qianchen-audio/index.html`：下单页的项目页副本
- `site.url`：下单页源地址（每次更新只改这一行）
- `.github/scripts/inject_music_link.py`：向拉取后的下单页注入「音乐官网」入口（幂等）

## 相互跳转

- 音乐官网 → 混音下单页：页头「立即下单」、套餐卡片、作品试听、页脚下单入口与友情链接
- 混音下单页 → 音乐官网：页脚「🎧 前尘音频工作室 · 音乐官网」入口（由工作流自动注入）
- 两页 → GitHub：页头 GitHub 图标、页脚 GitHub 项目卡片

最近更新：2026-12-31 · 音乐官网与混音下单页均支持 20 语种切换（默认英文，顶栏地球按钮）；下单页的 toast / 表单校验 / 优惠券提示语，以及查订单页、发票卡片、修改建议、成品试听区也都跟随所选语言。

> 发布说明：`music/` 目录由 `.github/workflows/sync-music.yml` 从 CDN 短链拉取后提交；改语种词典后需要重拉 index.html / i18n.js / i18n-langs.js 三件套。
>
> 下单页发布后若 GitHub Pages 未自动重建（bot 提交不触发），在 README 里推一次小改动即可触发重建。
