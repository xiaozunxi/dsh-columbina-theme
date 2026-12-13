# 上架公共插件市场

本主题已经作为公共仓库发布，并在 awesome-dsh-plugin 注册表里提交了条目。

- 仓库：https://github.com/xiaozunxi/dsh-columbina-theme
- 注册表 PR：https://github.com/awesome-dsh-plugin/awesome-dsh-plugin/pull/22670
- 条目文件：`data/plugins/xiaozunxi__dsh-columbina-theme.yml`，分类 `theme`

## 安装方式

市场识别后：**插件 → 插件市场 → 主题** 里直接安装。

未合并前，也可以用市场或命令行按仓库安装：

```sh
dsh plugin add github:xiaozunxi/dsh-columbina-theme
```

裸 `github:` 规格通过 `git` 解析，需要本机有 Git；市场会把它钉到具体 commit 并用 tarball 安装，不需要 Git。

## 注册表条目的真实结构

注册表一个插件一个 YAML 文件（`data/plugins/<owner>__<repo>.yml`），只接受这些字段：

```yaml
url: https://github.com/xiaozunxi/dsh-columbina-theme
name: xiaozunxi/dsh-columbina-theme          # 链接文字，写成 owner/repo
category: theme
description:
  en: "英文一句，单行，句号结尾。"
  zh: "中文一句，单行。"
icon: https://raw.githubusercontent.com/xiaozunxi/dsh-columbina-theme/HEAD/docs/icon.png
```

- 只有 `description.en` 必填；描述里有 `": "` 必须加引号，否则 YAML 会当嵌套键。
- `icon` 只能是 GitHub 图床上的 png / jpg / jpeg / webp，不接受 SVG。
- 没有 `screenshots`、`page`、`install` 这些字段——截图是注册表站点自己探测的。
- 仓库 `package.json` 必须声明 `dsh.bundle`（只有 `dsh.client` 会被拒），旁边放 `cordis.patch.yml`。

## 提交与检查

1. 在 awesome-dsh-plugin 仓库加一个条目文件，对着 `contributing.md` 自查。
2. PR 的 `check` 会验证：条目字段、仓库存在且未归档、`package.json` 有 `dsh.bundle`、仓库至少创建满 1 天。
3. 合并后注册表索引刷新，市场的 **主题** Tab 才看得到。

## 版本与更新

市场按仓库最新 commit 更新；改完代码把 `package.json` / `skin.json` 的 `version` 一起 bump，
再把壁纸 URL 上的 `?v=` 加一，避免客户端拿到 immutable 缓存的旧图。

## 版权

官方素材版权归 HoYoverse / miHoYo，本仓库仅是非商业同人作品，见 [NOTICE.md](../NOTICE.md)。
商业化或再分发前请替换为有授权的同人图。
