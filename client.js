/**
 * Columbina · Dove Beneath the Moon — browser half.
 *
 * Applies the theme as an alias-token override layer (light/dark pairs follow
 * the Appearance setting) plus one owned stylesheet for the wallpaper, the
 * market panel's sticky surfaces, and the no-artwork fallback. Everything is
 * released when the bundle stops, so disabling the plugin restores the stock
 * look without a reload.
 */
window.__ModuleLoader__.load({
  id: '@local/dsh-columbina-theme',
  factory(require) {
    const SOURCE = '@local/dsh-columbina-theme'
    const STYLE_ID = 'dsh-columbina-theme-style'
    const ASSET_ROOT = 'plugins/@local/dsh-columbina-theme/assets'
    const LIGHT_ART = ASSET_ROOT + '/wallpaper-light-anim.webp?v=3'
    const LIGHT_STATIC = ASSET_ROOT + '/wallpaper-light.webp?v=2'
    const DARK_ART = ASSET_ROOT + '/wallpaper-dark-anim.webp?v=3'
    const DARK_STATIC = ASSET_ROOT + '/wallpaper-dark.webp?v=2'
    const MARKER = 'columbinaTheme'
    const EMPTY = 'columbinaEmpty'
    const NO_ART = 'columbina-no-art'

    /** Palette entries as [light, dark]; every value is a CSS color. */
    const PALETTE = {
      // Canvas and raised surfaces. Alphas stay below 1 so the wallpaper reads
      // through, while every surface keeps enough body for text contrast.
      '--dsw-alias-bg-base': ['var(--columbina-canvas-light)', 'var(--columbina-canvas-dark)'],
      '--dsw-alias-bg-layer-1': ['rgba(255, 252, 245, 0.92)', 'rgba(17, 23, 38, 0.90)'],
      '--dsw-alias-bg-layer-2': ['rgba(250, 246, 236, 0.86)', 'rgba(23, 30, 48, 0.86)'],
      '--dsw-alias-bg-layer-3': ['rgba(243, 236, 224, 0.82)', 'rgba(30, 39, 64, 0.84)'],
      '--dsw-alias-bg-overlay': ['rgba(255, 253, 248, 0.97)', 'rgba(13, 18, 32, 0.97)'],
      '--dsw-alias-bg-module-platform': ['rgba(244, 237, 224, 0.86)', 'rgba(26, 34, 54, 0.88)'],
      '--dsw-alias-bg-mask-1': ['rgba(42, 36, 51, 0.24)', 'rgba(0, 0, 0, 0.50)'],
      '--dsw-alias-bg-mask-2': ['rgba(42, 36, 51, 0.12)', 'rgba(0, 0, 0, 0.20)'],
      '--dsw-alias-bg-mask-3': ['rgba(42, 36, 51, 0.48)', 'rgba(0, 0, 0, 0.48)'],
      '--dsw-alias-bg-skeleton': ['rgba(120, 108, 92, 0.14)', 'rgba(180, 190, 220, 0.12)'],
      '--dsw-alias-bg-document-selection': ['rgba(156, 116, 35, 0.26)', 'rgba(216, 177, 94, 0.30)'],
      '--dsw-alias-bg-document-preview': ['rgba(250, 246, 236, 0.92)', 'rgba(13, 18, 32, 0.94)'],
      '--dsw-alias-bg-multi-select': ['rgba(233, 224, 206, 0.86)', 'rgba(30, 39, 64, 0.88)'],

      // Type.
      '--dsw-alias-label-primary': ['#2A2433', '#EDE7F2'],
      '--dsw-alias-label-secondary': ['#514A5C', '#DBD3E6'],
      '--dsw-alias-label-tertiary': ['#5A5163', '#C3BAD4'],
      '--dsw-alias-label-dimmed': ['#9A8FA3', '#A79FB8'],
      '--dsw-alias-label-primary-foreground': ['#FFFCF5', '#0B0F1A'],
      '--dsw-alias-label-document-preview': ['#3C3446', '#C9C0D6'],

      // Brand, links, focus.
      '--dsw-alias-brand-primary': ['#6F5116', '#F2DCA6'],
      '--dsw-alias-link': ['#6F5318', '#F5E2B8'],
      '--dsw-focus-ring-color': ['#6F5116', '#F5E2B8'],

      // Borders.
      '--dsw-alias-border-l1': ['rgba(124, 108, 84, 0.20)', 'rgba(120, 132, 170, 0.24)'],
      '--dsw-alias-border-l2': ['rgba(124, 108, 84, 0.28)', 'rgba(120, 132, 170, 0.32)'],
      '--dsw-alias-border-l3': ['rgba(124, 108, 84, 0.36)', 'rgba(120, 132, 170, 0.42)'],
      '--dsw-alias-border-l4': ['rgba(124, 108, 84, 0.46)', 'rgba(120, 132, 170, 0.52)'],

      // States.
      '--dsw-alias-state-success-primary': ['#365C41', '#AEE8C8'],
      '--dsw-alias-state-success-tertiary': ['rgba(63, 106, 75, 0.12)', 'rgba(127, 209, 166, 0.14)'],
      '--dsw-alias-state-warn-primary': ['#744C0D', '#FFD9A8'],
      '--dsw-alias-state-warn-tertiary': ['rgba(138, 90, 18, 0.12)', 'rgba(240, 188, 116, 0.14)'],
      '--dsw-alias-state-error-primary': ['#9B3A35', '#FFD2CF'],
      '--dsw-alias-state-error-tertiary': ['rgba(155, 58, 53, 0.12)', 'rgba(240, 138, 132, 0.14)'],
      '--dsw-alias-state-business-primary': ['#5F4F9E', '#D8CEFF'],
      '--dsw-alias-state-idle-primary': ['#8A7F92', '#A79FB8'],
      '--dsw-alias-state-done-primary': ['#7B5BA6', '#DFD3FA'],

      // Interaction and cards.
      '--dsw-alias-interactive-bg-hover': ['rgba(143, 106, 30, 0.10)', 'rgba(216, 177, 94, 0.14)'],
      '--dsw-alias-interactive-bg-active': ['rgba(143, 106, 30, 0.16)', 'rgba(216, 177, 94, 0.20)'],
      '--dsw-alias-interactive-bg-hover-solid': ['#EFE5D0', '#263049'],
      '--dsw-alias-interactive-bg-hover-accent': ['rgba(143, 106, 30, 0.16)', 'rgba(216, 177, 94, 0.22)'],
      '--dsw-alias-interactive-bg-hover-danger': ['rgba(155, 58, 53, 0.14)', 'rgba(240, 138, 132, 0.18)'],
      '--dsw-alias-settings-card-fill': ['var(--columbina-card-light)', 'var(--columbina-card-dark)'],
      '--dsw-alias-settings-card-stroke': ['rgba(124, 108, 84, 0.30)', 'rgba(120, 132, 170, 0.30)'],
      '--dsw-alias-card-fill': ['var(--columbina-card-light)', 'var(--columbina-card-dark)'],
      '--dsw-alias-card-fill-hover': ['var(--columbina-card-hover-light)', 'var(--columbina-card-hover-dark)'],
      '--dsw-alias-card-tile-fill': ['var(--columbina-tile-light)', 'var(--columbina-tile-dark)'],
      '--dsw-alias-button-primary-fill': ['#8F6A1E', '#D8B15E'],
      '--dsw-alias-menu-icon': ['#514A5C', '#B3AAC2'],
      '--dsw-alias-menu-group-header-fill': ['rgba(250, 246, 236, 0.94)', 'rgba(17, 23, 38, 0.94)'],

      // Overlays.
      '--dsw-alias-hovercard-bg': ['rgba(255, 253, 248, 0.97)', 'rgba(20, 27, 44, 0.97)'],
      '--dsw-alias-hovercard-label-primary': ['#2A2433', '#EDE7F2'],
      '--dsw-alias-hovercard-label-secondary': ['#514A5C', '#B3AAC2'],
      '--dsw-alias-hovercard-label-tertiary': ['#6E6478', '#8E86A1'],
      '--dsw-alias-toast-bg': ['rgba(42, 36, 51, 0.95)', 'rgba(232, 225, 242, 0.95)'],
      '--dsw-alias-toast-label': ['#FFFCF5', '#141022'],
      '--dsw-alias-toast-action': ['#E8C77E', '#7E5F22'],
      '--dsw-alias-tooltip-bg': ['rgba(42, 36, 51, 0.95)', 'rgba(233, 227, 242, 0.95)'],
      '--dsw-alias-tooltip-key-bg': ['rgba(255, 255, 255, 0.14)', 'rgba(20, 16, 34, 0.12)'],

      // Scrollbars and diffs.
      '--dsw-alias-scrollbar-bg-l1': ['rgba(124, 108, 84, 0.16)', 'rgba(120, 132, 170, 0.18)'],
      '--dsw-alias-scrollbar-bg-l2': ['rgba(124, 108, 84, 0.30)', 'rgba(120, 132, 170, 0.34)'],
      '--dsw-alias-file-diff-added-bg': ['rgba(63, 106, 75, 0.16)', 'rgba(127, 209, 166, 0.14)'],
      '--dsw-alias-file-diff-deleted-bg': ['rgba(155, 58, 53, 0.14)', 'rgba(240, 138, 132, 0.14)'],

      // Layout surfaces the shell reads directly.
      '--dsw-specific-sidebar-fill': ['var(--columbina-sidebar-light)', 'var(--columbina-sidebar-dark)'],
      '--dsw-specific-sidebar-nav-item-active': ['rgba(143, 106, 30, 0.12)', 'rgba(216, 177, 94, 0.16)'],
      '--dsw-specific-tip': ['rgba(244, 237, 224, 0.88)', 'rgba(26, 34, 54, 0.90)']
    }

    /** [light, dark] pairs keyed by token name, expanded for the theme service. */
    const TOKENS = Object.freeze(Object.fromEntries(
      Object.entries(PALETTE).map(([name, [light, dark]]) => [name, Object.freeze({ light, dark })]),
    ))

    const CSS = [
      'body[data-columbina-theme] {',
      '  --columbina-art: url("' + LIGHT_ART + '");',
      '  background-image:',
      '    linear-gradient(180deg, rgba(255, 252, 245, 0.28) 0%, rgba(247, 243, 234, 0.20) 46%, rgba(233, 224, 206, 0.44) 100%),',
      '    var(--columbina-art);',
      '  background-repeat: no-repeat, no-repeat;',
      '  background-size: cover, cover;',
      '  background-position: center top, center 42%;',
      '  background-attachment: fixed, fixed;',
      '}',
      'body[data-columbina-theme][data-ds-dark-theme] {',
      '  --columbina-art: url("' + DARK_ART + '");',
      '  background-image:',
      '    linear-gradient(180deg, rgba(7, 10, 20, 0.62) 0%, rgba(9, 13, 24, 0.38) 50%, rgba(4, 6, 12, 0.72) 100%),',
      '    var(--columbina-art);',
      '  background-position: center top, center 38%;',
      '}',
      'body[data-columbina-theme].columbina-static-art {',
      '  --columbina-art: url("' + LIGHT_STATIC + '");',
      '}',
      'body[data-columbina-theme].columbina-static-art[data-ds-dark-theme] {',
      '  --columbina-art: url("' + DARK_STATIC + '");',
      '}',
      '@media (prefers-reduced-motion: reduce) {',
      '  body[data-columbina-theme] { --columbina-art: url("' + LIGHT_STATIC + '"); }',
      '  body[data-columbina-theme][data-ds-dark-theme] { --columbina-art: url("' + DARK_STATIC + '"); }',
      '}',
      'body[data-columbina-theme] {',
      '  --columbina-canvas-light: rgba(247, 243, 234, 0.14);',
      '  --columbina-canvas-dark: rgba(9, 13, 24, 0.24);',
      '  --columbina-sidebar-light: rgba(255, 252, 245, 0.50);',
      '  --columbina-sidebar-dark: rgba(12, 17, 29, 0.60);',
      '  --columbina-card-light: rgba(255, 252, 245, 0.86);',
      '  --columbina-card-dark: rgba(21, 28, 46, 0.88);',
      '  --columbina-card-hover-light: rgba(255, 253, 248, 0.94);',
      '  --columbina-card-hover-dark: rgba(27, 36, 57, 0.94);',
      '  --columbina-tile-light: rgba(250, 246, 236, 0.78);',
      '  --columbina-tile-dark: rgba(23, 30, 48, 0.80);',
      '}',
      'body[data-columbina-theme][data-columbina-empty] {',
      '  --columbina-canvas-light: transparent;',
      '  --columbina-canvas-dark: transparent;',
      '  --columbina-card-light: #FFFDF8;',
      '  --columbina-card-dark: #131A2B;',
      '  --columbina-card-hover-light: #FFFFFF;',
      '  --columbina-card-hover-dark: #182136;',
      '  --columbina-tile-light: #FAF6EC;',
      '  --columbina-tile-dark: #172033;',
      '  background-image: var(--columbina-art);',
      '  text-shadow: 0 1px 2px rgba(255, 253, 247, 0.45);',
      '}',
      'body[data-columbina-theme][data-columbina-empty][data-ds-dark-theme] {',
      '  text-shadow: 0 2px 8px rgba(0, 0, 0, 0.55);',
      '}',
      'body[data-columbina-theme].' + NO_ART + ' {',
      '  background-image: linear-gradient(160deg, #F7F3EA 0%, #EFE5D2 46%, #DCCDB2 100%);',
      '}',
      'body[data-columbina-theme][data-ds-dark-theme].' + NO_ART + ' {',
      '  background-image: linear-gradient(160deg, #0B0F1A 0%, #141B2D 55%, #1E2740 100%);',
      '}',
      // The market panel reads its sticky surface from these two variables and
      // falls back to --dsw-alias-bg-base; without them the sticky rows go
      // transparent over the wallpaper.
      'body[data-columbina-theme] [data-dsh-market-root] {',
      '  background-color: #FFFDF8;',
      '  --dshm-sticky-bg: rgba(255, 252, 245, 0.88);',
      '  --dshm-stuck-bg: rgba(255, 252, 245, 0.97);',
      '}',
      'body[data-columbina-theme][data-ds-dark-theme] [data-dsh-market-root] {',
      '  background-color: #0D1220;',
      '  --dshm-sticky-bg: rgba(12, 17, 29, 0.88);',
      '  --dshm-stuck-bg: rgba(12, 17, 29, 0.97);',
      '}',
      'body[data-columbina-theme] ::selection {',
      '  background: rgba(176, 138, 62, 0.30);',
      '}',
      'body[data-columbina-theme][data-ds-dark-theme] ::selection {',
      '  background: rgba(216, 177, 94, 0.34);',
      '}',
      // Narrow windows keep the fixed image off (it jitters on touch and
      // costs a full repaint), and the market's sticky rows go opaque.
      '@media (max-width: 767px) {',
      '  body[' + 'data-' + MARKER + '] { background-attachment: scroll, scroll; }',
      '  body[' + 'data-' + MARKER + '] [data-dsh-market-root] {',
      '    --dshm-sticky-bg: rgba(255, 252, 245, 0.96);',
      '    --dshm-stuck-bg: rgba(255, 252, 245, 0.99);',
      '  }',
      '  body[' + 'data-' + MARKER + '][data-ds-dark-theme] [data-dsh-market-root] {',
      '    --dshm-sticky-bg: rgba(12, 17, 29, 0.96);',
      '    --dshm-stuck-bg: rgba(12, 17, 29, 0.99);',
      '  }',
      '}',
      '@media (prefers-reduced-motion: reduce) {',
      '  body[' + 'data-' + MARKER + '] { scroll-behavior: auto; }',
      '}',
    ].join('\n')

    return {
      inject: ['theme'],
      apply(ctx) {
        const body = document.body
        if (body === null) return

        body.dataset[MARKER] = 'on'
        body.classList.remove(NO_ART)

        // Warm the two images once; a deployment that cannot serve package
        // assets gets the designed gradient instead of two broken layers.
        const probe = (src) => {
          const image = new Image()
          image.onerror = () => { body.classList.add(NO_ART) }
          image.src = src
        }
        const tryArt = (src) => new Promise((resolve) => {
          const image = new Image()
          image.onerror = () => resolve(false)
          image.onload = () => resolve(true)
          image.src = src
        })
        void Promise.all([tryArt(LIGHT_ART), tryArt(DARK_ART)]).then(([a, b]) => {
          if (!a || !b) body.classList.add('columbina-static-art')
          else body.classList.remove('columbina-static-art')
        })

        // New sessions have a conversation region but no turns. There the
        // artwork is the point, so the veil comes off; an active conversation
        // keeps it for reading comfort.
        const refreshSessionView = () => {
          const inConversation = document.querySelector('[data-conversation-region]') !== null
          const hasTurn = document.querySelector('[data-chat-turn], [data-message-bubble]') !== null
          if (inConversation && !hasTurn) body.dataset[EMPTY] = 'on'
          else delete body.dataset[EMPTY]
        }
        let refreshQueued = false
        const queueRefresh = () => {
          if (refreshQueued) return
          refreshQueued = true
          queueMicrotask(() => { refreshQueued = false; refreshSessionView() })
        }
        const observer = new MutationObserver(queueRefresh)
        observer.observe(body, { childList: true, subtree: true })
        const initial = setTimeout(queueRefresh, 0)

        const style = document.createElement('style')
        style.id = STYLE_ID
        style.textContent = CSS
        document.head.append(style)

        ctx.effect(() => ctx.theme.overrideTokens(SOURCE, TOKENS), 'columbina: palette tokens')

        ctx.effect(() => () => {
          observer.disconnect()
          clearTimeout(initial)
          style.remove()
          delete body.dataset[MARKER]
          delete body.dataset[EMPTY]
          body.classList.remove(NO_ART)
          body.classList.remove('columbina-static-art')
        }, 'columbina: stylesheet and marker')
      }
    }
  }
})
