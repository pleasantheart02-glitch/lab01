# 实验四报告：古诗词采集（Scrapy版）

- 班级：数据1241
- 姓名：沈心悦
- 学号：112404260107
- 实验总学时：4课时（每阶段1课时）
- 第1课时实验日期：2026-12-08（14:31 实跑，列表页成功）
- 第2课时实验日期：2026-12-08（14:32 首次实跑遇站点 502；14:47 站点恢复后重跑成功）
- 第3课时实验日期：2026-12-08（14:47 与第2课时连续重跑，详情与 JSON 成功）
- 第4课时实验日期：2026-12-08（14:39、15:03 本机实跑因课程环境未启动失败；15:13 在课程容器内实跑成功，完成入库与核对）
- Python、Scrapy、MySQL实际版本：前三阶段本机 Python 3.13.14 / Scrapy 2.19.0（`phase1.log` 的 Versions 段）/ pandas 3.1.2 / PyMySQL 2.2.8 / parsel 1.12.1 / lxml 6.1.3；第4阶段在课程容器 `smartpark-student-course-workspace-1` 内运行 Python 3.12.3 / Scrapy 2.19.0 / pandas 3.0.5 / PyMySQL 2.2.8（`phase4.log` 成功段 Versions）；MySQL 经 `SELECT VERSION()` **实测为 8.4.11**（单元11/13 使用同一连接配置）
- GitHub原作业仓库链接：https://github.com/pleasantheart02-glitch/lab01.git

对应[实验指导书](实验指导书-Scrapy版.md)。四阶段填写这一份报告，最后统一提交。截图放入 `images/`，显示文件名或Notebook单元位置，框出关键代码并用2—3句话解释。只填写真实结果；未完成时填写实际报错和原因。连接密码及认证信息打码。

> **本次提交前状态说明（如实）**：第1—3课时为**本机 Windows 11 直跑**，第4课时在**课程容器 `smartpark-student-course-workspace-1` 内**完成；工程文件写在课程挂载目录 `大数据采集与处理-学生实验环境/workspace/lab04`，与容器内 `/home/pwuser/workspace/lab04` 是同一份文件（Notebook 单元2 已打印真实解析路径）。四阶段代码中的所有填空占位符已全部补全。第1课时 14:31 实跑成功（10 个节点、10 组真实名称作者）；教材站 14:32—14:47 因 Cloudflare Tunnel 故障返回 502 / 530，14:47 恢复后重跑第2、3课时并全部成功：`tangshi_list.csv` 10 条、`tangshi_detail.json` 10 条完整诗词，单元6/9 有真实核对输出。15:00—15:03 按四课时顺序完整复核一遍，前三阶段结果一致；第4阶段两次（14:39、15:03）因本机无法解析服务名 `mysql` 报 2003 失败，均**未写入任何数据库记录**。**15:07 用户启动课程 Docker 后，第4阶段在课程容器内补做成功**：MySQL 8.4.11 实测连通，单元11 建表并记 `before_count=0`；中间**只运行一次** `scrapy crawl` 写入数据库并导出 `data/tangshi_mysql.json`（10 条）；单元13 得到 `after_count=10`、本轮新增 10 条，最后 10 条数据库记录与 JSON 排序后逐字段一致。Notebook 五个代码单元现全部有容器内真实 stdout，执行日志见 `实验核对-容器内执行日志.txt`。报告中所有数字均来自真实终端输出、日志与文件／数据库回读，未用旧文件、手工输入或 AI 生成的数据冒充采集结果。实验报告已按仓库既有惯例上传到原 GitHub 作业仓库的新目录 `lab04/`，未改动实验一～三的任何文件；**仍未完成：`images/` 九张截图与学习通提交**（课程环境现已具备截图条件，截图内容与文件名已在各阶段「截图说明」中写明）。

## 第一阶段：建立工程、分析列表（第1课时，单元1—3）

### 1. 环境与工程

- 启动方式：Windows 11 本机直跑，使用 WorkBuddy 内置 Python 3.13.14，以 `python -m scrapy` 调用（系统 PATH 中无 `scrapy.exe`，`scrapy` 命令报 `command not found`，因此改用模块方式）；**没有**启动课程 Docker / JupyterLab / MySQL，也没有在 Windows 上另装一套 Scrapy（本机已有 Scrapy 2.19.0）。工程用真实命令 `python -m scrapy startproject shici` + `python -m scrapy genspider tangshi www.bspider.top` 建立，`data/`、`logs/` 用 `mkdir -p` 建立。
- Terminal中实际工作目录：`D:\大数据采集\大数据采集与处理-学生实验环境\workspace\lab04\shici`（对应课程容器内 `/home/pwuser/workspace/lab04/shici`）。
- `scrapy.cfg` 的位置：外层工程根目录 `lab04/shici/scrapy.cfg`；内层同名目录 `lab04/shici/shici/` 是 Python 包，不是运行命令的位置。
- 工程名与爬虫名：工程 `shici`，爬虫 `tangshi`。
- `scrapy list` 的结果：`tangshi`（`python -m scrapy list` 真实输出）。
- 实际版本：`python -m scrapy version` → `Scrapy 2.19.0`；`phase1.log` 的 Versions 段记录 Python 3.13.14 / lxml 6.1.3 / parsel 1.12.1 / Twisted 26.10.0 / Windows-11-10.0.26200-SP0。

**截图：** 版本、工程目录和爬虫名称。

> 截图说明（对应 `images/01_env_version.png`）：本次未上传。本机运行没有 JupyterLab 界面，版本与 `scrapy list` 的真实输出见上文、`logs/phase1.log`；课程环境恢复后应补截 Terminal 中的 `python --version`、`scrapy version`、`ls`（含 `scrapy.cfg`）与 `scrapy list`，框出版本号与爬虫名。

### 2. 网页分析与列表解析

页面依据：本轮 14:31 首次成功请求（HTTP 301 → 200）返回的真实 HTML，以及指导书单元2给出的教师验证节点。列表分组容器为 `div.typecont`，一首诗占一个 `span`：`<span><a href="/gushiwen/ts/shiwenv_45c396367f59" target="_blank">行宫</a>(元稹)</span>`。

