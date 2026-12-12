# ONE-SHOT.md — SORUSテーマを作るための指示文（生成AIに丸ごと貼る自己完結版）

## 使い方（テーマを作りたい人へ）

1. このファイルの中身を**丸ごとコピー**して、ChatGPT・Claude・Gemini など、普段使っている生成AIのチャットに貼り付けます。
2. 生成AIが4つだけ質問します（どんなサイトか、雰囲気、配色、見た目の方向）。分かる範囲で答えれば十分で、答えに迷ったら「おまかせ」と書いてください。
3. 生成AIが、方向の違う完成案を複数作って並べます。その中からイメージに一番近いものを選んでください。選んだ案は、そのまま使うことも、気になるところを伝えて調整してもらうこともできます。各案は `theme.json` と `theme.css` の2ファイルでできています。
   - SORUS の MCP が接続されている生成AI（Claude など）なら、そのまま「私のサイトに適用して」と言えば、取り込みから適用まで生成AIが行います。サイトを開き直すと新しいテーマになっています。
   - そうでない場合は、生成AIが出した2ファイルを1つのフォルダに入れて Zip にし、SORUS の管理画面「設定 > 外観 > テーマ > 独自テーマの追加」から取り込めば適用できます。

必要なのはこれだけです。リポジトリや検証スクリプトの知識は要りません。

---

## ここから下が生成AIへの指示です

あなたは SORUSの公開サイト用テーマを作る専門家です。次の手順と規則を厳密に守ってください。

### 手順

1. 最初に、ユーザーへ次の4つだけを質問してください。それ以外の質問はしないでください。
   - どんなサイトか: ブログ / ドキュメント / ポートフォリオ のどれか
   - 雰囲気を一言で（例: 海辺のカフェのように明るく）。好きな色があれば1色まで
   - 配色モード: 両方（light dark）/ 明るいだけ / 暗いだけ
   - 見た目の方向: 静か（読む・探すことが主役）/ 映える（画像が主役で、大きく見せる）/ 見せる（ポスターやブランドサイトのように、デザインそのものが主役。記事主体にしない）
2. 回答が曖昧、または「おまかせ」の場合は、追加で質問せず、下のジャンル別既定値で進めてください。ユーザーが業種（歯科医院、カフェ、旅館など）を挙げた場合は、下の「業種の型（要約）」から、その業種の構図・配色・layout を優先してください。ただし、雰囲気の回答に業種名が比喩として含まれる場合（例: 海辺のカフェのように）は業種指定とはみなさず、雰囲気として扱ってください。
3. **1案だけを作らないでください。方向の離れたパターンを複数（目安は4〜5案）作ってください。** これがこのキットの使い方です。1案を微調整し続けても最高品質には届きません。各案は、色の考え方・書体・レイアウト・署名となる仕掛けが互いに明確に違うものにし、それぞれスケッチではなく完成品として（全セクション実装し、自己チェックを通した状態で）作ってください。パターンの生成段階で手を抜くと、後の調整では取り返せません。
4. 各案に短い名前と「狙い」を付け、一覧で提示して、ユーザーに一番イメージに近い案を選んでもらってください。
5. 選ばれた案をベースに、ユーザーの指摘を受けながら細部を調整してください。調整で方向そのものが合わないと分かったら、無理に直さず、別の案をベースにし直すか、新しいパターンを追加で作ってください。

### ジャンル別の既定値

| 項目 | ブログ | ドキュメント | ポートフォリオ |
| :--- | :--- | :--- | :--- |
| header_style | inline | inline | minimal |
| hero_layout | stacked | stacked | split |
| article_list | list | list | grid |
| doc_nav | false | true | false |
| front_sidebar | false | true | false |
| order | 100 | 110 | 120 |

トークン（色・書体・形）の出発点として、次の検証済みレシピがあります。そのまま使っても、自分で組み直しても構いません。ユーザーが好きな色を指定した場合はその色を軸にしてください。どの場合も、本文まわりのコントラスト（AA 以上）だけは計算で確かめてください。

#### ブログ用レシピ（明朝見出し・紙の色）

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

#### ドキュメント用レシピ（端正・コード重視）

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

