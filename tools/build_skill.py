#!/usr/bin/env python3
"""Build skill/ from the kit's single source of truth (ONE-SHOT.md).

The kit stays the source; skill/ is a generated derivative. Never edit
skill/ by hand — edit ONE-SHOT.md (or tools/validate.py) and re-run this.
"""
from pathlib import Path
import shutil, sys

KIT = Path(__file__).resolve().parent.parent
SKILL = KIT / "skill"
MARKER = "## ここから下が生成AIへの指示です"

one_shot = (KIT / "ONE-SHOT.md").read_text(encoding="utf-8")
if MARKER not in one_shot:
    sys.exit(f"marker not found in ONE-SHOT.md: {MARKER}")
body = one_shot.split(MARKER, 1)[1].lstrip("\n")

frontmatter = """---
name: sorus-theme
description: SORUS のカスタムテーマ（theme.json と theme.css の2ファイル）を作るスキル。テーマを新しく作る・作り直す・配色や雰囲気を変える依頼で使う。質問は最大4つに絞り、方向の離れた複数案を完成品として生成し、利用者に選んでもらってから調整する。
---

# SORUS テーマ作成スキル

このスキルは sorus-theme-kit の ONE-SHOT.md から `tools/build_skill.py` で生成したものです。正本は ONE-SHOT.md で、このファイルは直接編集しません。

スキルとして実行する環境では、貼り付け版と違って同梱の検証スクリプトを実際に動かせます。各案の自己チェックでは必ず `tools/validate.py`（このフォルダ内のもの）を実行し、エラーゼロを確認してから提示してください。検証を実行できない場合に限り、下のチェックリストで代用し、その旨を報告してください。

---
"""

SKILL.mkdir(exist_ok=True)
(SKILL / "SKILL.md").write_text(frontmatter + body, encoding="utf-8")

tools_dst = SKILL / "tools"
tools_dst.mkdir(exist_ok=True)
for name in ("validate.py", "allowed_classes.txt"):
    shutil.copy(KIT / "tools" / name, tools_dst / name)

(SKILL / "README.md").write_text("""# skill/ — 生成物です

このフォルダは `tools/build_skill.py` が ONE-SHOT.md と tools/validate.py から生成した、スキル形式の派生物です。直接編集しないでください。内容を変えるときは正本（ONE-SHOT.md、tools/validate.py）を直して、キットのルートで次を実行します。

```
python3 tools/build_skill.py
```

## 使い方

`skill/` フォルダを、スキル対応の生成AI環境のスキル置き場にコピーすると、「SORUSのテーマを作って」という依頼で自動的に呼ばれます。中身は ONE-SHOT.md と同じ手順（質問→複数案の生成→選択→調整）に、同梱の検証スクリプト `tools/validate.py` を実行して確かめる進め方が加わったものです。
""", encoding="utf-8")

# self-check: embedded body must match the source exactly
written = (SKILL / "SKILL.md").read_text(encoding="utf-8")
assert body in written, "SKILL.md body diverged from ONE-SHOT.md"
print(f"skill/ built: SKILL.md {len(written)} chars, tools copied")