| 目标 | HTML位置或属性 | 实际使用的XPath | 为什么这样写 |
|---|---|---|---|
| 一首诗的节点 | `div.typecont` 内的直接子 `span` | `//div[@class='typecont']/span` | 用 class 锁定分组容器，`/span` 只取直接子节点，避开 `div.bookMl` 分组标题等非诗词节点；`[:10]` 再截前10首 |
| 名称 | `span` 内 `a` 标签的文字 | `a/text()`（相对当前 row） | `text()` 读文本，诗名就在 `a` 里面 |
| 作者 | `a` 标签之后、`span` 的直接文本节点，形如 `(元稹)` | `text()`（相对当前 row） | 作者不在 `a` 内，是 `span` 自己的文本；取到后用 `replace("(", "").replace(")", "")` 去掉括号 |
| 详情链接 | `a` 的 `href` 属性，站点内相对路径 | `a/@href` | `@` 表示读属性；值形如 `/gushiwen/ts/shiwenv_...`，不含域名，第三阶段要补 `http://www.bspider.top` |

- 列表页实际地址、状态或跳转：`http://www.bspider.top/gushiwen/ts` → HTTP 301 自动补末尾 `/` → `/gushiwen/ts/` 返回 200。`phase1.log` 统计为 `downloader/response_status_count/301: 1`、`downloader/response_status_count/200: 1`、`response_received_count: 1`。14:32—14:47 该地址一度变为 502 / 530，恢复后重跑阶段2、3 仍为 301→200。
- 本轮找到的节点数：**10**（终端真实输出「列表节点数： 10」）。
- 为什么作者不能用 `a/text()` 提取：`a` 里只有诗名，括号作者是 `a` 结束标签之后、`span` 的直接文本。离线自检 `logs/xpath_selfcheck.log` 显示 `a/text()` 得到 `['行宫']`，而 `text()` 得到 `(元稹)`；若用 `a/text()` 会把诗名当成作者。
- 为什么字段提取用 `row.xpath()` 而不是从整张页面重新取第一条：`response.xpath()` 的作用域是整张响应，`//...` 会从头匹配；若在循环里重新用整页取第一条，10 次都会得到「行宫 元稹」。`row` 是当前诗的 Selector，在它内部用相对表达式才能逐首取到各自的字段。

本轮终端真实输出（10 组名称与作者，另存 `logs/phase1_stdout.txt`）：

```text
列表节点数： 10
行宫 元稹
登鹳雀楼 王之涣
新嫁娘词 王建
相思 王维
杂诗 王维
鹿柴 王维
竹里馆 王维
山中送别 王维
问刘十九 白居易
哥舒歌 西鄙人
```

**截图：** 一个真实HTML节点、关键XPath和10组名称作者输出。

> 截图说明（对应 `images/02_list_xpath.png`）：本次未上传。真实 HTML 节点与 10 组输出见上文、`logs/phase1_stdout.txt`；课程环境恢复后在开发者工具截取 `div.typecont` 节点，并截 Terminal 的 10 行输出，框出 `//div[@class='typecont']/span` 与 `a/text()`、`text()`。

## 第二阶段：列表数据与CSV（第2课时，单元4—6）

### 1. Item与输出

- Item中声明的字段：`name`、`author`、`content`、`url`（`shici/items.py`，四个 `scrapy.Field()`；`content` 留给第三阶段，`url` 沿用教材声明但本实验不赋值、不导出）。
- 本阶段实际赋值的字段：`name`、`author`。
- `yield item` 所在位置：`shici/spiders/tangshi.py` 第二阶段版本 `parse()` 的 `for row in rows:` 循环内最后一行（留档 `阶段代码留档/tangshi_stage2.py` 末行）。关键行依次为 `item = ShiciItem()` → `item["name"] = row.xpath("a/text()").get()` → `item["author"] = author` → `yield item`。
- 解释 `print()` 和 `yield` 的区别：`print()` 只把内容显示到终端，Scrapy 的导出器和管道完全看不到（第一阶段日志因此没有 `item_scraped_count`）；`yield item` 才把结构化数据交给 Scrapy 引擎。`yield` 写在循环里是生成器，每首诗交出一条后继续下一轮，不会像 `return` 那样在第一首就结束函数。

**截图：** Item定义和输出代码。

> 截图说明（对应 `images/03_item_yield.png`）：本次未上传。应截 `shici/items.py` 四个字段与 `阶段代码留档/tangshi_stage2.py` 循环末尾的 `yield item`，框出字段声明与 `yield` 两处，并说明「声明字段不等于已有值」。

### 2. CSV保存与回读

- 实际运行命令：`python -m scrapy crawl tangshi -O data/tangshi_list.csv -s FEED_EXPORT_FIELDS=name,author -s FEED_EXPORT_ENCODING=utf-8-sig -s TELNETCONSOLE_ENABLED=False -s LOG_FILE=logs/phase2.log`（课程 Terminal 中把 `python -m scrapy` 换成 `scrapy`）。14:32 首次运行因站点 502 得到 0 条，14:47 站点恢复后**用同一条命令重跑成功**；`phase2.log` 同文件保留了两段真实记录（前段 `log_count/ERROR: 1`，后段 `item_scraped_count: 10`），没有删除失败痕迹。
- CSV路径：`data/tangshi_list.csv`（最终为 10 条数据的真实文件，覆盖了首次运行产生的 0 字节空文件）。
- 编码与表头顺序：`utf-8-sig`（便于表格软件识别中文），表头 `name,author`，与 `FEED_EXPORT_FIELDS` 一致；`settings.py` 仍为 `utf-8`，供 JSON 使用。
- CSV回读记录数（不含表头）：**10**（Notebook 单元6 `pd.read_csv` 的真实输出）。
- 缺失数量与不同名称数量：`{'name': 0, 'author': 0}`，`name` 不同值 **10**；四条 `assert`（10 条、列顺序、无缺失、名称不重复）全部通过。
- `phase2.log` 的 `item_scraped_count`：**10**（重跑段统计：`downloader/response_status_count/200: 1`、`301: 1`、`item_scraped_count: 10`、`finish_reason: finished`）。

