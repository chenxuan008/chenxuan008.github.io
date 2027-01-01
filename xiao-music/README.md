# 𝑇.筱🪶 · Music Archive（歌单站）

单文件歌单页，数据走 Supabase（项目 qgnokxtjftrhsjbfkftx），前端直连 PostgREST RPC，无 SDK 依赖。

- 线上地址：https://chenxuan008.github.io/xiao-music/
- 部署方式：`release.url` 存放成品页地址，push 该文件触发 `.github/workflows/xiao-music.yml` 拉取并写入 `xiao-music/index.html`
- 注意：工作流用 bot 身份提交，不会自动触发 Pages 重建，需再用真实账号推一次小提交
- 更新流程：重新上传成品页 → 改 `release.url` → push → 真实账号推小提交

本目录内容为构建产物，请勿直接手改 `index.html`。

更新记录：
- 2027-01-02 页脚改版：GitHub 项目卡 + 版权 + 托管行 + 后台入口（已去掉工作室官网按钮）
- 2027-01-02 点赞/收藏增加提示语，18 语种全部跟随当前语言