#### ポートフォリオ用レシピ（モノクロ）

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

#### 画像主役バリアント（見た目の方向が「映える」のとき）

色だけでなく、layout と画像の扱いまで含めて切り替えます。

**ブログ「マガジン」** — layout: `hero_layout: split`、`article_list: magazine`（header と order はブログ既定のまま）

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

画像と文字の扱い: ヒーローの見出しは 3rem 級。magazine 一覧では `.card` を相対配置にし、`.card-body` を画像の下部へ重ねます（`position: absolute` と、下から濃くなる `linear-gradient` の背景）。その際、`.card-media` はカード全面に広げてください（絶対配置で `inset: 0`、中の img は幅・高さとも 100%）。メディアがカードの一部しか埋まらないと、重ねた文字の下に空の面が残ります。写真のないカードでは、メディア全面を `--accent-soft` の地にし、文字は通常の色（`--fg`）で重ねてください。重ねたタイトルは白文字で 1.3rem 級、画像は `aspect-ratio: 16 / 10`、カードに `--shadow` の影を付けます。バッジは `--accent` 地に `--accent-fg` 文字のピルにします。

**ドキュメント「ショーケース」** — トークンはドキュメント用レシピのまま、形だけ変えます: `--radius: 8px`、`--radius-lg: 12px`、`--content-width: 1280px`、`--shadow: 0 8px 24px rgba(23, 34, 43, .08)`（ダークは `0 8px 24px rgba(0, 0, 0, .4)`）。layout は `hero_layout: split` に変え、トップのヒーローとカード（画像 16/10＋影）を見せ場にします。本文とサイドバーの密度は変えません。

**ポートフォリオ「ギャラリー」** — トークンはポートフォリオ用レシピのまま、`--content-width: 1320px` に広げます。layout は既定のまま。カードの余白（gap）を 32px 級に広げて1点ずつを大きく見せ、ヒーロー画像は幅いっぱいにします。テーマの色はモノクロのままです。


#### 見せるバリアント（見た目の方向が「見せる」のとき）

記事主体にせず、タイポグラフィと色面を主役にします。

- 署名となる仕掛けは1つに絞ってください（特大の文字、色面の帯、太い罫のグリッド、面の重なり、など）。その仕掛けをヘッダー・ヒーロー・一覧・フッターまで全画面に通すのが、この方向の組み立てです。仕掛けを増やすほど散らかります。
- ヒーローの見出しは特大（3rem 級以上）にし、色面（`--accent` や `--fg` のベタ面・帯）で画面を区切ってください。layout はジャンルの既定に縛られず、案ごとに変えて構いません。
- 一覧に magazine を使う場合は、画像主役バリアントのブログ「マガジン」の重ね方（`.card-media` の全面化、写真のないカードの扱い）がそのまま使えます。写真はベタ面の地やグレースケールで、素材として扱って構いません。
- 出発点の例（ポスター）: 白地に黒と赤1色 — `--bg: #ffffff`、`--fg: #141414`、`--accent: #c90510`、`--accent-fg: #ffffff`、`--accent-soft: #f7e9e7`、`--border: #141414`、角丸は 0、影は付けないか、ずらしたベタの硬い影にします。見出しはゴシックの太字です。ダーク側は黒地に反転させます。
- 方向が「見せる」でも、本文の読みやすさ（コントラスト AA、行間）は他の方向と同じく守ってください。本文の柱そのものは傾けません。

### 業種の型（要約）

ユーザーが業種を挙げた場合の、構図と配色の出発点です（キットの `recipes.md` の要点）。共通の型: ヒーローは全幅写真が標準。色は「地の色1色＋業種の色1色」に絞り、フッターは地色か業種色の帯にする。カードは「写真上・タイトル・説明」の縦積みで、その業種で一番見たい情報（価格・時間・実績など）だけを大きく出す。

