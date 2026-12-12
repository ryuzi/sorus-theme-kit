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

## 画像主役バリアント（方向が「映える」のとき）

主レシピは「静か」方向。ユーザーが「映える／画像主役」を選んだら、こちらを使う。色だけでなく、レイアウト・画像の扱い・文字の大きさまで含めて1セット。

### ブログ「マガジン」— 画像にタイトルを重ね、大きな見出しで魅せる

`theme.json` の layout: `header_style: inline`、`hero_layout: split`、`article_list: magazine`。作例: `samples/vivid-magazine`

```css
:root {
  --bg: #ffffff; --surface: #f4f4f2; --fg: #141414; --muted: #5f5f5c; --border: #e2e2de;
  --accent: #bc3f0a; --accent-fg: #ffffff; --accent-soft: #fdeee6; --mark: #ffe58a;
  --code-bg: #141414; --code-fg: #f4f4f2;
  --font-body: "Hiragino Sans", "Noto Sans JP", Meiryo, sans-serif;
  --font-heading: "Hiragino Sans", "Noto Sans JP", Meiryo, sans-serif;
  --font-mono: ui-monospace, Menlo, Consolas, monospace;
  --radius: 10px; --radius-lg: 14px; --content-width: 1280px; --prose-width: 740px;
  --shadow: 0 10px 30px rgba(20, 20, 20, .10);
}
@media (prefers-color-scheme: dark) {
  :root {
    --bg: #111111; --surface: #1c1c1c; --fg: #f5f5f3; --muted: #a9a9a5; --border: #333331;
    --accent: #ff8a50; --accent-fg: #111111; --accent-soft: #3a2417; --mark: #6b5a16;
    --code-bg: #000000; --code-fg: #f5f5f3;
    --shadow: 0 10px 30px rgba(0, 0, 0, .45);
  }
}
```

画像と文字の扱い（このバリアントの本体）:

- ヒーロー: `.front-hero .article-title` は 3rem 級、画像は角丸＋幅いっぱい。
- magazine 一覧: `.card` を相対配置にし、`.card-body` を画像の下部に重ねる（`position: absolute` ＋下から濃くなる `linear-gradient`）。タイトルは白文字 1.3rem 級。画像は `aspect-ratio: 16 / 10`。
- バッジは `--accent` 地に白文字のピル。影は `--shadow` をカードに使う。
- 画像のないカードでも崩れないよう、メディア領域には `--accent-soft` の背景を当てる。

`--accent` の差し替え候補（ライト側、検証済み）: 深緑 `#1e6b3a`、青 `#1d4e9e`（どちらも `--accent-fg: #ffffff` のまま）

### ドキュメント「ショーケース」— 入口を大きく見せ、中は端正に

トークンは「クリア」と同じ（コントラスト検証済み）。変えるのは形だけ: `--radius: 8px`、`--radius-lg: 12px`、`--content-width: 1280px`、`--shadow: 0 8px 24px rgba(23, 34, 43, .08)`（ダークは `0 8px 24px rgba(0, 0, 0, .4)`）。

- layout: `hero_layout: split` にし、トップのヒーロー画像と見出し（2.4rem 級）を大きく取る。
- トップのカード（`.front-card`）は画像 16/10＋影ありで「入口」として見せる。本文ページとサイドバーの密度は「クリア」のまま崩さない。

### ポートフォリオ「ギャラリー」— 作品画像をさらに大きく

トークンは「モノ」と同じ。変えるのは幅と画像の扱いだけ: `--content-width: 1320px`。

- layout は「モノ」と同じ（minimal / split / grid）。
- カード画像は `aspect-ratio: 4 / 3` のまま余白（gap）を 32px 級に広げ、1点ずつを大きく見せる。ヒーロー画像は幅いっぱい。
- テーマ側の色はモノクロのまま。色は作品に担わせる原則は変えない。

---

## 色を変えるときの原則

- ライトとダークは別々に考える。ダークでは `--accent` を明るくし、`--accent-fg` を暗色に反転させるのが基本形。
- `--muted` は「薄くしすぎない」。日付や補助文字も本文扱いで 4.5:1 が必要。
- `--mark` はダークでは暗くする（明るい黄色のままだと夜間に眩しく、かつ `--fg`（明色）とのコントラストが崩れる）。
- グラデーションや半透明でコントラストをごまかさない。検証スクリプトは単色同士で計算する。

## 業種別の型（店舗・事業者サイト）

Template Party「Frames CMS」テンプレート74件から9業種の実デモを調査し（2026-12-12）、SORUSのテーマに移せる構図だけを型として抜き出したもの。セクションの並びや予約ボタン等はサイト側のコンテンツ設計であり、テーマが担うのは「見せ方の型」である点に注意（移せないものは各型の末尾に明記）。

### 9業種に共通していた型

