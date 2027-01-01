# T.筱 · 音乐收藏馆

子目录项目页，线上地址：https://chenxuan008.github.io/xiao-music/

## 更新流程

1. 本地改 src/ 四件套后用 node build.js 生成成品 HTML。
2. 上传成品到 CDN，拿到短链。
3. 把短链写进本目录 `release.url`。
4. 工作流 `.github/workflows/xiao-music.yml` 会自动拉取短链内容写入 `index.html`。
5. **注意**：bot 提交不会触发 Pages 重建，必须再用真实账号推一次小提交（例如本 README）。

## 后台

访问 `#admin`，口令见交付说明。

功能：新增/编辑/上架下架、单首删除、勾选批量删除、↑ ↓ ⇧ 自定义排序（一次写入全部顺序）、音源 mp3 直接上传、导入导出、改口令。

- 前台通过 `pl_ver` 轮询（25 秒 + 窗口聚焦）自动同步后台的增删与排序。
- 音源上传走 Supabase Storage，bucket `pl-audio`（公开读、20MB 上限、仅 audio/*），写入需携带 `x-admin-token`（后台会话令牌），由数据库策略校验。

## 页脚

GitHub 项目卡 + © 2027 𝑇.筱🪶 · MUSIC ARCHIVE + 托管行 + 版权警示块（18 语种，声明前后端代码受《中华人民共和国著作权法》保护）。
