# SORUS テーマ制作キット

SORUS（Go製CMS）の見た目＝テーマを、生成AIで「なるべく一発で」作るためのキットです。
プログラミングの知識は要りません。要るのは、普段使っている生成AIと、自分の SORUS だけです。

## 初心者の方へ（作り方）

1. このリポジトリの [`ONE-SHOT.md`](ONE-SHOT.md) を開き、中身を丸ごとコピーして、生成AI（ChatGPT・Claude・Gemini など）のチャットに貼り付けます。
2. 生成AIが最大で4つだけ質問します（ジャンル／雰囲気を一言／配色／見た目の方向：静か・映える）。分かる範囲で答えれば十分で、迷ったら「おまかせ」で構いません。
3. 生成AIがテーマを作ります。
   - SORUS の MCP が接続されている生成AIなら、そのまま「私のサイトに適用して」と言えば、取り込みから適用まで生成AIが行います。
   - そうでない場合は、生成AIが出した `theme.json` と `theme.css` をフォルダに入れて Zip にし、SORUS の管理画面「設定 > 外観 > テーマ > 独自テーマの追加」から取り込みます。

## 作例（samples/）

ONE-SHOT.md で作れるテーマの作例が12つ入っています。フォルダごと Zip にすれば、そのまま取り込めます。

| 作例 | ジャンル | 雰囲気 |
| :--- | :--- | :--- |
| [`samples/washi-blog`](samples/washi-blog) | ブログ | 和紙のように落ち着いた |
| [`samples/clear-docs`](samples/clear-docs) | ドキュメント | 研究ノートのように端正に |
| [`samples/mono-portfolio`](samples/mono-portfolio) | ポートフォリオ | 作品集らしく静かに |
| [`samples/vivid-magazine`](samples/vivid-magazine) | ブログ（画像主役） | 画像を主役に、大きく魅せる |
| [`samples/bungei`](samples/bungei) | ブログ（長文） | 文芸誌のように、読むこと自体を設計する |
| [`samples/yamanoyado`](samples/yamanoyado) | 店舗（旅館・民宿） | 生成りとオリーブで、静けさを設計する |
| [`samples/cafe`](samples/cafe) | 店舗（カフェ） | クリームとコーヒー色で、温かさを設計する |
| [`samples/graphic`](samples/graphic) | 見せる（ポスター） | 特大の文字と黒帯で、デザインそのものを主役にする |
| [`samples/overlap`](samples/overlap) | 実験（CSSの束） | 重ね・差分・縦書き・輪郭文字で、CSSの表現を束ねる |
| [`samples/atelier`](samples/atelier) | 見せる（編集） | 写真の色調を統一し、切り欠きと重ねで見せる |
| [`samples/zero`](samples/zero) | 実験（構成） | シュプレマティズムの平面と色面で組む |
| [`samples/circle`](samples/circle) | 店舗（メニューボード） | 写真を円で切り抜き、メニューのように並べる |

## 構成

| ファイル | 役割 |
| :--- | :--- |
| `ONE-SHOT.md` | 初心者の入口。生成AIに貼るだけの自己完結の指示文 |
| `PROMPT.md` | リポジトリの中で作業する生成AI向けの指示文 |
| `AGENTS.md` | 制作する生成AIが従うルール集（SORUSのテーマ仕様の凝縮） |
| `recipes.md` | ジャンル別の検証済みトークンセット（色を発明させないためのもの） |
| `tools/validate.py` | 検証スクリプト。仕様違反とコントラスト不足を判定する |
| `samples/` | 作例テーマ9つ |
| `NOTES.md` | 制作と改善の記録 |

検証の実行例:

```sh
python3 tools/validate.py samples/washi-blog
```

仕様の正本は SORUS 本体の `docs/theme_development_spec.md`（ryuzi/sorus）です。このキットと食い違う場合は仕様書が正です。