- ヒーローは全幅写真が標準。文字を重ねる型（歯科・カフェ・塾・不動産）と、写真だけ見せて見出しを下に置く型（旅館・パン屋・美容室・ビジネス）に分かれる。
- お知らせは「日付＋タイトル＋右矢印」の行リストが全業種共通。先頭1件だけサムネイル付きにする例が複数あった。
- 色は「地の色1色＋業種の色1色」が基本で、UIに色を増やさない。フッターは地色か業種色の帯にして、住所・電話・ナビを集約する。
- カードは「写真上・タイトル・説明」の縦積みが標準。価格や時間など、その業種で一番見たい情報だけを大きく出す（カフェの価格、歯科の診療時間表、塾の合格実績表）。

### 歯科医院（信頼・清潔）

- layout: header inline / hero stacked / list list。配色は白基調＋紺＋明るい青。書体はゴシックで見出し太く。
- 型: ヒーロー写真に白い太字見出しを左下に重ねる。セクション地色は淡い水色で切り替える。
- SORUSへ: hero は stacked で大きく、page-title は左寄せ太字。診療時間表そのものは記事本文の table で作る（テーマは table の見た目を担う）。
- 移せないもの: ヒーロー上のスライドショー、ページ下部の固定予約ボタン。

### カフェ（温かさ・メニュー感）

- layout: header inline / hero centered / list grid。配色はクリーム地＋濃い茶＋白。見出しとロゴは明朝、本文はゴシック。
- 型: ヒーローに2つの行動（メニュー／アクセス）を重ねる。カードには価格を大きく出す。
- SORUSへ: hero centered でタイトルと本文を中央に。価格は記事タイトルや抜粋の書き方の問題なので、テーマ側は card-title と meta の階調差で「数字が立つ」余地を作る。
- 移せないもの: ヒーロー上のボタン重ね（front-hero のボタンはテーマから触れない）。

### 旅館・民宿（静けさ・和）

- layout: header minimal / hero centered / list list。配色は生成り＋濃茶＋オリーブ。全体に明朝、行間は広く。
- 型: ヘッダーバーを排して写真を大きく見せ、見出しは写真の下に中央寄せ。カードは枠なし。予約は色帯のセクションで受ける。フッターも同じ色帯。
- SORUSへ: 作例として実装済みの型 — minimal ヘッダー、21:10の大きなヒーロー写真、中央寄せ見出し＋オリーブの短い罫、枠なし行リスト、フッターと doc-cta をオリーブの帯にする。
- 移せないもの: ロゴを写真中央に重ねる配置（サイト名はヘッダー内のみ）。

### 美容室（色ブロック）

- layout: header inline / hero stacked / list grid。配色は深緑＋濃灰＋ベージュ、アクセントにオレンジ。
- 型: セクションごとに背景色を切り替える色ブロック構成。コースは縦積みカード、営業日は表。
- SORUSへ: セクション単位の地色切り替えは front の構造上そのままはできないが、front-cards と front-news で地色の扱いを変えることで近い効果は出せる。表は table の見た目で担う。

### 不動産（検索と物件カード）

- layout: header inline / hero stacked / list grid。配色は白＋濃い青。見出しは「英字小見出し＋太い和文」の二段組。
- 型: 物件カードに情報の優先順位（価格を太字で大きく、所在地・面積は小さく）を付ける。お知らせは行リスト。
- SORUSへ: card 内の階調設計として移せる（タイトル→抜粋→meta の段差を不動産型に強くする）。二段組見出しの英字はサイト側のテキスト。
- 移せないもの: 物件検索フォーム、タブ切り替え、お気に入りボタン。

### 写真スタジオ（モノクロ・写真主役）

- layout: header minimal / hero stacked / list grid、color_scheme は dark が合う。配色は黒＋白＋クリーム（CTAだけ）。
- 型: 全体をモノクロで統一し、最後の行動ボタンだけクリーム色で際立たせる。英字見出しは大文字、和文は明朝。
- SORUSへ: dark 専用テーマとして成立する。色を写真に委ね、UIは無彩色、doc-cta だけ accent で受ける。

### 学習塾（実績と手順の可視化）

- layout: header inline / hero stacked / list grid。配色は濃紺＋鮮やかな青＋淡い水色の地。
- 型: 特長カード（影付き）→コース（地色の上にカード＋全幅ボタン）→実績は表→手順は番号付きステップ、と「情報の種類ごとに形を変える」。
- SORUSへ: doc-cards / table / toc など部品ごとの見た目の差として移せる。ステップ表示そのものは本文の書き方。

### パン屋（やわらかさ・店舗情報）

- layout: header centered / hero centered / list grid。配色はクリーム＋淡ピンク＋茶。ロゴとキャッチは明朝、英字ラベルは小さいピンク。
- 型: ヒーローには文字を置かず写真だけ。キャッチは下のセクションで中央寄せ。営業時間は独立した地色セクションで中央に置く。
- SORUSへ: hero centered＋写真のみ大きく、prose を中央寄せにする形が近い。フッターはピンクの帯。

### ビジネス（最小構成）

- layout: header inline / hero stacked / list grid。配色は白＋淡水色＋濃青。
- 型: カード枠を作らず、地色の上に写真・タイトル・本文を直接並べる。セクション末尾にボタンは1つだけ。装飾を排し写真と余白で見せる。
- SORUSへ: front-cards を枠なし・地色ありで組む型として移せる。
