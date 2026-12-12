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
- テーマID（= リポジトリ名）は `^[a-z0-9][a-z0-9_-]{0,40}$`。標準テーマのID（modern / tech / news / portal / portfolio）は使わない。

## theme.css の規則

- `:root` で19トークンをすべて定義する。色11: `--bg --surface --fg --muted --border --accent --accent-fg --accent-soft --mark --code-bg --code-fg`／書体3: `--font-body --font-heading --font-mono`／形・幅5: `--radius --radius-lg --content-width --prose-width --shadow`。
- `color_scheme` に dark を含むなら、最上位の `@media (prefers-color-scheme: dark)` の `:root` で色11を再定義する。
- 禁止: `@import`、`@layer`、`color-scheme` プロパティ、`http:` / `https:` / `//` で始まるURL（コメント以外）、`expression()`、`behavior`。
- 画像・フォントは `assets/` に置き、`url("assets/...")` の相対パスで参照する。配信できる拡張子のみ: css / png / jpg / jpeg / gif / webp / avif / svg / ico / woff / woff2 / ttf / otf。
- セレクタは公開クラスとその子孫だけ（許可一覧は `tools/allowed_classes.txt`）。`h1`・`a`・`code` などの素の要素を単独で選ばない（`.prose h2` の形にする）。本文内の作者定義クラスは `.prose` の下でのみ追加可。
- 触らない: `.skip-link`、`.visually-hidden`、`.theme-preview-*`、`.cms-lightbox*`。`display: none` で本文・メニュー・検索欄を隠さない。タブの `hidden` 要素を表示し直さない。
- `.front-hero-btn` と `.front-hero-actions` はテンプレートで使われるが公開クラスではない。テーマからは触れない（本体の既定スタイルで表示される）。
- minimal ヘッダーでは検索フォームが狭く、検索ボタンが潰れることがある。`.search-form button` に `white-space: nowrap; flex: none` を入れておくと安全。
- centered ヘッダーでは、基本CSSの `.search-form { flex: 1 1 200px }` が縦並びのヘッダーで高さに効き、検索フォームが約200pxに伸びる不具合があった（SORUS本体側で修正済み）。古い SORUS では `.search-form input` と `.search-form button` に `height` を固定して回避する。
- 色はなるべくトークン経由で書く。テーマ独自の色が要るときは `--<テーマID>-...` という接頭辞のカスタムプロパティを `:root` に足す。
- 絵文字は使わない（全ファイル共通）。全体で10MB未満、ファイル500個以下。

## デザインの作法（原則と差別化）

- デザインは調査から始める。参考サイト群から抽出した原則（例：エディトリアル調査の7原則）は「デザイン」ではなく**ルール**として扱い、全デザインで守る。
- そのうえで、各デザインには**他サイトにない差別化ポイントを最低1つ**必ず入れる。差別化は名前を付けられる1つの仕掛けにし、報告時に「どの参考サイトにも無いこと」を明示する。原則の遵守だけでは「普通」にしかならない。

## 制作の進め方（キットの標準手順）

1. `recipes.md` のジャンル別主レシピからトークンを決める。色をゼロから発明しない。変える場合も最初は `--accent` だけ。見た目の方向が「映える（画像主役）」なら、主レシピではなく画像主役バリアント（layout と画像の扱いを含む）を使う。
2. `skeleton/` の骨格に沿って `theme.json` を確定する（layout はジャンルの推奨値が既定）。
3. `theme.css` を骨格のセクション順に、部品単位で書く。
4. `python3 tools/validate.py .` を実行し、エラーがゼロになるまで直す。警告も原則つぶす。
5. SORUS のプレビューで、トップ／記事一覧／記事詳細（目次・コード・表・引用入り）を、ライト／ダーク × モバイル／デスクトップで目視確認する。
6. 詰まった点・直した点は、このリポジトリの `NOTES.md` に1行ずつ記録する（キット改善の材料になる）。

## 読み手の絶対条件（外してはいけないポイント）

個性や「尖り」は、この内側でのみ出す。読み手の体験を犠牲にする装飾は、どれだけ映えても採用しない。

- 本文の可読性: 行間は日本語長文で 1.8 以上、1行は全角35〜40字程度（`--prose-width` 700px 前後）、本文 1rem 以上、コントラストは AA 以上。
- 読むための文字に装飾を付けない: 本文・見出しの文字への影、ずらし（二重写し）、回転、輪郭付けは禁止。装飾は面・罫・余白・色でやる。
- 階層は静かに作る: 見出しの強弱は大きさ・太さ・余白で作る。全見出しを帯やベタ塗りで叫ばせない。背景色を敷く「面」の強調は、ヒーローなどページに1〜2箇所まで。
- 個性の技は1つに絞る: テーマの署名は1つの強い決断（書体の選択、色の使い方、罫の文法、余白のリズムなど）に集約し、全ページで一貫させる。技の盛り合わせにしない。
- 操作は装飾より明快さ: 検索・ナビ・ページネーションは一目で分かることを優先する。現在地（aria-current）の表現を曖昧にしない。
- 装飾は本文に従属する: 影・境界・パターンは本文の背景や行の近傍に置かない。迷ったら装飾を引く方を選ぶ。

## 品質の基準

- コントラストは WCAG AA（本文 4.5:1 以上）をライト／ダーク両方で満たす。検証スクリプトが自動判定する。
- 均質な「AIっぽい」見た目（白背景＋紫グラデーション＋角丸大きめ＋汎用サンセリフ）に寄せない。ジャンルのレシピの方向（ブログ=明朝と紙色、ドキュメント=密度と等幅、ポートフォリオ=モノクロと余白）を守る。
- 状態の端まで面倒を見る: 画像なしカード、目次なし記事、抜粋なし、検索結果ゼロ、404、長いタイトル、英語ページ。
- 見た目の階調も品質に含める: ヒーロー見出し→記事タイトル→本文の段差、画像主役のときは画像の比率と大きさ。検証エラー0は最低条件であって、品質の保証ではない。