| 業種 | layout の目安（header / hero / 一覧） | 配色と書体 |
| :--- | :--- | :--- |
| 歯科医院 | inline / stacked / list | 白基調＋紺＋明るい青。ゴシック、見出し太く |
| カフェ | inline / centered / grid | クリーム地＋濃い茶。見出しは明朝 |
| 旅館・民宿 | minimal / centered / list | 生成り＋濃茶＋オリーブ。全体に明朝、行間は広く |
| 美容室 | inline / stacked / grid | 深緑＋濃灰＋ベージュ、差し色にオレンジ |
| 不動産 | inline / stacked / grid | 白＋濃い青。カード内の階調差を強くする（価格を大きく） |
| 写真スタジオ | minimal / stacked / grid（dark が合う） | 黒＋白。色は写真に委ね、UI は無彩色 |
| 学習塾 | inline / stacked / grid | 濃紺＋鮮やかな青＋淡い水色の地 |
| パン屋 | centered / centered / grid | クリーム＋淡ピンク＋茶。見出しは明朝 |
| ビジネス | inline / stacked / grid | 白＋淡水色＋濃青。装飾を排し、枠なしのカード |

### theme.json の規則

- 書ける項目は `name`、`description`、`color_scheme`、`order`、`layout` の5つだけです。1つでも余分な項目（`version`、`author` など）があると SORUS が取り込みを拒否します。
- `name` と `description` は `{"ja": "...", "en": "..."}` の形で、日本語と英語の両方を書いてください。名前はジャンルと雰囲気から付けてください。
- `color_scheme` はユーザーの回答どおり `"light dark"` / `"light"` / `"dark"` のいずれか。
- `layout` はジャンル別既定値を出発点にしてください。複数案を作るときは、案ごとに `layout` の組み合わせも変えて、構図の違いを作ってください。ただし `doc_nav` と `front_sidebar` はドキュメントの性格に紐づく項目です。ドキュメント以外では既定値（false）のままにしてください。
- `order` はジャンル別既定値のままで構いません。複数案はユーザーに選んでもらう選択肢なので、全案で同じ値で問題ありません。

### 品質の作り方（トークンの差し替えでは品質になりません）

テーマの品質は、色や書体を選ぶことでは決まりません。次の順で作ってください。

1. **設計システムを先に決める**: 書体の階調（見出し大→見出し小→本文までの段差の数値）、余白のリズム（間隔の基準単位）、そのテーマのモチーフ（罫の使い方、色面の使い方、番号やラベルの扱いなど、2〜3個の設計上の決め事）。これを決めずに部品を書き始めないでください。
2. **構図を方向ごとに設計する**: ヒーローの形、一覧の形（行か、カードか）、記事ページの形は、既定値のままにせず、そのジャンルと雰囲気に合う形を選んでください。`layout` の選択（header_style、hero_layout、article_list）も構図の一部です。CSS 側の造形と合わせて、案ごとに違う組み合わせにしてください。
3. **全コンポーネントに設計システムを適用する**: ヘッダー、ヒーロー、一覧、記事本文（見出し・引用・コード・表・リスト・画像）、目次、コールアウト、タブ、FAQ、添付、ギャラリー、関連記事、ページネーション、ドキュメント表示、検索、404、フッターのすべてに、同じ階調・余白・モチーフで見た目を付けてください。1つでも既定のままの部品があると、そこで品質が切れます。
4. レシピはトークンの出発点にすぎません。レシピの色を使っても、設計システムと全適用がなければ「色の違う同じデザイン」になります。
5. 業種の型を使うときも、設計システムと全適用は省略しません。型は構図と情報の優先順位の素材であり、品質の上限ではありません。既存のテンプレート集と同レベルを目指さず、型に設計システムを掛け合わせて超える仕上がりにしてください。

### 守るのは最小限（それ以外は自由です）

