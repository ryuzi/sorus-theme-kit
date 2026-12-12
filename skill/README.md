# skill/ — 生成物です

このフォルダは `tools/build_skill.py` が ONE-SHOT.md と tools/validate.py から生成した、スキル形式の派生物です。直接編集しないでください。内容を変えるときは正本（ONE-SHOT.md、tools/validate.py）を直して、キットのルートで次を実行します。

```
python3 tools/build_skill.py
```

## 使い方

`skill/` フォルダを、スキル対応の生成AI環境のスキル置き場にコピーすると、「SORUSのテーマを作って」という依頼で自動的に呼ばれます。中身は ONE-SHOT.md と同じ手順（質問→複数案の生成→選択→調整）に、同梱の検証スクリプト `tools/validate.py` を実行して確かめる進め方が加わったものです。
