# 图片出处与处理

本主题只用官方 / 官方 PV 相关素材，按个人非商业同人作品使用。所有成品图都在
`lib/assets/` 内，运行时不会访问任何外部图床。

| 成品 | 来源 | 原始尺寸 | 处理 |
| --- | --- | --- | --- |
| `wallpaper-light.webp` | Bilibili 官方 PV「月之少女」相关画面（图片直链见下） | 2000×1252 | 水平构图保留、轻高斯模糊、象牙白罩色与左右边缘提亮、压暗四角、2560×1440、WebP q86 |
| `wallpaper-dark.webp` | Bilibili 官方 PV「存于何处」相关画面 | 1920×1080 | 轻微高斯模糊、整体压暗、上下与左右渐变、2560×1440、WebP q86 |
| `cover.webp` | Bilibili「哥伦比娅」角色 PV 画面 | 1920×1080 | 去黑边、16:10 裁切、压暗、叠加标题排版 |
| `portrait.webp` | 官方 PV 侧脸画面 | 2164×1217 | 9:12 裁切、轻微降饱和 |
| `icon.svg` | 原创线稿 | — | 月牙 + 白鸽，手写 SVG |

## 原始直链

- 浅色壁纸：`https://pic.rmb.bdstatic.com/bjh/news/87696a13cde4caf999237285cce6d4d2.jpeg`
- 深色壁纸：`https://i0.hdslb.com/bfs/archive/773ecab3d41985ad62a22972fa77f185ded6260b.jpg`
- 封面：`https://i0.hdslb.com/bfs/archive/0ce9576c8c62bbc1857d811bee64bcb3a2f8c3ef.jpg`
- 立绘：`https://i1.hdslb.com/bfs/archive/ca7f32131f93167b6667f87055efeb432b1cd725.jpg`

以上均为公开发布的宣传 / PV 画面，版权归 HoYoverse / miHoYo 所有。仓库与安装包不包含
未采用的候选图；候选筛选与加工由 `scripts/prepare-art.py` 完成（脚本内含同样的直链）。

## 动图来源

- `wallpaper-dark-anim.webp`：官方 PV「存于何处」（Bilibili BV1ZHiyBkExG）12–17s 雪夜镜头，去除右上角水印后调色、5 秒乒乓循环。
- `wallpaper-light-anim.webp`：以已调色的静态壁纸为底，做缓慢推近与漂浮花瓣/光点的程序化循环（现成公开动图中没有与这张图完全对应的版本）。

## 处理记录

- 所有成品去除 EXIF，转 WebP；壁纸压缩后单张 < 160 KB。
- 壁纸的罩色与暗角在图片内烘焙一次，客户端再用 CSS 渐变叠一次，避免某一层失效时文字直接落在亮部。
- 截图 `docs/preview-*.png` 由本地静态预览页在 1600×1000 下渲染，不含真实会话内容。
