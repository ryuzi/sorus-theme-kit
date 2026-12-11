# 配色レシピ（検証済みトークンセット）

色をゼロから発明しないための出発点。ここにある値はすべて、キットの検証スクリプトと同じ計算で、本文テキストのコントラスト比 4.5:1 以上（WCAG AA）を全ペアで満たすことを確認済み。

使い方:

1. ジャンルの主レシピをそのまま `theme.css` の `:root` と `@media (prefers-color-scheme: dark)` に入れる。
2. 変えたい場合も、まず変えるのは `--accent` だけにする。差し替え候補も検証済みのものだけを載せてある。
3. それ以外の色を変えたら、必ず検証スクリプトを通す。通らない色は採用しない。

検査しているペア: `--fg`/`--bg`、`--fg`/`--surface`、`--fg`/`--accent-soft`、`--muted`/`--bg`、`--muted`/`--surface`、`--accent`/`--bg`、`--accent`/`--surface`、`--accent-fg`/`--accent`、`--code-fg`/`--code-bg`、`--fg`/`--mark`

---

## ブログ主レシピ「和紙」— 読むことが主役、明朝見出し

`theme.json` の layout 推奨: `header_style: inline`、`article_list: list`（長文の抜粋が読みやすい）、`hero_layout: stacked`

```css
:root {
  --bg: #fbf8f1; --surface: #ffffff; --fg: #2b2a27; --muted: #6b655d; --border: #e4ded2;
  --accent: #8a4b2a; --accent-fg: #ffffff; --accent-soft: #f5e9dc; --mark: #f6e27a;
  --code-bg: #2b2a27; --code-fg: #f3efe6;
  --font-body: "Hiragino Sans", "Noto Sans JP", Meiryo, sans-serif;
  --font-heading: "Hiragino Mincho ProN", "Noto Serif JP", "Yu Mincho", serif;
  --font-mono: ui-monospace, Menlo, Consolas, monospace;
  --radius: 4px; --radius-lg: 8px; --content-width: 1080px; --prose-width: 720px;
  --shadow: none;
}
@media (prefers-color-scheme: dark) {
  :root {
    --bg: #1b1a17; --surface: #252420; --fg: #ece8df; --muted: #a39d93; --border: #3a372f;
    --accent: #e0a27f; --accent-fg: #1b1a17; --accent-soft: #3a2a20; --mark: #6b5a16;
    --code-bg: #111010; --code-fg: #ece8df;
  }
}
```

`--accent` の差し替え候補（ライト側。ダーク側はレシピの値を保つ）: 深緑 `#2f5d3a`、藍 `#3d4fa3`（どちらも `--accent-fg: #ffffff` のまま）

## ドキュメント主レシピ「クリア」— 情報密度とコードの読みやすさ優先

`theme.json` の layout 推奨: `doc_nav: true`、`front_sidebar: true`、`article_list: list`、`header_style: inline`

```css
:root {
  --bg: #ffffff; --surface: #f4f6f8; --fg: #17222b; --muted: #55636e; --border: #d9e0e6;
  --accent: #0b5cad; --accent-fg: #ffffff; --accent-soft: #e3eefb; --mark: #ffe58a;
  --code-bg: #0d1520; --code-fg: #dbe7f3;
  --font-body: "Hiragino Sans", "Noto Sans JP", Meiryo, sans-serif;
  --font-heading: "Hiragino Sans", "Noto Sans JP", Meiryo, sans-serif;
  --font-mono: ui-monospace, "SFMono-Regular", Menlo, Consolas, monospace;
  --radius: 6px; --radius-lg: 8px; --content-width: 1200px; --prose-width: 800px;
  --shadow: none;
}
@media (prefers-color-scheme: dark) {
  :root {
    --bg: #0e141b; --surface: #16202b; --fg: #e6edf3; --muted: #9fb0bf; --border: #2a3948;
    --accent: #6cb2f5; --accent-fg: #0e141b; --accent-soft: #1d3448; --mark: #6b5a16;
    --code-bg: #080d13; --code-fg: #dbe7f3;
  }
}
```

`--accent` の差し替え候補（ライト側）: 青緑 `#0b6e63`、紫 `#7a3a8c`

## ポートフォリオ主レシピ「モノ」— 作品が色を担い、テーマはモノクロに徹する

`theme.json` の layout 推奨: `header_style: minimal`、`hero_layout: split`、`article_list: grid`

```css
:root {
  --bg: #ffffff; --surface: #f5f5f4; --fg: #171717; --muted: #5c5c5a; --border: #e3e3e0;
  --accent: #171717; --accent-fg: #ffffff; --accent-soft: #eeeeec; --mark: #f6e27a;
  --code-bg: #171717; --code-fg: #f5f5f4;
  --font-body: "Hiragino Sans", "Noto Sans JP", Meiryo, sans-serif;
  --font-heading: "Hiragino Sans", "Noto Sans JP", Meiryo, sans-serif;
  --font-mono: ui-monospace, Menlo, Consolas, monospace;
  --radius: 0px; --radius-lg: 0px; --content-width: 1240px; --prose-width: 760px;
  --shadow: none;
}
@media (prefers-color-scheme: dark) {
  :root {
    --bg: #101010; --surface: #1a1a1a; --fg: #f2f2f0; --muted: #a8a8a4; --border: #333331;
    --accent: #f2f2f0; --accent-fg: #101010; --accent-soft: #262624; --mark: #6b5a16;
    --code-bg: #000000; --code-fg: #f2f2f0;
  }
}
```

`--accent` の差し替え候補（ライト側、作品に色が乏しい場合のみ）: 錆色 `#a03d12`、深い青 `#1d4e9e`

---

## 色を変えるときの原則

- ライトとダークは別々に考える。ダークでは `--accent` を明るくし、`--accent-fg` を暗色に反転させるのが基本形。
- `--muted` は「薄くしすぎない」。日付や補助文字も本文扱いで 4.5:1 が必要。
- `--mark` はダークでは暗くする（明るい黄色のままだと夜間に眩しく、かつ `--fg`（明色）とのコントラストが崩れる）。
- グラデーションや半透明でコントラストをごまかさない。検証スクリプトは単色同士で計算する。
