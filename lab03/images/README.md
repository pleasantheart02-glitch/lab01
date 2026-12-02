# images/ 截图清单（全部需脱敏）

**本次实跑已完成（2026-12-02），但 `images/` 仍没有截图**：实跑器自动保存了 4 张真实页面截图（`private_data/screenshots/step_2/6/9/12.png`），均含账号昵称、完整邮箱和邮件列表原文，未完成打码前不上传；也不用示例图、AI 生成图或来路不明的截图顶替。报告已在每处截图位置如实说明缺项。补齐时按下面清单截图，报告里用相对路径 `images/文件名` 引用。

| 建议文件名 | 对应报告位置 | 内容 | 必须遮挡 |
|---|---|---|---|
| `01_env_version.png` | 第一阶段 1 | 环境启动成功、`playwright` / `pandas` 版本 | 可视化连接地址、认证信息 |
| `02_login_success.png` | 第一阶段 2 | 单元 2 代码与"登录成功"真实输出 | 二维码、昵称、头像、账号 |
| `03_selectors_and_sample.png` | 第二阶段 1 | 邮件行父容器、字段定位代码、1 条脱敏样本 | 发件人、邮箱、主题原文 |
| `04_basic_csv_readback.png` | 第二阶段 2 | `pd.DataFrame()` / `to_csv()` / `read_csv()` 代码与 10 行回读结果 | 表格里的私人字段 |
| `05_basic_samples.png` | 第二阶段 3 | 第一 / 中间 / 最后一条与页面逐字段核对 | 所有私人字段 |
| `06_scroll_batches.png` | 第三阶段 1 | 滚动 / `wait_for_function` 代码与 3 批真实日志 | 日志中出现的邮件信息 |
| `07_dedup_code.png` | 第三阶段 2 | ID 读取、`in seen_ids` 跳过、`set.add()` 代码 | 无（只截代码） |
| `08_dedup_verify.png` | 第三阶段 2 | `nunique()`、`duplicated().sum()`、`重复采集新增：0`、`CSV内容未变：True` | 表格里的私人字段 |
| `09_detail_code.png` | 第四阶段 1 | 进入详情、读正文、`finally` 返回与恢复 `scrollTop` 的代码 | 无（只截代码） |
| `10_detail_verify.png` | 第四阶段 2 | 正文 CSV 条数、正文长度、3 封脱敏核对样本 | **正文原文一律不出现** |

**统一要求**：截图显示文件名或单元位置，关键代码用红框标出；每项在报告中附 2—3 句话解释。任何截图都不得包含二维码、账号密码、Cookie、完整邮箱地址或私人正文原文。上传前用 `git status --short` 确认只有上表这些图片进入 `images/`。
