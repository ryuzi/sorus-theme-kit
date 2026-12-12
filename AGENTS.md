# AGENTS.md — SORUSテーマ制作キット（作業ルール）

このファイルは、テーマのリポジトリで作業する生成AI向けのルール集。
正本は SORUS 本体の `docs/theme_development_spec.md`（ryuzi/sorus）。食い違いがあれば仕様書と本体コードが正。

## 作るもの

- `theme.json` と `theme.css` の2ファイルだけがテーマ本体。任意で `assets/`（画像・フォント）、`README.md`、`LICENSE`。
- JS・HTMLは作らない。テーマはCSSのみ。

## theme.json の規則

- 書ける項目は `name` / `description` / `color_scheme` / `order` / `layout` の5つだけ。1つでも余分があると取り込み拒否（`version` や `author` も不可）。
- `name` と `description` は `{"ja": ..., "en": ...}`。両言語とも必ず書く。
- `color_scheme` は `"light"` / `"dark"` / `"light dark"` のいずれか。
- `order` は 100 以上（標準テーマは 10〜40）。
- `layout` の許可値:
  - `header_style`: `inline` / `centered` / `minimal`
  - `hero_layout`: `stacked` / `centered` / `split`
  - `article_list`: `grid` / `list` / `magazine`
  - `doc_nav`: `true` / `false`（ドキュメント向けテーマだけ true）
  - `front_sidebar`: `true` / `false`
- テーマID（= リポジトリ名）は `^[a-z0-9][a-z0-9_-]{0,40}$`。標準テーマのID（blog / site / docs / magazine / portfolio / shop）は使わない。

## theme.css の規則

- `:root` で19トークンをすべて定義する。色11: `--bg --surface --fg --muted --border --accent --accent-fg --accent-soft --mark --code-bg --code-fg`／書体3: `--font-body --font-heading --font-mono`／形・幅5: `--radius --radius-lg --content-width --prose-width --shadow`。
- `color_scheme` に dark を含むなら、最上位の `@media (prefers-color-scheme: dark)` の `:root` で色11を再定義する。
- 禁止: `@import`、`@layer`、`color-scheme` プロパティ、`http:` / `https:` / `//` で始まるURL（コメント以外）、`expression()`、`behavior`。
- 画像・フォントは `assets/` に置き、`url("assets/...")` の相対パスで参照する。配信できる拡張子のみ: css / png / jpg / jpeg / gif / webp / avif / svg / ico / woff / woff2 / ttf / otf。
- セレクタは公開クラスとその子孫だけ（許可一覧は `tools/allowed_classes.txt`）。`h1`・`a`・`code` などの素の要素を単独で選ばない（`.prose h2` の形にする）。本文内の作者定義クラスは `.prose` の下でのみ追加可。
- 触らない: `.skip-link`、`.visually-hidden`、`.theme-preview-*`、`.cms-lightbox*`。`display: none` で本文・メニュー・検索欄を隠さない。タブの `hidden` 要素を表示し直さない。
- `.front-hero-btn` / `.front-hero-btn--secondary` / `.front-hero-actions` は公開クラス（2026-12-12 に本体仕様へ追加された）。ヒーローのボタンも通常の部品として設計する。
- minimal ヘッダーでは検索フォームが狭く、検索ボタンが潰れることがある。`.search-form button` に `white-space: nowrap; flex: none` を入れておくと安全。
- centered ヘッダーでは、基本CSSの `.search-form { flex: 1 1 200px }` が縦並びのヘッダーで高さに効き、検索フォームが約200pxに伸びる不具合があった（SORUS本体側で修正済み）。古い SORUS では `.search-form input` と `.search-form button` に `height` を固定して回避する。
- 色はなるべくトークン経由で書く。テーマ独自の色が要るときは `--<テーマID>-...` という接頭辞のカスタムプロパティを `:root` に足す。
- 絵文字は使わない（全ファイル共通）。全体で10MB未満、ファイル500個以下。

## デザインのルール（最小限）

