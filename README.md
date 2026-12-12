# SORUS テーマ制作キット

SORUSの見た目＝テーマを、生成AIで「なるべく一発で」作るためのキットです。
プログラミングの知識は要りません。要るのは、普段使っている生成AIと、自分の SORUS だけです。

## 作り方

1. このリポジトリの [`ONE-SHOT.md`](ONE-SHOT.md) を開き、中身を丸ごとコピーして、生成AI（ChatGPT・Claude・Gemini など）のチャットに貼り付けます。
2. 生成AIが4つだけ質問します。答え方は緩くて構いません。迷ったら「おまかせ」と答えれば、生成AIが判断します。
   - どんなサイトか: ブログ / ドキュメント / ポートフォリオ のどれか
   - 雰囲気を一言で: 例「海辺のカフェのように明るく」「山の暮らしのように素朴で温かく」。好きな色があれば1色まで添えられます
   - 配色モード: 両方（明るい・暗い）/ 明るいだけ / 暗いだけ
   - 見た目の方向: 静か（読む・探すことが主役）/ 映える（画像が主役で、大きく見せる）/ 見せる（デザインそのものが主役）
3. 生成AIが、方向の違う完成案を複数（目安は4〜5案）作って並べます。その中から、イメージに一番近いものを選んでください。選んだ案は、そのまま使うことも、気になるところを伝えて調整してもらうこともできます。
4. 仕上げは、次のどちらかです。
   - SORUS の MCP が接続されている生成AIなら、そのまま「私のサイトに適用して」と言えば、取り込みから適用まで生成AIが行います。
   - そうでない場合は、生成AIが出した `theme.json` と `theme.css` をフォルダに入れて Zip にし、SORUS の管理画面「設定 > 外観 > テーマ > 独自テーマの追加」から取り込みます。

## 作例（samples/）

ONE-SHOT.md で作れるテーマの作例が9件入っています。フォルダごと Zip にすれば、そのまま取り込めます。各作例の見た目は「見た目」列と、各フォルダの `preview-front.webp`（トップ）／`preview-list.webp`（記事一覧）で、SORUS に取り込む前に確認できます。

| 作例 | 用途 | 雰囲気 | 見た目 |
| :--- | :--- | :--- | :--- |
| [`samples/mono-portfolio`](samples/mono-portfolio) | 写真・作品 | 作品集らしく静かに | <img src="samples/mono-portfolio/preview-front.webp" width="220"> |
| [`samples/bungei`](samples/bungei) | ブログ | 文芸誌のように、読むこと自体を設計する | <img src="samples/bungei/preview-front.webp" width="220"> |
| [`samples/yamanoyado`](samples/yamanoyado) | お店・宿 | 生成りとオリーブで、静けさを設計する | <img src="samples/yamanoyado/preview-front.webp" width="220"> |
| [`samples/graphic`](samples/graphic) | ブログ | 特大の文字と黒帯で、デザインそのものを主役にする | <img src="samples/graphic/preview-front.webp" width="220"> |
| [`samples/overlap`](samples/overlap) | ブログ | 写真と大きな文字が重なり合う、遊びのある大胆な見た目 | <img src="samples/overlap/preview-front.webp" width="220"> |
| [`samples/atelier`](samples/atelier) | 写真・作品 | 色味をそろえた写真を、少し重ねて並べる見せ方 | <img src="samples/atelier/preview-front.webp" width="220"> |
| [`samples/zero`](samples/zero) | ブログ | 赤と黒の大きな色面で組む、ポスターのように強い見た目 | <img src="samples/zero/preview-front.webp" width="220"> |
| [`samples/circle`](samples/circle) | お店・宿 | 写真を円で切り抜き、メニューのように並べる | <img src="samples/circle/preview-front.webp" width="220"> |
| [`samples/sorus`](samples/sorus) | ブログ | 葉の裏の胞子嚢群のように、小さな記録が茎に沿って積もっていく | <img src="samples/sorus/preview-front.webp" width="220"> |

## SORUS の標準テーマについて

SORUS に最初から入っている標準テーマ（ブログ／ドキュメント／マガジン／お店）は、このキットの方法で作ったものを SORUS 本体に収録したものです。このリポジトリには重複を避けて入れていません。実物は SORUS の管理画面「設定 > 外観 > テーマ」で切り替えて確認できます。

## 構成

| ファイル | 役割 |
| :--- | :--- |
| `ONE-SHOT.md` | 入口。生成AIに貼るだけの自己完結の指示文 |
| `PROMPT.md` | リポジトリの中で作業する生成AI向けの指示文 |
| `AGENTS.md` | 制作する生成AIが従うルール集 |
| `recipes.md` | 用途・雰囲気ごとの、配色と書体の見本集 |
| `tools/validate.py` | 検証スクリプト。仕様違反とコントラスト不足を判定する |
| `samples/` | 作例テーマ9件（各作例にプレビュー画像つき） |
| `NOTES.md` | 制作と改善の記録 |

検証の実行例:

```sh
python3 tools/validate.py samples/sorus
```

仕様の正本は SORUS 本体の `docs/theme_development_spec.md`（ryuzi/sorus）です。このキットと食い違う場合は仕様書が正です。