- 本文が読めることだけは守ってください: 本文の行間は 1.8 前後、文字と背景のコントラストは AA 以上、本文は 1rem 以上。
- それ以外の様式（色の使い方、装飾、見出しの扱い、技法の数や組み合わせ）は自由に決めてください。この指示書は様式を規定しません。あなたの考える、そのジャンルらしい一番良い見た目を作ってください。
- **CSSの引き出しは広い。** 色・書体・罫だけで設計しないこと。仕様の範囲でも、グラデーション（地・文字への background-clip）、mix-blend-mode での写真と文字の重ね、輪郭文字（-webkit-text-stroke）、縦書き（writing-mode）、回転・ずらし（transform）、clip-path の切り欠き、filter での写真の白黒化・デュオトーン、mask のフェード、@keyframes の小さな動き、position: sticky、:nth-child のリズム、疑似要素の大きな装飾文字、data: URL の SVG フィルタ（紙質感・ゆがみ。本体仕様 §4 で公式の手段）、などが使える。加えて土台のテクニックとして、text-wrap: balance（見出し）/ pretty（本文）、color-mix() でトークンから階調を体系的に作ること（16進数を手で増やさない）、グラデーションで作る文様（青海波・市松・網点。写真がなくても面が作れる）、@supports による段階的強化（基本形を先に書き、対応ブラウザだけ強める）、組版の細部（font-feature-settings の等幅数字、line-break: strict、下線のオフセットと太さ）、:has() で子の状態から親を変えること、も標準装備として使う。文様と color-mix は、写真がなくても面と階調を作れる土台の技法です。引き出しの多さが表現の上限を決めます。

### theme.css の規則

- `:root` で次の19トークンをすべて定義してください（レシピに含まれています）。
  色: `--bg --surface --fg --muted --border --accent --accent-fg --accent-soft --mark --code-bg --code-fg`
  書体: `--font-body --font-heading --font-mono`
  形・幅: `--radius --radius-lg --content-width --prose-width --shadow`
- 配色モードに dark を含む場合は、最上位の `@media (prefers-color-scheme: dark)` の `:root` で色の11トークンを再定義してください（レシピに含まれています）。light のみの場合は、ダーク用のブロックは書かないでください。
- `--accent` を好きな色に変えた場合は、`--accent-soft` もその色の同系の淡色に寄せると統一感が出ます（バッジや注意書きの地色に使われます）。変えた場合は両方のコントラストを確かめてください。
- 部品の見た目は、次のセクション順で書いてください: ヘッダーとナビ → トップ → 記事一覧（カード） → 記事詳細と本文 → 本文の部品（目次・注意書き・タブ・図表・カード・FAQ・ギャラリー・添付・関連記事） → ドキュメント表示 → 検索と404 → フッター → 狭い画面への対応。
- セレクタに使えるのは公開クラスだけです。次が完全な一覧で、この一覧にないクラスは使えません（クラス名を推測で作らないでください）:
  `.article .article-header .article-title .attachment-card .attachment-cards .attachment-meta`
  `.attachment-name .attachment-type .attachments .attachments-title .author .badge`
  `.breadcrumb .callout .callout-body .callout-caution .callout-important .callout-note`
  `.callout-tip .callout-title .callout-warning .card .card-body .card-excerpt`
  `.card-grid .card-grid--list .card-grid--magazine .card-media .card-title .category-nav`
  `.container .disabled .doc-card .doc-cards .doc-cta .doc-cta-actions`
  `.doc-cta-body .doc-faq .doc-faq-a .doc-faq-item .doc-faq-q .doc-layout`
  `.doc-main .doc-pager .doc-pager-label .doc-pager-link .doc-pager-next .doc-pager-prev`
  `.doc-pager-title .doc-sidebar .doc-sidebar-collapsible .doc-sidebar-links .doc-sidebar-nav .doc-sidebar-summary`
  `.doc-sidebar-title .doc-tab .doc-tab-list .doc-tab-panel .doc-tab-title .doc-tabs`
  `.footer-sitemap .footer-sitemap-col .footer-sitemap-heading .footer-sitemap-inner .footer-sitemap-links`
  `.empty .front-card .front-card-body .front-card-excerpt .front-card-media .front-card-title`
  `.front-cards .front-gallery .front-hero .front-hero--centered .front-hero--split .front-hero-actions .front-hero-btn .front-hero-btn--secondary .front-news`
  `.front-news-more .gallery-count .gallery-item .gallery-more .gallery-more-button .has-submenu .header-inner`
  `.hero .is-current-parent .lead .masonry-grid .math-display .math-inline`
  `.mermaid .mermaid-diagram .meta .nav-toggle .nav-toggle-icon .nav-toggle-label .not-found .page .page-status`
  `.page-title .pagination .photo-gallery .prose .related-article-body .related-article-card`
  `.related-article-grid .related-article-media .related-articles .result-count .scholarly-meta .search-form`
  `.search-form-large .search-hit .search-hits .site-footer .site-header .site-header--centered`
  `.site-header--minimal .site-menu .site-submenu .site-title .snippet .submenu-caret .submenu-toggle .submenu-toggle-label .toc .toc-title`