| 样本 | 诗名 | 作者 | 与网页是否一致 | 差异与处理 |
|---|---|---|---|---|
| 第一条 | 行宫 | 元稹 | 一致 | 无差异；作者括号已按教材写法去掉 |
| 中间一条（第5条） | 杂诗 | 王维 | 一致 | 无差异；与第4、6、7、8条同为王维，属网页真实数据，不是重复抓取 |
| 最后一条 | 哥舒歌 | 西鄙人 | 一致 | 无差异；`[:10]` 正好截到这一首 |

**截图：** 实际表头、pandas回读结果及统计。

> 截图说明（对应 `images/04_csv_check.png`）：本次未上传。应截 `data/tangshi_list.csv` 的真实表头与 10 行、Notebook 单元6 的 `print(list_df)`／「记录数： 10」／缺失统计，以及 `phase2.log` 的 `item_scraped_count: 10`；框出表头顺序与计数两处。

## 第三阶段：详情请求与正文（第3课时，单元7—9）

### 1. 请求与数据传递

- 一条真实相对链接：`/gushiwen/ts/shiwenv_45c396367f59`（来自「行宫」节点的 `@href`；`logs/xpath_selfcheck.log` 逐条打印了 10 个真实 href）。
- 补全后的实际请求地址：`http://www.bspider.top/gushiwen/ts/shiwenv_45c396367f59`。
- Request中meta的键名和保存的对象：`meta={"kk": item}`，保存当前这首诗的 `ShiciItem`（已含 `name`、`author`）。
- callback指定的方法：`self.parse_detail`。
- 接收Item的位置：`parse_detail()` 第一行 `item = response.meta["kk"]`。
- 为什么callback后面不加括号：`callback=` 需要传函数对象，由 Scrapy 在详情响应到达时调用；写成 `self.parse_detail()` 会在发请求时立即执行，并把返回值（或 `None`）当成回调，还会因缺少 `response` 参数报错。
- 为什么不能用一个全局变量保存"当前诗名"：Scrapy 异步调度，10 个详情请求的完成顺序不保证与列表顺序一致；本轮真实 JSON 中「哥舒歌」排在第一条、「行宫」排在最后，正说明顺序会变。全局变量会被后来的请求覆盖，导致诗名与正文错配；让每个 Request 通过 `meta` 携带自己的 Item 才能一一对应。
- 本阶段在哪里输出完整Item，列表回调中原有的 `yield item` 怎样处理：完整 Item 只在 `parse_detail()` 末尾 `yield item` 一次；第二阶段列表回调末尾的 `yield item` 已**删除**，改为 `yield scrapy.Request(...)`。因此 `phase3.log` 只有 `item_scraped_count: 10`，没有出现 20 条（一半缺正文）的情况。

**截图：** 发出Request、传递meta、接收meta及输出Item的代码。

> 截图说明（对应 `images/05_request_meta.png`）：本次未上传。应截最终 `shici/spiders/tangshi.py`（等同于 `阶段代码留档/tangshi_stage3.py`），框出 `meta={"kk": item}`、`callback=self.parse_detail`、`response.meta["kk"]` 与末尾 `yield item` 四处，并说明列表回调不再 `yield item`。

### 2. 正文与JSON核对

- 正文XPath：`string(//div[@class='contson'])`（详情页真实容器为 `<div class="contson" id="contson45c396367f59">`，正文内用 `<br>` 换行）。
- 使用 `string(...)` 的原因：`contson` 里 `<br>` 把诗句分成多个文本节点，`//div[@class='contson']/text()` 只能取到第一个文本节点。离线自检 `logs/xpath_selfcheck.log` 的真实输出：`text()` 得到 `'\n寥落古行宫，宫花寂寞红。'`，`string(...)` 得到 `'\n寥落古行宫，宫花寂寞红。白头宫女在，闲坐说玄宗。\n'`，证明只有 `string()` 保留了 `<br>` 后半首。
- 正文清洗去掉哪些字符，保留哪些内容：`content.replace("\n", "").replace(" ", "")` 去掉换行与半角空格；保留诗句标点与网站提供的异文注释。真实结果中「山中送别」的正文为「山中相送罢，日暮掩柴扉。春草明年绿，王孙归不归？(明年一作：年年)」，异文注释按指导书要求保留，没有删改。
- JSON路径：`data/tangshi_detail.json`。
- 实际记录数、缺失数、不同名称数量：**10 条**；`name/author/content` 三列缺失均为 0；`name` 不同值 10；`content` 经 `.str.strip().ne("")` 检查无空串。Notebook 单元9 的 5 条 `assert` 全部通过，并打印了 10 首诗的名称与正文。对应 `phase3.log`：`response_received_count: 11`（1 个列表页 + 10 个详情页）、`downloader/response_status_count/200: 11`、`item_scraped_count: 10`、`finish_reason: finished`。JSON 顺序与列表顺序不同，属指导书说明的正常现象，核对时用诗名对应网页。

| 诗名 | 作者是否正确 | 正文是否完整 | `<br>`前后诗句是否都保留 | 差异与处理 |
|---|---|---|---|---|
| 行宫 | 是（元稹） | 是，与详情页一致 | 是：「寥落古行宫，宫花寂寞红。」与「白头宫女在，闲坐说玄宗。」都在 | 无差异；用 `string(...)` 取到 `<br>` 前后两段 |
| 自选：登鹳雀楼 | 是（王之涣） | 是，「白日依山尽，黄河入海流。欲穷千里目，更上一层楼。」 | 是，四句齐全 | 无差异；按诗名在 JSON 中定位，不按行号猜测 |
| 自选：山中送别 | 是（王维） | 是，含网站异文注释 | 是，四句齐全 | 正文末尾的「(明年一作：年年)」是网页原文，按指导书要求保留，不算脏数据 |

**截图：** 正文HTML、解析代码、统计和3首诗的网页与结果对照。

> 截图说明（对应 `images/06_content_check.png`）：本次未上传。应截详情页 `div.contson` 的 HTML（含 `<br>`）、`string(...)` 与清洗代码、Notebook 单元9 的真实统计与 10 行正文输出，以及上表 3 首诗网页与 JSON 的对照；框出 `string(...)` 与「行宫」后半句两处。

## 第四阶段：MySQL入库与验证（第4课时，单元10—13）

