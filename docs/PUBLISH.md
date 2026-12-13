# 上架公共插件市场（可选）

当前包可以直接本地安装。要让 `dshmarket` 的「主题」Tab 识别并展示它，需要把包发布到一个
公共 Git 仓库，并让注册表（awesome-dsh-plugin）收录、分类为 `theme`。

## 1. 先处理版权

公共发布物不应包含米哈游官方图。请把 `lib/assets/*.webp` 换成你有权使用的同人图（取得作者授权），
并在 README / ART 中保留署名。否则建议只保留本地自用版本。

## 2. 仓库结构

```
dsh-columbina-theme/
  package.json        # 名称改成你的 npm scope，例如 @yourname/dsh-columbina-theme
  skin.json           # id / name / preview，保持存在
  cordis.patch.yml
  index.js
  client.js
  lib/assets/*.webp
  docs/...
  README.md README.zh.md
```

`package.json` 需要保留：

```json
{
  "dsh": {
    "bundle": { "patch": "./cordis.patch.yml" },
    "client": { "platform": "web", "immediately": true, "inject": ["@deepseek-ai/dsh-client-ui-theme"] }
  },
  "exports": { "./assets/*": "./lib/assets/*" }
}
```

主题一旦被市场识别，启用/停用走的是 bundle 的 loader 行，互斥由市场自己维护；不要自己写
持久化开关，否则会和市场的主题切换打架。

## 3. 截图与图标

注册表只接受这些图床的截图（最多 6 张，栅格图、不能是 SVG）：

- `raw.githubusercontent.com`
- `user-images.githubusercontent.com`
- `camo.githubusercontent.com`
- `github.com`

把 `docs/preview-light.png`、`preview-dark.png`、`preview-market.png`、`preview-themes.png`
提交进仓库，条目里填 raw 直链。图标用 PNG（`icon` 字段），不要用 SVG。

## 4. 注册表条目草稿

```json
{
  "name": "@yourname/dsh-columbina-theme",
  "owner": "your-github-name",
  "url": "https://github.com/your-github-name/dsh-columbina-theme",
  "page": "https://github.com/your-github-name/dsh-columbina-theme",
  "category": "theme",
  "description": {
    "en": "Unofficial Genshin Impact Columbina fan theme with Moonlight and Nightfall palettes, local wallpapers and plugin-market tuning.",
    "zh": "原神哥伦比娅非官方同人主题：月白 / 夜蓝双模式、本地壁纸与插件市场适配。"
  },
  "install": "dsh plugin --profile web add github:your-github-name/dsh-columbina-theme",
  "screenshots": [
    "https://raw.githubusercontent.com/your-github-name/dsh-columbina-theme/HEAD/docs/preview-light.png"
  ],
  "icon": "https://raw.githubusercontent.com/your-github-name/dsh-columbina-theme/HEAD/docs/icon.png"
}
```

## 5. 提交

1. 在 `awesome-dsh-plugin` 仓库按 `contributing.md` 提交条目（或在其站点提交表单）。
2. 等待索引刷新，在 DSH 的「插件市场 → 主题」里确认出现、可安装、可切换。
3. 若走 npm，同步发布 `@yourname/dsh-columbina-theme@0.1.0`，条目里的 `install` 改成 npm 包名。

## 6. 市场面板的令牌约定（已经满足）

市场面板只用 `--dsw-alias-*` 令牌取色，类名是构建哈希。壁纸主题需要额外提供：

```css
[data-dsh-market-root] {
  --dshm-sticky-bg: /* 列表吸顶行底色 */;
  --dshm-stuck-bg:  /* 吸顶后的底色 */;
}
```

本包在 `client.js` 里已按浅 / 深两套写入，并给面板一个不透明底色，避免对话文字透出。