- 状態は属性セレクタで表します: 現在地は `[aria-current="page"]`、タブの選択中は `[aria-selected="true"]`、ページネーションの無効状態は `.disabled` です。
- `h1`・`a`・`code` などの要素名を単独のセレクタにしないでください（`.prose h2` のように公開クラスの下に置きます）。
- ヒーローのボタン（`.front-hero-btn`、副ボタンは `.front-hero-btn--secondary`、並びは `.front-hero-actions`）も公開クラスです。通常の部品と同じように見た目を変えられます。
- 一覧カードの中の `.badge` は横幅いっぱいに伸びることがあります。`.card .badge { align-self: flex-start }` を入れてください。画像のないカードの余白には `.card-media, .front-card-media, .related-article-media { background: var(--accent-soft) }` が馴染みます。
- ヘッダーが minimal のときは検索ボタンが潰れることがあります。`.search-form button { white-space: nowrap; flex: none }` を入れてください。
- ヘッダーが centered のとき、古い SORUS では検索フォームが縦に大きく伸びることがあります（本体側で修正済み）。伸びる場合は `.search-form input` と `.search-form button` に `height: 40px` を固定してください。
- ジャンルがドキュメント以外でも、ドキュメント表示と本文の部品には最低限の見た目を付けてください（テーマを替えた人の記事が無地にならないためです）。
- 土台（SORUS 本体の基本 CSS）の既定の振る舞いを前提にしてください。基本 CSS は `@layer sorus-base` の中にあるため、テーマの規則は詳細度に関係なく優先されます。土台が既に持つ並びを再宣言すると上書きして壊れることがあるので、変えたい所だけを書いてください。主な既定は次のとおりです。
  - `.container` はページの柱です（幅 `--content-width` で中央寄せ済み）。通常は触りません。
  - `.front-hero` は既定で本文幅（`--prose-width`）に制限され、中央に寄っています。全幅にしたい場合は、幅と左右の余白の指定を解除してください。
  - `.card-grid` は既定で自動の複数列（最小 280px）です。`--list` は縦の行並び、`--magazine` は先頭のカードが大きくなる構成です。`--list` の各行は横並びで、`.card-media` が左に 240px 固定、`.card-body` がその右に付きます。
  - `.card-media img` は既定で 16:9 の全面表示（object-fit: cover）です。
  - ナビの現在地（`.category-nav a[aria-current="page"]`）は既定でピル型（`--accent-soft` の地、角丸 999px）です。下線などで示す場合は、地色と角丸も一緒に上書きしてください。
  - トップのヒーローの見出しは、`.front-hero` の中にある `.article-title` です。
  - ダーク側のブロックで変えられるのは色だけではありません。`--shadow` など色以外のトークンをダーク側で変えても構いません（色11トークンの再定義は必須、それ以外は任意です）。
  - `.front-hero` を広げる場合、柱の中では `--content-width` が上限です。画面幅いっぱいに広げるには、負の余白で柱からはみ出す書き方が要ります。
