# Columbina · Dove Beneath the Moon

An unofficial fan theme for DeepSeek Harness built around Columbina from Genshin Impact.
Light "Moonlight" and dark "Nightfall" palettes, wallpapers across the GUI, and dedicated
tuning for the **plugin market panel**.

![New session · Moonlight](docs/preview-empty-light.png)
![New session · Nightfall](docs/preview-empty-dark.png)
![Conversation · Moonlight](docs/preview-light.png)
![Dark](docs/preview-dark.png)

## Highlights

- Two complete palettes that follow Settings → Appearance (light / dark / system).
- **Un-veiled artwork on a blank session**: the new-session page drops the soft veil and shows the wallpaper as-is, with solid composer and cards. The window base stays translucent on purpose: on Windows the whole frame reuses the sidebar token, so an opaque sidebar would cover the artwork entirely. Starting a conversation brings the veil and translucent panels back.
- Local wallpapers only: no network requests, no external image hosts.
- Market panel: opaque dialog surface, `--dshm-sticky-bg` / `--dshm-stuck-bg` for the sticky
  toolbar rows, and all 27 design tokens the market consumes are covered.
- WCAG AA contrast for body, secondary and link text against the actual wallpapers in both modes.
- Fully reversible: disabling the plugin removes its overlay layer and stylesheet; it does not
  write settings or localStorage, and it does not touch your fonts or product icons.

## Install

**From the plugin market (recommended).** Open **Plugins → Market → Themes**, find
*Columbina - Dove Beneath the Moon*, install, and restart DSH when prompted. The market
pins this repository to an exact commit.

**From the command line.**

```sh
dsh plugin add github:xiaozunxi/dsh-columbina-theme
```

The bare specifier resolves through `git`, so have Git on your PATH. The plugin market
installs a commit-pinned tarball instead and does not need it.

**For development**, link a checkout instead of installing a copy: open **Plugins → Add
plugin** and enter `link:<path-to-your-checkout>`, or run `scripts/install-local.ps1` on
Windows (it backs up the desktop profile and runs `pnpm install`).

Uninstall: disable the theme under **Plugins**, then remove the package from the market's
**Installed** tab — or run `scripts/uninstall-local.ps1` for a linked development copy.

## Preview without installing

Open `preview/index.html` and use the bottom-left switcher, or look at the PNGs under `docs/`.

## Notes

- Requires DSH 0.2.2+ (`ctx.theme.overrideTokens` and the package-asset route).
- The market's **Themes** tab only lists entries from public registries; a locally installed theme
  appears under **Installed** and applies globally once enabled.
- Artwork is © HoYoverse / miHoYo and used for a personal, non-commercial fan theme. See
  [docs/ART.md](docs/ART.md) and [NOTICE.md](NOTICE.md).
