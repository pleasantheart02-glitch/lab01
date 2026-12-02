# -*- coding: utf-8 -*-
"""上传前清空 Notebook 输出，避免真实邮件内容随 .ipynb 泄露到 GitHub。

用法：
    python clear_outputs.py                    # 默认处理同目录的 qqmail_lab03_playwright.ipynb
    python clear_outputs.py 路径.ipynb
    python clear_outputs.py --dry-run          # 只看会清空多少输出，不改动文件
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

DEFAULT = Path(__file__).resolve().parent / "qqmail_lab03_playwright.ipynb"


def clear(path: Path, dry_run: bool = False) -> int:
    nb = json.loads(path.read_text(encoding="utf-8"))
    count = 0
    for cell in nb.get("cells", []):
        if cell.get("cell_type") != "code":
            continue
        count += len(cell.get("outputs") or [])
        if not dry_run:
            cell["outputs"] = []
            cell["execution_count"] = None
    if not dry_run and count:
        path.write_text(json.dumps(nb, ensure_ascii=False, indent=1), encoding="utf-8")
    return count


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if a != "--dry-run"]
    dry = "--dry-run" in sys.argv
    target = Path(args[0]) if args else DEFAULT
    if not target.is_file():
        raise SystemExit(f"找不到 Notebook：{target}")
    n = clear(target, dry_run=dry)
    if dry:
        print(f"[预览] {target.name} 共 {n} 个输出单元将被清空（文件未改动）")
    else:
        print(f"已清空 {target.name} 的 {n} 个输出；代码单元内容保持不变。")
        print("提示：报告中的证据请改用 images/ 里的脱敏截图，不要把真实输出贴回 Notebook。")