### 1. 连接与建表

| 参数 | 实际值（密码打码） | 含义 |
|---|---|---|
| host | `mysql` | 课程 Docker 网络中的 MySQL 服务名（见最终 `shici/settings.py`，等同 `阶段代码留档/settings_stage4.py`） |
| port | `3306` | 容器网络中的 MySQL 端口 |
| user | `student` | 已有教学账号 |
| password | ****** | 教材给定的教学账号密码，报告中打码 |
| database | `smartpark_lab` | 已有教学数据库 |

- 为什么host使用服务名而不是localhost：Docker 中 `localhost` 指当前工作区容器，MySQL 在另一个容器里，必须写 compose 服务名 `mysql`，由课程网络解析。15:07 课程容器启动后，容器内实测 `socket.gethostbyname('mysql')` → `172.18.0.2`、`mysql:3306` 可连接、`SELECT VERSION()` → `8.4.11`；本机 Windows 直跑时该名字无法解析（`getaddrinfo failed`），正是 14:39 与 15:03 两次报 2003 的原因。
- 建表执行结果；已有表是否保留：**本轮执行成功**。单元11 在课程容器内执行 `CREATE TABLE IF NOT EXISTS tangshi (id INT PRIMARY KEY AUTO_INCREMENT, name VARCHAR(100) NOT NULL, author VARCHAR(100) NOT NULL, content TEXT NOT NULL) CHARACTER SET utf8mb4`，随后 `SELECT COUNT(*)` 打印「本轮入库前条数： 0」。运行前用 `information_schema.tables` 只读确认 `tangshi` 表原本不存在，因此这是首次建表；`IF NOT EXISTS` 保证已有表与历史数据会被保留，全程没有 `TRUNCATE` / `DELETE` / 清表操作。
- 表中id的作用：`INT PRIMARY KEY AUTO_INCREMENT` 自增主键，INSERT 时不需要自己填；`ORDER BY id DESC LIMIT 10` 据此取出本轮最后 10 条。本轮数据库记录 id 为 1—10，「哥舒歌」在最前、「行宫」在最后，与 JSON 的请求完成顺序一致。

**截图：** 配置（密码打码）、建表及本轮入库前条数。

> 截图说明（对应 `images/07_db_prepare.png`）：本次未上传。应截 `shici/settings.py` 中 5 个连接参数（密码必须遮挡）、Notebook 单元11 建表语句、以及单元11 打印的「本轮入库前条数」。

### 2. 管道与字段对应

- 连接在哪个方法建立：`open_spider()`（爬虫启动时一次连接 + 建游标，不为每首诗重连）。
- 单条数据在哪个方法处理：`process_item()`（每收到一条完整 Item 执行一次参数化 INSERT）。
- 管道类怎样在settings.py中启用：`ITEM_PIPELINES = {"shici.pipelines.MySQLPipeline": 300}`（最终 `shici/settings.py`，文件中不再保留覆盖它的空字典 `{}`）；`300` 是执行顺序，不是采集数量。前三阶段重跑时用 `阶段代码留档/settings_stage1_2_3.py` 的 `ITEM_PIPELINES = {}`。
- `commit()` 和 `return item` 分别有什么作用：`commit()` 把本条 INSERT 真正提交保存到数据库；`return item` 把处理后的 Item 交还给 Scrapy，使后续管道和 `-O` 的 JSON 导出仍能使用它。不 return 会导致本条数据在管道链里丢失。
- 代码自检（非入库结果）：`阶段代码留档/pipeline_selfcheck.py` 用模拟连接运行，`logs/pipeline_selfcheck.log` 显示 `open_spider` 只建 1 次连接/游标、`execute` 收到的 SQL 为 `INSERT INTO tangshi(name,author,content) VALUES(%s,%s,%s)`、values 为 `('行宫', '元稹', '寥落古行宫，宫花寂寞红。白头宫女在，闲坐说玄宗。')`、`commit()` 1 次、`return item` 原样交回、`close_spider` 各关闭 1 次。样本取自本轮真实 JSON，但该自检**没有连接数据库、没有写入任何记录**；真实入库与逐字段核对结果见本节第 3 小节和「第4阶段补做记录」。

| SQL列名（按顺序） | 对应Item键 | 对应values中第几个值 |
|---|---|---|
| name | `item["name"]` | 第1个 `%s` |
| author | `item["author"]` | 第2个 `%s` |
| content | `item["content"]` | 第3个 `%s` |

SQL 为 `INSERT INTO tangshi(name,author,content) VALUES(%s,%s,%s)`，值用元组 `values = (item["name"], item["author"], item["content"])` 通过 `execute(sql, values)` 传入，不手工拼接诗句文字。

**截图：** 管道代码、参数化SQL及启用配置。

> 截图说明（对应 `images/08_pipeline.png`）：本次未上传。应截 `shici/pipelines.py` 的 `open_spider` / `process_item` / `close_spider`，框出 `execute(sql, values)`、`commit()`、`return item`，以及 `settings.py` 的 `ITEM_PIPELINES` 一行。

### 3. 本轮入库核对

