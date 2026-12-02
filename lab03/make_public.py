# -*- coding: utf-8 -*-
"""实验三：把 private_data/ 的三份原始 CSV 导出为 data/ 下的脱敏公开 CSV。

用法：
    python make_public.py                     # 默认 private_data/ -> data/
    python make_public.py --private 路径 --out 路径
Notebook 单元 14 也可以直接 `from make_public import export_all`。

注意：本脚本只做脱敏转换，绝不生成、补写或编造任何采集数据；
缺少原始 CSV 时会报错退出，提示先运行对应的 Notebook 单元。
"""
from __future__ import annotations

import argparse
import csv
import re
from pathlib import Path

SPECS = [
    ("mail_basic.csv", "mail_basic_public.csv", ["发件人", "邮箱", "主题", "时间"]),
    ("mail_pages.csv", "mail_pages_public.csv", ["邮件ID", "发件人", "邮箱", "主题", "时间"]),
    ("mail_details.csv", "mail_details_public.csv",
     ["邮件ID", "发件人", "邮箱", "主题", "时间", "正文", "附件文件"]),
]

HINT = {
    "mail_basic.csv": "单元 5—6",
    "mail_pages.csv": "单元 8—9",
    "mail_details.csv": "单元 12",
}


def _read_csv(path: Path):
    with path.open("r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        return list(reader), list(reader.fieldnames or [])


def _write_csv(path: Path, columns, rows):
    with path.open("w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=columns)
        writer.writeheader()
        writer.writerows(rows)


def _mask_email(value: str) -> str:
    value = value.strip()
    if "@" in value:
        return "***@" + value.rsplit("@", 1)[1]
    return "***" if value else ""


def run(private_dir: Path, out_dir: Path) -> list[str]:
    private_dir = Path(private_dir)
    out_dir = Path(out_dir)

    # 先统一检查输入，避免只导出一半就被当成"已完成"。
    missing = [name for name, _, _ in SPECS if not (private_dir / name).is_file()]
    if missing:
        raise FileNotFoundError(
            "缺少原始 CSV：" + "、".join(missing)
            + "。请先本人扫码实跑 Notebook 的 "
            + "、".join(HINT[m] for m in missing)
            + "；脱敏脚本不会生成示例或伪造数据。"
        )

    tables = {}
    for name, _, _ in SPECS:
        rows, columns = _read_csv(private_dir / name)
        tables[name] = (rows, columns)

    # 统一代号映射：同一原始值在三份公开 CSV 中始终是同一个代号。
    sender_ids: dict[str, str] = {}
    mail_ids: dict[str, str] = {}

    def sender_code(value: str) -> str:
        value = value.strip()
        if not value:
            return ""
        if value not in sender_ids:
            sender_ids[value] = f"联系人{len(sender_ids) + 1:03d}"
        return sender_ids[value]

    def mail_code(value: str) -> str:
        value = value.strip()
        if not value:
            return ""
        if value not in mail_ids:
            mail_ids[value] = f"M{len(mail_ids) + 1:04d}"
        return mail_ids[value]

    # 先按 pages -> details 的顺序登记 ID，保证两文件的代号一致且稳定。
    for name in ("mail_pages.csv", "mail_details.csv"):
        for row in tables[name][0]:
            if row.get("邮件ID"):
                mail_code(row["邮件ID"])
    # 发件人按 basic -> pages -> details 登记。
    for name, _, _ in SPECS:
        for row in tables[name][0]:
            if row.get("发件人"):
                sender_code(row["发件人"])

    out_dir.mkdir(parents=True, exist_ok=True)
    report = []
    for name, public_name, expected_columns in SPECS:
        rows, columns = tables[name]
        if columns != expected_columns:
            raise ValueError(
                f"{name} 表头不符：实际 {columns}，应为 {expected_columns}；请检查 Notebook 是否按顺序运行。"
            )
        public_rows = []
        for row in rows:
            public_rows.append({
                "邮件ID": mail_code(row.get("邮件ID", "")) if "邮件ID" in columns else None,
                "发件人": sender_code(row.get("发件人", "")),
                "邮箱": _mask_email(row.get("邮箱", "")),
                "主题": f"【主题已脱敏·{len(row.get('主题', ''))}字】"
                        if row.get("主题", "") else "",
                "时间": row.get("时间", ""),
                "正文": (f"【正文已脱敏·{len(row.get('正文', ''))}字符】"
                         if row.get("正文", "").strip() else "【空正文】")
                        if "正文" in columns else None,
                "附件文件": "【附件文件名已脱敏】" if row.get("附件文件", "").strip() else ""
                            if "附件文件" in columns else None,
            })
        clean_rows = [{k: v for k, v in r.items() if v is not None and k in expected_columns}
                      for r in public_rows]
        target = out_dir / public_name
        _write_csv(target, expected_columns, clean_rows)
        unique = len({r["邮件ID"] for r in clean_rows if r.get("邮件ID")})
        report.append(
            f"{target.name}: {len(clean_rows)} 行 / {len(expected_columns)} 列"
            + (f"，唯一脱敏ID {unique} 个" if "邮件ID" in expected_columns else "")
        )
    report.append(f"共映射发件人 {len(sender_ids)} 个、邮件ID {len(mail_ids)} 个；原始 CSV 未改动。")
    return report


def export_all(private_dir=None) -> list[str]:
    """Notebook 单元 14 调用入口，返回可打印的信息列表。"""
    return run(Path(private_dir) if private_dir else Path.cwd() / "private_data",
               Path.cwd() / "data")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="生成三份脱敏公开 CSV")
    parser.add_argument("--private", default="private_data", help="原始 CSV 目录")
    parser.add_argument("--out", default="data", help="公开 CSV 输出目录")
    args = parser.parse_args()
    try:
        for line in run(Path(args.private), Path(args.out)):
            print(line)
    except (FileNotFoundError, ValueError) as exc:
        raise SystemExit(f"[未生成公开 CSV] {exc}")
