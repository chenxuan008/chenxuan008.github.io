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

最近更新：后台曲目列表支持单首删除与勾选批量删除（含全选、确认提示）。
