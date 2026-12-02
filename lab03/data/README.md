# data/ 目录说明

本目录放**三份脱敏公开 CSV**，由实跑后运行 `python make_public.py`（或 Notebook 单元 14）从 `private_data/` 生成：

| 文件 | 来源 | 列数 | 表头 |
|---|---|---|---|
| `mail_basic_public.csv` | `private_data/mail_basic.csv` | 4 | 发件人、邮箱、主题、时间 |
| `mail_pages_public.csv` | `private_data/mail_pages.csv` | 5 | 邮件ID、发件人、邮箱、主题、时间 |
| `mail_details_public.csv` | `private_data/mail_details.csv` | 7 | 邮件ID、发件人、邮箱、主题、时间、正文、附件文件 |

**本次实跑状态（2026-12-02）**：三份公开 CSV 已由单元 14 生成——`mail_basic_public.csv` 10 行 / 4 列、`mail_pages_public.csv` 28 行 / 5 列（唯一脱敏 ID 28 个）、`mail_details_public.csv` 28 行 / 7 列（唯一脱敏 ID 28 个）；共映射发件人 14 个、邮件 ID 28 个，原始 CSV 未改动。**已知缺陷**：第四阶段正文容器选到了整页根节点，公开 CSV 里「正文已脱敏·N字符」的 N 包含页面导航文字，不是纯正文长度，详见报告「问题与解决」。脚本不会生成示例或伪造数据，请不要手工编造 CSV 内容。

脱敏规则：发件人 → `联系人001` 等统一代号；邮箱 → 只保留域名，用户名写 `***@域名`；主题 → `【主题已脱敏·N字】`；正文 → `【正文已脱敏·N字符】`（不含原文一字）；附件文件名 → 已脱敏标记；时间保留；原始邮件 ID → `M0001` 等统一代号，同一 ID 在两份含 ID 的 CSV 中代号一致。

**原始 CSV 永远只留在本地 `private_data/`**，该目录已被 `.gitignore` 忽略。