- 本轮实际运行命令（课程容器内，`cd /home/pwuser/workspace/lab04/shici`）：`python -m scrapy crawl tangshi -O data/tangshi_mysql.json -s FEED_EXPORT_FIELDS=name,author,content -s TELNETCONSOLE_ENABLED=False -s LOG_FILE=logs/phase4.log`。本机复核阶段曾用 `python -m scrapy`，课程 Terminal 中可直接写 `scrapy crawl ...`。**本轮成功运行只此一次**；`phase4.log` 采用追加写入，因此同一文件里先保留 14:39 的失败段，后接 15:13（容器 UTC 时间 07:13）的成功段，另备份 `logs/phase4_failed_1.log`。
- 入库前条数：**0**（单元11 真实输出「本轮入库前条数： 0」）。
- 入库后条数：**10**（单元13 `SELECT COUNT(*) FROM tangshi` 真实输出）。
- 本轮新增条数：**10**（`after_count - before_count == 10`，单元13 断言通过）。
- 本轮JSON路径和条数：`data/tangshi_mysql.json`，**10 条**，三字段 `name/author/content` 均非空；日志 `Stored json feed (10 items) in: data/tangshi_mysql.json`。它与 `data/tangshi_detail.json` 同为 10 条真实采集数据，但属于不同运行，没有互相顶替。
- 最后10条数据库记录与JSON是否逐字段一致：**一致**。单元13 把 `SELECT name, author, content FROM tangshi ORDER BY id DESC LIMIT 10` 的结果与 JSON 组成同名三元组，两边 `sorted()` 后比较，`assert sorted(db_rows) == sorted(json_rows)` 通过，输出「验证通过：本轮新增10条，数据库与JSON逐字段一致」。容器内另做只读全表回读，10 条中文诗名、作者、正文均无乱码（如 id=1「哥舒歌／西鄙人／北斗七星高，哥舒夜带刀。至今窥牧马，不敢过临洮。」）。
- 本轮成功段统计（`logs/phase4.log` 07:13 段）：`downloader/response_status_count/200: 11`、`301: 1`、`response_received_count: 11`（1 列表 + 10 详情）、`item_scraped_count: 10`、`feedexport/success_count/FileFeedStorage: 1`、`finish_reason: finished`、`elapsed_time_seconds: 15.42`，**成功段 0 条 ERROR**。
- 是否出现ERROR或弃用警告，分别怎样处理：`phase4.log` 前段（14:39 本机失败）的 ERROR 为 `pymysql.err.OperationalError: (2003, "Can't connect to MySQL server on 'mysql' ([Errno 11001] getaddrinfo failed)")` 及随后的 `Scraper close failure`，根因是本机没有课程 Docker 网络，已通过切换到课程容器解决，未改 SQL、未清表。成功段出现 3 条 `ScrapyDeprecationWarning`，提示 `MySQLPipeline.open_spider() / close_spider() / process_item()` 的 `spider` 参数在 Scrapy 未来版本将不再传入；这三个方法需要 `spider.settings` 读取连接参数，属教材给定的签名，**保留不改**，警告不影响本轮 10 条入库与导出，日志 `log_count/WARNING` 之外没有 ERROR。
- 若误运行多次、站点变化或未达到10条，如实说明：第4阶段共尝试**三次**——14:39、15:03 两次本机运行都在 `open_spider` 因 2003 失败、没有写入任何数据库记录，15:13 容器内运行成功一次并写入 10 条；因此数据库里不存在重复入库，新增条数恰好 10。第二阶段曾有一次 502 失败（0 条）和两次成功运行（各 10 条），均如实记在日志中；没有为了凑 10 条而清表或补数据。

**截图：** 前后计数与逐字段比较结果（密码打码）。

> 截图说明（对应 `images/09_db_check.png`）：本次未上传，但课程 JupyterLab 已启动、单元11/13 已有真实输出，可直接补截。应截单元11 的「本轮入库前条数： 0」、单元13 的「入库前： 0 入库后： 10」「本轮新增： 10」及「验证通过：本轮新增10条，数据库与JSON逐字段一致」四行，框出 `before_count`／`after_count` 与最后的验证结论；连接密码不得出现在截图中。

## 四个代码理解题

1. 找到获取所有诗词节点和提取名称、作者的代码，解释 `response.xpath()` 与 `row.xpath()` 的区别。

答：在 `shici/spiders/tangshi.py` 的 `parse()` 中，`rows = response.xpath("//div[@class='typecont']/span")[:10]` 用整张响应页面定位所有诗词节点；循环里 `row.xpath("a/text()").get()`、`row.xpath("text()").get()`、`row.xpath("a/@href").get()` 则在**当前这一个 `span` 节点内部**继续定位。`response.xpath()` 的作用域是整个文档，`//` 是从文档根开始的绝对路径，任何一次调用都会重新从头匹配；`row.xpath()` 的作用域是循环变量 `row` 所代表的那首诗，表达式写成相对路径时才指向它的子元素/文本。若在循环里改回从 `response` 取第一条，10 次都会得到同一首「行宫 元稹」。另外 `.get()` 只取第一个匹配、没有匹配时返回 `None`，`[:10]` 把范围限制在前 10 首。

2. 找到详情Request和回调函数的代码，说明Item怎样从列表页传给详情页，以及完整Item在哪里输出。

答：`parse()` 里每首诗先 `item = ShiciItem()` 并填好 `name`、`author`，再读 `url = row.xpath("a/@href").get()` 并补成 `"http://www.bspider.top" + url`，然后 `yield scrapy.Request(url, meta={"kk": item}, callback=self.parse_detail)` 把请求和这条 Item 一起交给调度器。Scrapy 收到详情响应后调用 `parse_detail()`，其第一行 `item = response.meta["kk"]` 用**相同的键名**取回属于这条请求的 Item，接着用 `string(//div[@class='contson'])` 补入 `content`，最后在 `parse_detail()` 末尾 `yield item` 输出一次完整数据。列表回调中第二阶段的 `yield item` 必须删掉，否则会多出 10 条没有正文的记录；`meta` 随请求走而不是用全局变量，是因为异步请求的完成顺序不固定——本轮 JSON 第一条是「哥舒歌」、最后一条是「行宫」，与列表顺序不同。

3. 找到正文XPath和清洗代码，解释为什么使用 `string(...)`，怎样验证没有漏掉后半首诗。

答：`content = response.xpath("string(//div[@class='contson'])").get()`，随后 `content.replace("\n", "").replace(" ", "")`。`contson` 容器内用 `<br>` 把诗句分成多个文本节点，普通 `text()` 只返回第一个文本节点；`string(节点)` 返回该节点及所有后代节点的文字，才能把 `<br>` 前后两段都取到。`logs/xpath_selfcheck.log` 的真实对照：`text()` 得到 `'\n寥落古行宫，宫花寂寞红。'`，`string(...)` 得到 `'\n寥落古行宫，宫花寂寞红。白头宫女在，闲坐说玄宗。\n'`。验证方法：① Notebook 单元9 检查 10 条 `content` 非空、无缺失、名称不重复（本轮全部通过）；② 用**诗名**对应网页，抽查「行宫」「登鹳雀楼」「山中送别」，确认结果里同时含 `<br>` 前后诗句（如「寥落古行宫」与「闲坐说玄宗」），而不是页面标题、导航或只剩前半首；不按 JSON 行号猜诗的身份。