デザインは自由であるべきで、ルールは最小限にする。拘束するのは次の2つだけ。

1. **技術的に成立すること**: 本ファイル前半の仕様（theme.json / theme.css の規則）を守り、`tools/validate.py` を通す。
2. **本文が読めること**: 本文テキストのコントラスト AA 以上、本文 1rem 以上、行間は長文で 1.8 前後を目安に、読む行為そのものを妨げない。

これ以外の様式判断（色、書体、装飾、レイアウトの癖、技法の選択）はすべて作り手の自由であり、このキットはそれを規定しない。

### 手がかり（ルールではない）

以下は過去の制作で役に立った考え方だが、従う義務はない。合わないと思えば捨ててよい。

- **品質は設計システムと全適用で作る。** 書体階調・余白のリズム・モチーフを先に決め、全コンポーネント（本文の細部から検索・404まで）に一貫して適用する。トークンの差し替えと数個の上書きでは「色の違う同じデザイン」にしかならず、方向を増やしても品質は上がらない。構図（ヒーロー・一覧・記事の形）も方向ごとに設計する。

- 参考サイトを調査してから作ると、引き出しが増える。
- 他にない仕掛けが1つあると、テーマの顔になる。
- 検証は普通の写真・写真なし記事・長いタイトルなど「実物」のコンテンツで行うと、素の実力が見える。
- 技法（重ね、色帯、質感、色面など）はテーマごとに選び直す。前のテーマの様式を引きずらない。
- 状態の端（画像なし、検索結果ゼロ、404、英語ページ）まで見ると破綻が減る。
- **CSSの引き出しは広い。** 色・書体・罫だけで設計しないこと。仕様の範囲でも、グラデーション（地・文字への background-clip）、mix-blend-mode での写真と文字の重ね、輪郭文字（-webkit-text-stroke）、縦書き（writing-mode）、回転・ずらし（transform）、clip-path の切り欠き、filter での写真の白黒化・デュオトーン、mask のフェード、@keyframes の小さな動き、position: sticky、:nth-child のリズム、疑似要素の大きな装飾文字、data: URL の SVG フィルタ（紙質感・ゆがみ。本体仕様 §4 で公式の手段）、などが使える。加えて土台のテクニックとして、text-wrap: balance（見出し）/ pretty（本文）、color-mix() でトークンから階調を体系的に作ること（16進数を手で増やさない）、グラデーションで作る文様（青海波・市松・網点。写真がなくても面が作れる）、@supports による段階的強化（基本形を先に書き、対応ブラウザだけ強める）、組版の細部（font-feature-settings の等幅数字、line-break: strict、下線のオフセットと太さ）、:has() で子の状態から親を変えること、も標準装備として使う。文様と color-mix の実例は作例 `samples/overlap` と同じ作法で各テーマに落とせる（実証テーマ pattern-proof）。引き出しの多さが表現の上限を決める。作例 `samples/overlap` が束ねた実例。

## 制作の進め方（このキットの使い方）

このキットは「1案を作って微調整する」ためのものではない。使い方は反復生成である。

1. **まず、方向の離れたパターンを複数（目安4〜5案）作る。** 各案は色・書体・レイアウト・署名が互いに違い、スケッチではなく完成品として作る。最高品質はこの生成段階で決まる。弱い案を微調整しても最高品質にはならない。
2. **イメージに一番近い案をベースに選び、そこから細部を調整する。** 調整で方向が合わないと分かれば、別の案に乗り換えるか、新しいパターンを作る。1案への固執が一番の失敗である。
3. 各案とも `python3 tools/validate.py .` でエラーゼロにし、SORUS のプレビューで目視確認してから提示する（トップ／一覧／記事、ライト／ダーク、モバイル／デスクトップ）。
4. `recipes.md` のレシピは出発点の例。使うかどうかも、どう変えるかも自由。
5. 詰まった点・直した点は、このリポジトリの `NOTES.md` に1行ずつ記録する（キット改善の材料になる）。
