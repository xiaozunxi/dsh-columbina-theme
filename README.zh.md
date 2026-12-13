# 哥伦比娅 · 月下白鸽

DeepSeek Harness 的非官方同人主题：原神「少女」哥伦比娅（Columbina）。  
月白 / 夜蓝双模式，全界面壁纸与配色，并针对 **插件市场面板** 做了吸顶栏与可读性适配。

![新会话·月白](docs/preview-empty-light.png)
![新会话·夜蓝](docs/preview-empty-dark.png)
![浅色对话](docs/preview-light.png)
![深色界面](docs/preview-dark.png)

## 特性

- **双模式**：跟随「设置 → 外观」的浅色 / 深色 / 系统，月白与夜蓝两套配色各自完整。
- **新会话页不压暗壁纸**：空白新会话去掉壁纸上的柔光层，图片按原样显示；输入框与卡片转为实底。整窗底色仍保留半透明——Windows 桌面版的整窗底色复用侧栏令牌，侧栏一旦不透明就会把壁纸整张盖掉。进入对话后自动恢复柔光与半透明面板。
- **动态壁纸**：月白为水面微光与漂浮花瓣，夜蓝取自官方 PV「存于何处」的雪夜镜头；本地 WebP 动图，不联网。骨灰/省电模式（`prefers-reduced-motion`）自动退回静态图。
- **插件市场适配**：面板底色改为不透明，列表吸顶栏使用 `--dshm-sticky-bg` / `--dshm-stuck-bg`，滚动时不会和壁纸糊在一起；市场消费的 27 个设计令牌全部覆盖。
- **可读性优先**：正文、次要文字、链接、状态色在两种模式的实际壁纸叠加后均达到 WCAG AA；卡片、输入框保持半透明但足够遮住壁纸。
- **随时可关**：主题通过覆盖层和一段自有样式生效，停用插件即恢复原生外观，不改任何设置、不写 localStorage。
- **不改字体、不换图标**：保留你现有的字号与字体选择。

## 安装

### 方式一：插件市场（推荐）

打开 **插件 → 插件市场 → 主题**，找到「哥伦比娅 · 月下白鸽」，安装后按提示重启 DSH。市场会把仓库钉到具体 commit。

### 方式二：命令行

```sh
dsh plugin add github:xiaozunxi/dsh-columbina-theme
```

### 方式三：本地开发

把仓库软链进 profile 而不是装一份拷贝：在 **插件 → 添加插件** 里填 `link:<你的仓库路径>`，或运行 `scripts/install-local.ps1`（会先备份 desktop profile 再 `pnpm install`）。

卸载：先在 **插件** 页停用主题，再到市场 **已安装** 里移除；本地 link 的开发副本可用 `scripts\uninstall-local.ps1`。

## 预览

不想安装也可以直接看静态预览：

- `preview/index.html`（浏览器打开，左下角切换月白/夜蓝、界面/发现/主题）
- `docs/preview-light.png`、`docs/preview-dark.png`、`docs/preview-market.png`、`docs/preview-themes.png`

## 说明

- 需要 DSH 0.2.2 及以上（依赖客户端的包资产路由与 `ctx.theme.overrideTokens`）。
- 主题只影响外观，不注册路由、不请求网络、不读取文件。
- 「插件市场 → 主题」Tab 只列公共注册表中的主题；本地安装的本主题会出现在 **已安装** 里，启用后全局生效。
- 图片版权与出处见 [docs/ART.md](docs/ART.md) 与 [NOTICE.md](NOTICE.md)：官方素材版权归米哈游所有，本主题仅供个人非商业使用。

## 文档

- [插件详情](docs/DETAIL.md)
- [图片出处与版权](docs/ART.md)
- [上架公共市场（可选）](docs/PUBLISH.md)