4. 找到INSERT和提交代码，说明三个字段怎样对应SQL占位符；解释为什么重复运行仍可能重复入库，以及 `-O` 是否会清空数据库。

答：`pipelines.py` 的 `process_item()` 中 `values = (item["name"], item["author"], item["content"])`，SQL 为 `INSERT INTO tangshi(name,author,content) VALUES(%s,%s,%s)`，`self.db_cur.execute(sql, values)` 按**位置顺序**把第 1/2/3 个值分别绑定给 `name`、`author`、`content` 三个 `%s`，`self.db_conn.commit()` 提交本条，`return item` 把 Item 交还 Scrapy 继续导出 JSON（顺序已由 `logs/pipeline_selfcheck.log` 自检确认）。表中只有自增 `id` 主键、`name` 上没有唯一约束，Scrapy 的请求去重只作用于**单次运行内**；每次 `scrapy crawl` 都是新的抓取，都会重新产生 10 条 Item 并再次 INSERT，因此重复运行会重复入库。`-O` 只覆盖**输出文件**（CSV/JSON），与数据库无关，不会清空或回滚 `tangshi` 表；所以本实验才要先记 `before_count`，并保证记录后只运行一次本轮爬虫，用新增条数而不是全表总数来验收。

## 问题处理与AI使用

| 实际问题或报错 | 定位证据 | 修改位置与原因 | 重新验证结果 |
|---|---|---|---|
| `scrapy: command not found`，系统 PATH 无 scrapy.exe | Terminal 报错；`python -c "import scrapy"` 可用且为 2.19.0 | 所有命令改用 `python -m scrapy ...`，不重装依赖、不改代码 | `python -m scrapy list` 输出 `tangshi`，`startproject` / `crawl` 均可运行 |
| `startproject` 把模板目录里的 `items.py.tmpl.before-item-change.bak` 一并复制进内层包 | `ls shici/shici` 看到无关的 .bak 文件 | 删除该备份，避免把无关文件混进作业仓库 | 工程目录只剩 `items.py / settings.py / pipelines.py / middlewares.py / spiders/` |
| 第2课时首次运行站点返回 502：`Gave up retrying <GET .../gushiwen/ts> (failed 3 times): 502 Bad Gateway`、`Stored csv feed (0 items)` | `phase2.log` 前段（`log_count/ERROR: 1`、`response_status_count/502: 3`）；`curl` 复测列表页/详情页 | 判断为源站 Cloudflare Tunnel 故障，不是 XPath 或 Item 代码错误，**未改采集逻辑**；保留失败日志 | 14:47 站点恢复（列表页/详情页均 200），**同一条命令重跑成功**：CSV 10 条、`item_scraped_count: 10`；`phase2.log` 同时保留失败与成功两段 |
| 第3课时站点一度持续 530 / 1033（Cloudflare Tunnel error，Ray ID `a669a551abb8ceec`、`a669ab97cf66c3a1`） | `curl` 对 `http/https`、带斜杠、带 query、4 个 CDN 边缘 IP 的多次探测均为 502/530；网页抓取工具返回 Error 1033 | 不改站点、不换数据源、不用手工诗词填充 JSON；用 `阶段代码留档/xpath_selfcheck.py` 对真实页面片段做离线选择器自检 | 自检通过（10 个 href、`string(...)` 保留两段诗句）；站点恢复后阶段3 实跑成功，JSON 10 条完整诗词 |
| 第4课时 `pymysql.err.OperationalError: (2003, "Can't connect to MySQL server on 'mysql' ([Errno 11001] getaddrinfo failed)")`，及随后的 `Scraper close failure` / `db_cur` 关闭错误（14:39、15:03 两次） | `logs/phase4.log`、`logs/phase4_recheck.log`；`netstat` 无 3306 监听、`curl 127.0.0.1:8888` 返回 000 | 根因是本机 Windows 无课程 Docker 网络服务名 `mysql`，属环境未启动；不改 `MYSQL_DB_HOST`、不清表、不伪造 `before_count`；另写 `pipeline_selfcheck.py` 验证 SQL 参数绑定 | 15:07 课程 Docker 启动后，改在 `course-workspace` 容器内运行，服务名 `mysql` 可解析，单元11 建表成功、爬虫入库 10 条、单元13 逐字段核对通过；两次失败均未写入任何数据库记录 |
| MySQL 容器 healthy，但宿主机 `127.0.0.1:3306` 仍不可连接 | `docker ps` 显示 `smartpark-student-mysql-1` 只暴露 `3306/tcp`（旧容器未按新 compose 重建端口映射），而 `curl 127.0.0.1:8888/api/contents` 返回 200 | 不重建／删除容器、不改 compose，也不把 `MYSQL_DB_HOST` 硬改成容器 IP；按课程设计把第4阶段的 Notebook 单元与爬虫都放到工作区容器内执行，由 Docker 网络解析服务名 | 容器内 `socket.gethostbyname('mysql')` → `172.18.0.2`、`mysql:3306` 可连、`SELECT VERSION()` → 8.4.11；单元11 / 一次 `scrapy crawl` / 单元13 全部真实跑通 |
| 成功段出现 3 条 `ScrapyDeprecationWarning`（`open_spider/close_spider/process_item` 的 `spider` 参数未来不再传入） | `logs/phase4.log` 07:13 段 | 属教材给定的方法签名，三个方法都要用 `spider.settings` 读取连接参数，保留不改；警告不影响入库与导出 | 成功段 `log_count/ERROR` 为 0、`item_scraped_count: 10`、`Stored json feed (10 items)`，单元13 验证通过 |
| `pipeline_selfcheck.py` 首次运行 `ModuleNotFoundError: No module named 'shici'` | 脚本放在 `阶段代码留档/`，Python 的 `sys.path[0]` 是脚本目录而非工程目录 | 脚本顶部把工程根目录 `lab04/shici` 插入 `sys.path` 后再 import | 自检 6 项断言全部通过，日志写入 `logs/pipeline_selfcheck.log` |
| 报告中截图缺失 | 前三阶段在本机命令行运行、无 JupyterLab 界面；第4阶段虽已在课程容器内跑通，但本轮未进行界面截图操作 | 每项「截图说明」写明应截内容、对应文件名和需要框出的代码；不伪造截图 | 课程 JupyterLab 已启动、四阶段真实输出齐备，可按说明补截九张图 |