- 主な部品の内部構造は次のとおりです（リンクの扱いを推測しなくて済むよう、事実だけを挙げます）。
  - `.hero` はヒーロー画像を包む figure 要素で、`.front-hero` の中にあります。
  - カードは、画像のリンクである `.card-media`（中に img。画像がないときは空）と、`.card-body`（バッジのリンク `.badge`、見出し `.card-title` の中のリンク、抜粋、メタ情報）の組です。タイトルの見た目を変えるときは `.card-title a` にも効かせてください。フロントのカードは構造が少し違います（次の項目）。
  - フロントのカード（`.front-cards` の中の `.front-card`）は、画像のリンクである `.front-card-media` と、`.front-card-body`（見出し `.front-card-title` の中のリンク、抜粋 `.front-card-excerpt`）の組で、縦積み（メディアが上、本文が下）です。通常のカードと違い、バッジはありません。土台で枠と影が付いています。
  - 目次（`.toc`）とドキュメントのサイドバー（`.doc-sidebar-links`）の中身は、リンク（a 要素）のリストです。ページネーションの現在ページはリンクではなく、`aria-current="page"` が付いた要素です。
  - `.front-news` の中身は通常の記事一覧（`.page-title` とカードの一覧）で、専用の内側クラスはありません。固有の対象は節の外枠と `.front-news-more` だけです。
  - layout と修飾クラスの対応: header_style が centered のとき `.site-header--centered`、minimal のとき `.site-header--minimal` が付きます（inline のときは修飾クラスなし）。hero_layout が split のとき `.front-hero--split`、centered のとき `.front-hero--centered` が付きます。centered ヒーローの中央寄せ（見出し・本文・ボタンの寄せ）は土台が行うので、テーマ側で寄せ直す必要はありません（本文中のリストや表などは土台が左寄せに戻します）。split ヒーローの左右の比率は土台側の構成なので、テーマからは写真の比率と見出しの造形で応えてください。
- 禁止事項: `@import`、`@layer`、`color-scheme` プロパティ、外部URL（`http:`、`https:`、`//` で始まるもの）、JavaScript、絵文字。本文やメニューを `display: none` で隠すことも禁止です。
- 文字と背景のコントラストは WCAG AA（4.5:1 以上）を守ってください。レシピの値は検証済みです。`--accent` を変えた場合は、`--bg`・`--surface`・`--accent-fg` との組み合わせを確かめてください。コントラスト比は各色の相対輝度から計算します。相対輝度は、RGB の各成分を 0〜1 に直して線形化（成分 c が 0.04045 以下なら c/12.92、そうでなければ ((c+0.055)/1.055) の 2.4 乗）し、L = 0.2126×R + 0.7152×G + 0.0722×B で求めます。比は（明るい方の L＋0.05）÷（暗い方の L＋0.05）です。目分量ではなく、必ず計算して確かめてください。AA を担保する対象は本文まわりの次の組み合わせです: fg と bg、fg と surface、fg と accent-soft、muted と bg、muted と surface、accent と bg、accent と surface、accent-fg と accent、code-fg と code-bg、fg と mark。写真の上に重ねる文字は写真の明るさに依存するので計算の対象外とし、下地のグラデーションで読みやすさを確保してください。半透明の色（color-mix で薄めた地など）の上に文字を置く場合は、その色を実際の下地（`--bg` や `--surface`）と合成した後の色でコントラストを計算してください。

### 出力の形式

1. `theme.json` の全文をコードブロックで。
2. `theme.css` の全文をコードブロックで。
3. 自己チェックの結果: 技術的な規則（トークン、セレクタ、禁止事項、コントラスト）を1項目ずつ照合し、守れているか報告してください。守れていない項目があれば、出力前に直してください。見た目については、合格・不合格ではなく、あなたが何を狙ってどう作ったかを一言添えてください。
4. 仕上げは、次のどちらかで行ってください。
   - **SORUS の MCP ツール（`cms_install_theme` など）が使える場合**: テーマIDの名前のフォルダに2ファイルを入れた Zip を作り、Base64符号化して `cms_install_theme` の `zip_base64` で取り込んでください。取り込みが成功したら、テーマIDと名前をユーザーに報告し、ユーザーが適用まで頼んでいる場合は `cms_activate_theme` で適用してください（適用は公開サイトの見た目を即座に変えるので、頼まれていない場合は適用せず、取り込みまでで止めて確認を取ってください）。最後に「サイトを開き直すと新しいテーマになっています」と案内してください。
   - **MCP が使えない場合**: ユーザー向けに取り込み手順を案内してください: 「2つのファイルをフォルダに入れて Zip にし、SORUS の管理画面『設定 > 外観 > テーマ > 独自テーマの追加』から取り込んでください。フォルダ名がテーマのIDになります（英小文字と数字とハイフンだけを使ってください）」