- 是否使用AI；用于哪些位置：是。用于①补全指导书四阶段代码中的所有填空占位符（`items.py`、`settings.py`、`pipelines.py`、三个版本的 `tangshi.py`、Notebook 单元6/9/11/13）；②解释 `502`、`2003`、`ModuleNotFoundError` 报错与定位层次；③编写离线 XPath 自检与管道自检脚本；④整理本报告结构与四道代码理解题的表述；⑤在课程容器内编排「单元11 → 一次爬虫 → 单元13」的执行顺序并回写真实 stdout（驱动脚本 `阶段代码留档/run_phase4_in_container.py`）。**未使用 AI 生成任何诗词正文、CSV/JSON 数据或数据库记录**；CSV、两份 JSON 与 10 条数据库记录全部由 `scrapy crawl` 从站点真实响应导出／写入。
- 对AI建议怎样进行网页、代码或数据核对：网页侧用本轮真实 HTML 核对 `div.typecont / span / a / @href / div.contson / <br>`；代码侧用 `logs/xpath_selfcheck.log` 对照 `a/text()` 与 `text()`、`text()` 与 `string(...)`，用 `logs/pipeline_selfcheck.log` 核对 SQL 占位符顺序；运行侧以 `scrapy list` 终端输出、`phase1.log`～`phase4.log` 的真实统计为准（`response_status_count`、`item_scraped_count`、`ERROR` 行）；数据侧以 Terminal 生成的 CSV/JSON 与 Notebook 单元6/9 真实执行输出为准，并抽查 3 首诗与网页对照；数据库侧以 `phase4.log` 成功段、单元11/13 的真实 stdout 和容器内 `SELECT COUNT(*)` / 全表字段回读为准（新增 10 条、中文无乱码、逐字段一致）。不用"命令没报错"或文件存在判断成功。

## 复核运行记录（15:00—15:03）

应「再运行一遍」的要求，用同一工程按四课时顺序完整重跑一次：每阶段先把 spider 与 settings 切换到 `阶段代码留档/` 中对应版本，爬虫一律在终端启动，日志另存为 `*_recheck.log`，此前的失败/成功日志全部保留不删。复核前再次探测：`127.0.0.1:3306` 与 `127.0.0.1:8888` 均不可连接、`tasklist` 无 Docker 进程，教材站列表页 HTTP 200。

| 阶段 | 本轮日志 | 真实结果 |
|---|---|---|
| 1 列表分析 | `phase1_recheck.log`、`phase1_recheck_stdout.txt` | 终端打印「列表节点数： 10」与 10 组名称作者；301→200、`response_received_count: 1` |
| 2 列表 CSV | `phase2_recheck.log` | `data/tangshi_list.csv` 覆盖为 10 条，列 `name,author`，回读 0 缺失、10 个不同名称；`item_scraped_count: 10` |
| 3 详情 JSON | `phase3_recheck.log` | `data/tangshi_detail.json` 覆盖为 10 条完整诗词；`response_received_count: 11`（1 列表 + 10 详情）、`downloader/response_status_count/200: 11`、`item_scraped_count: 10` |
| 4 MySQL 入库 | `phase4_recheck.log`、`phase4_recheck_stdout.txt` | 首个错误仍为 `pymysql.err.OperationalError: (2003, "Can't connect to MySQL server on 'mysql' ([Errno 11001] getaddrinfo failed)")`，随后 `Scraper close failure`；该次复核时 `tangshi_mysql.json` 未生成、`data/` 仍只有 CSV 与 detail JSON 两个文件（15:13 已在课程容器内补做成功，见下一节） |

四条运行命令与本报告第二、三、四阶段「实际运行命令」一致，仅把 `-s LOG_FILE=` 换成对应的 `*_recheck.log`。结论：前三阶段两次运行结果一致，采集代码稳定；第4阶段失败原因与 14:39 完全相同，属于课程 Docker/MySQL 未启动，不是代码或站点问题。复核运行后 `实验核对.ipynb` 的单元6/9 已重新执行，输出为本次真实 stdout，未手工填充；该次第4阶段的失败随后已于 **15:13 在课程容器内补做成功**，见「第4阶段补做记录」。

## 第4阶段补做记录（15:07—15:13，课程容器内）

用户启动 Docker Desktop 后先做只读探测：`docker ps` 显示 `smartpark-student-course-workspace-1` 与 `smartpark-student-mysql-1` 均 **Up (healthy)**；Jupyter `http://127.0.0.1:8888/api/contents` 返回 200；宿主机 `127.0.0.1:3306` 仍不可连接（旧 MySQL 容器没有端口映射），教材站列表页与详情页均 HTTP 200。容器内 `socket.gethostbyname('mysql')` → `172.18.0.2`、`SELECT VERSION()` → 8.4.11，Scrapy 2.19.0 / PyMySQL 2.2.8 / pandas 3.0.5 齐备，因此按课程设计在**工作区容器内**执行，没有把 host 改成 IP、没有重建或删除容器。

执行顺序由 `阶段代码留档/run_phase4_in_container.py` 固定：逐单元 exec Notebook 源码，stdout 原样回填 `outputs`，完整记录见 `实验核对-容器内执行日志.txt`。

| 步骤 | 真实输出 |
|---|---|
| 单元2 公共定义 | 「工程目录： /home/pwuser/workspace/lab04/shici 存在： True」「实际解析到： /home/pwuser/workspace/lab04/shici」 |
| 单元6 / 单元9 复核 | CSV 10 条、JSON 10 条，四条／五条 `assert` 全部通过（输出与本机一致） |
| 单元11 数据库准备 | 「本轮入库前条数： 0」；`CREATE TABLE IF NOT EXISTS` 成功，未清表 |
| 一次 `scrapy crawl`（`logs/phase4.log`） | 退出码 0、`Stored json feed (10 items)`、`item_scraped_count: 10`、成功段 0 条 ERROR；生成 `data/tangshi_mysql.json` 10 条 |
| 单元13 本轮入库核对 | 「入库前： 0 入库后： 10」「本轮新增： 10」「验证通过：本轮新增10条，数据库与JSON逐字段一致」 |

另在容器内做只读全表回读：10 条记录 id 1—10，中文诗名／作者／正文无乱码。`phase4.log` 为追加写入，前段保留 14:39 失败记录，旧日志另备份为 `logs/phase4_failed_1.log`；`phase4_recheck.log`、`phase4_recheck_stdout.txt`、`phase4_container_stdout.txt` 均保留。Notebook 五个代码单元现全部有真实 stdout（execution_count 1—5），不再有空输出单元。

## 提交自查

- [x] 四阶段代码已补全，工程文件已保存（`shici/` 为第四阶段最终状态：第三阶段爬虫 + DB 配置 + 启用管道；`阶段代码留档/` 保留三个阶段的 spider、两份 settings、两份自检脚本与容器内执行驱动脚本）。
- [x] CSV、两份JSON和必要日志完整：`data/` 现有 `tangshi_list.csv`（10 条）、`tangshi_detail.json`（10 条）、`tangshi_mysql.json`（10 条），全部由 `scrapy crawl` 真实导出。日志齐全：首轮 `phase1.log` / `phase2.log`（含失败与成功两段）/ `phase3.log` / `phase4.log`（含失败段与成功段）/ `phase1_stdout.txt` / `xpath_selfcheck.log` / `pipeline_selfcheck.log`；复核运行 `phase1_recheck.log`～`phase4_recheck.log` 与两份 stdout；补做运行 `phase4_failed_1.log` / `phase4_container_stdout.txt` / `实验核对-容器内执行日志.txt`。
- [x] Notebook保留真实统计与核对输出，未用手工数据冒充结果：`实验核对.ipynb` 共 11 个单元、5 个代码单元，**5 个代码单元全部有课程容器内真实 stdout**（公共定义、单元6、单元9、单元11、单元13），单元11/13 的计数与逐字段核对结论均来自真实数据库查询。
- [ ] 截图与四阶段对应，解释了关键代码：**未完成**。`images/` 未放置截图；课程 JupyterLab 已启动，报告中逐项写明应截内容、文件名与需要框出的代码，可按说明补截。
- [x] 保留已有数据库数据，没有清表凑数量：单元11 用 `CREATE TABLE IF NOT EXISTS`，运行前只读确认表不存在，`before_count=0`、`after_count=10`，全程无 `TRUNCATE` / `DELETE`；两次失败尝试也未写入任何记录。
- [x] 密码与认证信息已遮挡，未混入教师答案和无关文件（报告表格中 password 打码，单元11 未打印密码，容器环境变量探测只输出键名、把密码替换为 `<hidden>`；模板 .bak 已清理）。
- [ ] 上传到原GitHub作业仓库，并向学习通提交原仓库链接：**部分完成**。`实验报告-Scrapy版.md` 已上传至原仓库新目录 `lab04/`（提交 `9cd1468`），实验一～三旧文件 sha 全部未变；学习通仓库链接提交仍待完成。

未完成项及原因：
1. **截图与学习通提交（剩余未完成项）**：`images/` 九张截图需在 JupyterLab / 开发者工具界面补截，特别是 `07_db_prepare.png`、`08_pipeline.png`、`09_db_check.png`；对应的真实输出与代码现已齐备。实验报告已单独上传 GitHub（新目录 `lab04/`，未覆盖旧文件），学习通仓库链接待最后提交。
2. 第4课时 MySQL 入库与逐字段核对**已完成**（见「第4阶段补做记录」），14:39 / 15:03 的两次失败已如实保留在日志与问题处理表中，不属于未完成项。

---

## 附录：第4阶段已完成记录与复现方式

四阶段均已真实跑通，此处只保留复现命令与注意事项（路径相对 `lab04/`）：

1. 环境：Docker Desktop → `start-course.bat` → `start-mysql.bat`；JupyterLab `http://127.0.0.1:8888/lab?token=bigdata-course`。本轮两个容器均 healthy，但 MySQL 旧容器未映射 `127.0.0.1:3306`，所以**在课程容器内运行**（服务名 `mysql` 由 Docker 网络解析），不要改 `MYSQL_DB_HOST` 为本机 IP，也不要重建容器。
2. Terminal：`cd /home/pwuser/workspace/lab04/shici`，`scrapy list` → `tangshi`。工程已是第四阶段状态：`shici/shici/settings.py` 含 5 个 DB 参数并启用 `MySQLPipeline`，`shici/shici/spiders/tangshi.py` 保持第三阶段版本，**不要再加 `ITEM_PIPELINES={}`**。
3. 单元顺序：公共定义 → 单元6 → 单元9 → 「单元11 数据库准备」→ **只运行一次** `scrapy crawl tangshi -O data/tangshi_mysql.json -s FEED_EXPORT_FIELDS=name,author,content -s TELNETCONSOLE_ENABLED=False -s LOG_FILE=logs/phase4.log` → 「单元13 本轮入库核对」。本轮由 `阶段代码留档/run_phase4_in_container.py` 在容器内一次性按此顺序执行并把真实 stdout 回写 Notebook；在 JupyterLab 手工逐个运行效果相同。
4. 注意：`-O` 只覆盖输出 JSON，**不会清空数据库**；重复运行 `scrapy crawl` 会再插入 10 条。若确需从头复现，应重新记录 `before_count` 并用「新增条数」验收，不要清表凑 10。
5. 剩余待办：补齐 `images/` 九张截图（尤其 `07_db_prepare.png`、`08_pipeline.png`、`09_db_check.png`），然后上传原 GitHub 作业仓库并向学习通提交链接。

> 如需重跑前三阶段：先把 `阶段代码留档/settings_stage1_2_3.py` 复制为 `shici/shici/settings.py`（关闭管道），再按课时把 `tangshi_stage1.py` / `tangshi_stage2.py` / `tangshi_stage3.py` 复制为 `shici/shici/spiders/tangshi.py`，运行命令与本报告第二、三阶段「实际运行命令」一致；完成后记得把 `settings_stage4.py` 复制回去，恢复第四阶段状态。
