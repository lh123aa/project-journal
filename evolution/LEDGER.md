# 自我迭代台账 . project-journal

> 由 journal.py 自动生成（2026-12-20T10:32:48），请勿手工编辑；改 ledger.json 后重跑任意 evolve 命令即可重建本视图。
> 用途：记录本 skill 自身在运行中暴露的 bug / 逻辑问题 / 易用性问题及修订历史。
> 闭环流程与治理规则见 references/08-self-evolution.md。

- 当前版本：v1.6.11 . 条目 33 条 (applied 33)

| ID | 日期 | 类别 | 严重度 | 状态 | 标题 | 修复版本 |
|---|---|---|---|---|---|---|
| EV-0001 | 2026-10-09 | bug | high | applied | 案例研究缺少「关键认知与讨论」车道，insight 正文进不了资产包 | 1.0.1 |
| EV-0002 | 2026-10-09 | logic | medium | applied | 问题与解法配对只看 problem 侧 links，解法常被漏配 | 1.0.1 |
| EV-0003 | 2026-10-09 | usability | low | applied | 重复 init 仍提示「补全 CHARTER」，对已有项目是误导 | 1.0.1 |
| EV-0004 | 2026-10-09 | usability | low | applied | NEXT-ACTIONS 模板留空 checkbox，STATE 出现空条目 | 1.0.1 |
| EV-0005 | 2026-10-09 | feature | high | applied | 缺少自我迭代能力：运行中发现的 bug 无处记录，修复无自测门禁与版本追溯 | 1.1.0 |
| EV-0006 | 2026-10-09 | logic | medium | applied | upgrade 无法刷新无 hash 记录的旧项目，PROTOCOL 落后提示永久存在 | 1.1.1 |
| EV-0007 | 2026-10-09 | logic | medium | applied | 记录目录应固定在项目根的子文件夹；且向上找 .git 会把锚点注入到上级仓库 | 1.1.2 |
| EV-0008 | 2026-10-09 | bug | medium | applied | 误报：合规的日记文件名被判为不合规 | 1.1.3 |
| EV-0009 | 2026-10-09 | feature | high | applied | 缺少跨工具全局注册：所有 Agent 工具都能发现并调用本 skill | 1.2.0 |
| EV-0010 | 2026-10-09 | usability | medium | applied | 显性调用口令太长记不住，缺少最短口令表 | 1.2.1 |
| EV-0011 | 2026-10-09 | bug | medium | applied | 全局托管块里出现未转换的 @@ 占位符（转换函数本身被写坏） | 1.2.2 |
| EV-0012 | 2026-10-09 | docs | high | applied | MIT 授权允许他人商用，与不允许商用的要求冲突 | 1.3.0 |
| EV-0013 | 2026-10-09 | usability | medium | applied | GitHub 无法识别 CC BY-NC 授权（平台模板库缺失），且用的是 CC legalcode 而非 SPDX 规范文本 | 1.3.1 |
| EV-0014 | 2026-10-09 | schema | low | applied | add --body-file 与 --id 一起用会重复生成记录文件 | 1.3.3 |
| EV-0015 | 2026-10-09 | docs | low | applied | README 代码块渲染错误 + 版本号与缺陷数硬编码漂移 | 1.3.2 |
| EV-0016 | 2026-10-09 | docs | low | applied | update 子命令不支持 --body-file，补档案正文需手工写 records/ | 1.3.5 |
| EV-0017 | 2026-10-09 | schema | low | applied | AGENTS.md anchor 注入的 journal.py 路径用了错误的旧根目录 | 1.3.4 |
| EV-0018 | 2026-10-09 | docs | high | applied | 授权单轨 CC BY-NC 堵死 B/C/D 变现路径，需双轨化 | 1.4.0 |
| EV-0019 | 2026-10-09 | bug | medium | applied | evolve-apply 非原子 + 并发发布导致版本幽灵（项目记录引用不存在的 v1.3.6） | 1.4.2 |
| EV-0020 | 2026-10-09 | feature | medium | applied | 缺少跨项目批量巡检与批量升级（7 个项目需逐个手工处理漂移） | 1.5.0 |
| EV-0021 | 2026-10-09 | bug | high | applied | 命令 health 崩溃：'Namespace' object has no attribute 'json' | 1.4.1 |
| EV-0022 | 2026-10-21 | feature | high | applied | 新增 Obsidian 可视化驾驶舱与一键安装（setup.py） | 1.6.0 |
| EV-0023 | 2026-10-21 | bug | high | applied | Obsidian 官方签名主体是 Dynalist，验签误判导致首装失败 | 1.6.1 |
| EV-0024 | 2026-10-21 | bug | low | applied | LEDGER.md 顶部版本落后一个 release | 1.6.2 |
| EV-0025 | 2026-12-20 | bug | high | applied | ledger 接受非数值金额，随后 review 汇总时崩溃 | 1.6.3 |
| EV-0026 | 2026-12-20 | logic | medium | applied | ledger --kind 收入/revenue 被静默记为 cost | 1.6.4 |
| EV-0027 | 2026-12-20 | bug | medium | applied | review 指标变化表所有指标共用第一行单位且按写入顺序取期初期末 | 1.6.5 |
| EV-0028 | 2026-12-20 | bug | medium | applied | 最新指标按 CSV 写入顺序而非日期取值，补录旧数据后 latest 回退 | 1.6.6 |
| EV-0029 | 2026-12-20 | bug | high | applied | publish 在 sanitize.txt 替换文字含反斜杠时崩溃（bad escape） | 1.6.7 |
| EV-0030 | 2026-12-20 | bug | medium | applied | --date 不校验合法日期：写命令静默接受畸形日期，review 传入则崩溃 | 1.6.8 |
| EV-0031 | 2026-12-20 | usability | low | applied | 记录 ID 大小写敏感：update --id adr-0001 找不到 ADR-0001 | 1.6.9 |
| EV-0032 | 2026-12-20 | bug | low | applied | add --type experiment --status done 时 experiments.csv 仍写 open | 1.6.10 |
| EV-0033 | 2026-12-20 | bug | low | applied | health 统计日记天数/条目未过滤非 .md 文件 | 1.6.11 |

## EV-0001 案例研究缺少「关键认知与讨论」车道，insight 正文进不了资产包

- 日期：2026-10-09 . 类别：bug . 严重度：high . 状态：applied . 发现于：v1.0.0
- 相关项目：-
- 复现命令：journal.py publish --root 含 insight 档案的项目
- 证据：scripts/journal.py cmd_publish 的 cs 组装未遍历 by_type['insight']

**症状 / 期望**

```
期望：讨论中形成的认知更新（insight）作为「有价值的讨论」进入 CASE-STUDY。
实际：CASE-STUDY 只输出 decision/problem/solution/lesson，insight 仅在 LESSONS.md 附录被压成一行。
```

**修复**

CASE-STUDY 新增「## 3. 关键认知与讨论」并重排后续小节编号；自测补 check「publish 含关键认知车道」。

- 修复版本：v1.0.1（2026-10-09）

## EV-0002 问题与解法配对只看 problem 侧 links，解法常被漏配

- 日期：2026-10-09 . 类别：logic . 严重度：medium . 状态：applied . 发现于：v1.0.0
- 相关项目：-
- 复现命令：journal.py add --type solution --link PB-0001 后再 publish
- 证据：cmd_publish 中 s['id'] in tags 仅取 problem 侧字段

**症状 / 期望**

```
期望：solution 用 --link PB-0001 关联问题后，案例研究里问题下方紧跟该解法。
实际：配对只检查 problem 的 tags/links，导致解法掉到后面的独立小节，叙事断裂。
```

**修复**

改为双向匹配（两侧任一含对方 ID 即配对），并用 paired 集合避免重复输出；自测补 check「publish 按 links 配对问题与解法」。

- 修复版本：v1.0.1（2026-10-09）

## EV-0003 重复 init 仍提示「补全 CHARTER」，对已有项目是误导

- 日期：2026-10-09 . 类别：usability . 严重度：low . 状态：applied . 发现于：v1.0.0
- 相关项目：-
- 复现命令：journal.py init --root 已存在目录
- 证据：cmd_init 结尾的 say 分支未区分 existed

**症状 / 期望**

```
期望：对已存在的记录目录，init 应提示开工流程（resume）。
实际：无论新旧都打印下一步补全 CHARTER.md 的成功线/止损线。
```

**修复**

按 existed 分支输出：已有目录提示 resume 与收工流程；新建目录才提示补全 CHARTER。

- 修复版本：v1.0.1（2026-10-09）

## EV-0004 NEXT-ACTIONS 模板留空 checkbox，STATE 出现空条目

- 日期：2026-10-09 . 类别：usability . 严重度：low . 状态：applied . 发现于：v1.0.0
- 相关项目：-
- 复现命令：journal.py init 后查看 STATE.md 的下一步段
- 证据：templates/NEXT-ACTIONS.md 的空分区各留了一个空 checkbox

**症状 / 期望**

```
期望：无待办时 STATE 的下一步段显示没有未完成事项。
实际：模板里预留的空 checkbox 行被当成待办，STATE 输出空破折号。
```

**修复**

模板改为空分区不留 checkbox（只留标题）；脚本侧解析逻辑不变。

- 修复版本：v1.0.1（2026-10-09）

## EV-0005 缺少自我迭代能力：运行中发现的 bug 无处记录，修复无自测门禁与版本追溯

- 日期：2026-10-09 . 类别：feature . 严重度：high . 状态：applied . 发现于：v1.0.1
- 相关项目：-
- 复现命令：journal.py doctor（v1.0.0 不存在该命令）
- 证据：SKILL.md v1.0.0 无自我迭代章节；无 scripts/selftest.py；无 evolution/；manifest 无版本治理

**症状 / 期望**

```
期望：skill 在使用中暴露的问题能被记录、分级、修复、验证、发布并可迁移到已有项目。
实际：v1.0.0 只有文档，没有台账、没有回归自测、没有版本与迁移机制；问题只能在对话里说一句，随会话蒸发。
```

**修复**

新增自我迭代子系统：evolve/evolve-list/evolve-apply/doctor/upgrade 五个命令、崩溃自动记录、lint 结构性问题检测（--auto-evolve）、22 项回归自测门禁 selftest.py、CHANGELOG 与语义化版本治理、PROTOCOL 契约版本与安全迁移（upgrade 不动历史记录），并补 references/08-self-evolution.md 与 SKILL.md 第 8 节

- 修复版本：v1.1.0（2026-10-09）

## EV-0006 upgrade 无法刷新无 hash 记录的旧项目，PROTOCOL 落后提示永久存在

- 日期：2026-10-09 . 类别：logic . 严重度：medium . 状态：applied . 发现于：v1.1.0
- 相关项目：-
- 复现命令：journal.py upgrade --root <旧版创建且无 protocol_hash 的记录目录>
- 证据：scripts/journal.py cmd_upgrade 的 else 分支：无 protocol_hash 时只写 PROTOCOL.md.new

**症状 / 期望**

```
**期望**：对由旧版 skill 创建、tracker.json 里没有 protocol_hash 的记录目录，upgrade 应把 PROTOCOL.md 刷新到当前契约版本，结束版本落后状态。

**实际**：cmd_upgrade 只在 `当前的 hash == 记录的 hash`（或 --force-protocol）时才覆盖；旧项目没有记录 hash，于是走 else 分支，只写出 PROTOCOL.md.new，原文件不动。

**后果**：lint 的 [EVOLVE] "PROTOCOL.md 契约版本落后" 永远无法消除，每次 lint 都提示，形成长期噪音；用户还要手工合并一个本就由工具生成的文件。

**最小复现**：init 一个记录目录 → 删除 tracker.json 的 protocol_hash 并把 skill_version 改成旧版本 → 跑 upgrade → PROTOCOL.md 未变，lint 仍报落后。

**修复方向**：PROTOCOL.md 是工具生成文件（文件头已声明），升级时应先备份为 PROTOCOL.md.bak-v<旧版本> 再覆盖；只想保留原文件的人用 --keep-protocol 走 .new 分支。
```

**修复**

upgrade 改为先备份再刷新工具生成的 PROTOCOL.md（新增 --keep-protocol 逃生口），消除旧项目永远无法清掉的 [EVOLVE] 提示；补充回归用例（第 23 项）

- 修复版本：v1.1.1（2026-10-09）

## EV-0007 记录目录应固定在项目根的子文件夹；且向上找 .git 会把锚点注入到上级仓库

- 日期：2026-10-09 . 类别：logic . 严重度：medium . 状态：applied . 发现于：v1.1.1
- 相关项目：-
- 复现命令：init --root X/sub/proj/project-journal（X 有 .git，proj 没有）
- 证据：SKILL.md 第3/4.1节与 references/07 的路径写法；scripts/journal.py guess_project_root 的向上探测顺序

**症状 / 期望**

```
**用户约定的存放位置**：项目记录目录就是**当前项目根目录下的一个子文件夹**，即 `<项目根>/project-journal/`，随项目一起提交 git。

**问题 1（docs）**：SKILL.md §3/§4.1 与 references/07 写的是 `<项目>/project-journal/<slug>/`，多了一层冗余 slug —— 记录本来就是一项目一份，且已经在项目内，不需要再按 slug 分层。

**问题 2（logic，更危险）**：guess_project_root 先在 root 起向上 6 层找 .git/AGENTS.md，找不到才用 "project-journal" 路径段回退。
当项目自己**没有 .git**、但上层有（monorepo / 上级仓库 / 上层目录放了 AGENTS.md）时，会返回上层目录，
于是会话锚点被注入到**不属于本项目的 AGENTS.md** 里 —— 相当于让无关项目去跟踪另一个项目的记录。

**最小复现**：构造 `X/.git` 与 `X/sub/proj/project-journal`（proj 无 .git），
执行 init --root X/sub/proj/project-journal → 锚点写到 X/AGENTS.md 而不是 X/sub/proj/AGENTS.md。

**修复方向**：约定优先 —— root 的 basename 是 project-journal 时，项目根直接取上一级；
其余情况才向上有限层（<=3）探测，仍不确定就返回 None 并提示用 --project-root，绝不猜。
```

**修复**

记录目录约定改为项目根下的子文件夹 <项目根>/project-journal（去掉冗余 slug 层），SKILL.md/references 同步；guess_project_root 改为约定优先，不再向上越过项目去命中上级 .git，避免把会话锚点注入到无关仓库；新增 2 项回归用例（锚点不被劫持、cwd 默认位置）

- 修复版本：v1.1.2（2026-10-09）

## EV-0008 误报：合规的日记文件名被判为不合规

- 日期：2026-10-09 . 类别：bug . 严重度：medium . 状态：applied . 发现于：v1.1.2
- 相关项目：haiwai-bianxian
- 复现命令：journal.py lint --root 任意正常项目
- 证据：scripts/journal.py:1183 原为 fullmatch(r d{4}-d{2}-d{2}.md )，反斜杠丢失；实机输出 journal/2026-10-09.md 被报不合规

**症状 / 期望**

```
**现象**：在真实项目（海外变现）里跑 lint 时，它把完全合规的日记文件名报成结构性问题：

    [EVOLVE] (bug/medium) 日记文件名不符合 YYYY-MM-DD.md：2026-10-09.md

**根因**：scripts/journal.py 第 1183 行的正则被写成了 `r"d{4}-d{2}-d{2}.md"`，
反斜杠在编辑过程中丢失（原文应为 `\d{4}-\d{2}-\d{2}\.md`）。
于是该正则几乎匹配任何东西，`not fullmatch(...)` 恒为真 → 每个正常日记文件都被误报。

**影响**：lint 的 [EVOLVE] 提示是自我迭代的输入源，误报会稀释信噪比，
让人开始忽略提示 —— 这比不报更糟。

**同类风险**：同一次编辑可能还有别的正则丢了反斜杠。已全量审计 scripts/journal.py 中
所有 re.* 字面量，仅第 1171 行的 `([0-9]+.[0-9]+.[0-9]+)` 点号未转义（功能等价，一并规范）。

**修复方向**：修正两处正则；并在 selftest.py 增加断言"干净项目的 lint 输出不得包含 [EVOLVE]"，
把"误报"变成会被测试拦住的回归项。
```

**修复**

修正 lint 中丢失反斜杠的日记文件名正则（把合规文件误报为结构性问题），并规范一处未转义的点号；selftest 新增断言：干净项目的 lint 输出不得包含 [EVOLVE]（含误报即失败）

- 修复版本：v1.1.3（2026-10-09）

## EV-0009 缺少跨工具全局注册：所有 Agent 工具都能发现并调用本 skill

- 日期：2026-10-09 . 类别：feature . 严重度：high . 状态：applied . 发现于：v1.1.3
- 相关项目：-
- 复现命令：安装后在其他 Agent 工具中提问：如何跟踪这个项目
- 证据：已检测本机安装：.claude/.codex/.gemini/.config/opencode/.cursor/.codeium-windsurf 均存在，但 skill 只存在于 .agents/skills

**症状 / 期望**

```
**需求**：把 skill 注册为**全局技能**，让所有 Agent 工具（Claude Code / Codex CLI / Gemini CLI / opencode / Cursor / Windsurf / DSH 等）都能发现并调用它，而不是只在装了它的某一个工具里可用。

**现状缺口**：安装只落在 @@~/.agents/skills/project-journal@@ 一处。
- 有技能加载器的工具（Claude Code）需要各自的技能目录
- 没有技能加载器的工具（Codex / Gemini / Windsurf）只能靠全局指令文件发现
- 用户每换一个工具就要手工配置一遍，而且不知道配没配对

**要做**：
1. 新增 @@scripts/install-global.py@@：以 @@~/.agents/skills/project-journal@@ 为唯一真源，
   向各工具目录建立链接（Windows 优先 junction，免管理员权限；失败则复制），
   并向各工具的全局指令文件注入**托管块**（幂等，可重复执行）
2. 支持 @@--home@@ 以便在临时目录里自测（不碰真实用户目录）
3. 支持 @@--check@@ 只体检不落盘
4. 输出"哪个工具怎么被发现"的对照表

**边界**：DSH 已原生发现 @@~/.agents/skills@@，不额外注册，避免目录里出现重复条目。
```

**修复**

新增 scripts/install-global.py：以 ~/.agents/skills/project-journal 为唯一真源，一键把 skill 注册为全局技能——Claude Code/opencode/Cursor 建 junction 链接（PowerShell 优先，cmd mklink 兜底且校验结果），Codex/Gemini/Windsurf 注入幂等托管块，DSH 原生发现不重复注册；链接指向 git 仓库，git pull 即可全工具升级。修复 cmd.exe 参数解析偶发失败导致静默退化为复制的问题（现明确告警）。新增 USAGE.md 完整手册与第 27 项回归用例

- 修复版本：v1.2.0（2026-10-09）

## EV-0010 显性调用口令太长记不住，缺少最短口令表

- 日期：2026-10-09 . 类别：usability . 严重度：medium . 状态：applied . 发现于：v1.2.0
- 相关项目：haiwai-bianxian
- 复现命令：让用户凭记忆说出调用方式
- 证据：SKILL.md 与全局托管块中只有完整句式，无短口令；用户反馈记不住

**症状 / 期望**

```
**现象**：显性调用方式要求用户说出"使用 project-journal skill 跟踪这个项目"这类完整句，
既长又难记 —— 结果是用户宁愿不用显性调用，技能的可发现性下降。

**根因**：口令设计以"描述清楚"为目标，而不是以"用户记得住"为目标。
文档里给的是完整句子，没有给出**一组最短口令**；全局指令托管块也没有以口令开头。

**修复方向**：
1. 固定 6 个词组作为覆盖全生命周期的口令，且每个词都直接对应一条底层命令
2. 三个地方同步：SKILL.md（含 frontmatter description 触发词）、references/00-protocol.md（随 upgrade 分发到各项目）、
   install-global.py 的全局托管块（所有工具的全局指令首屏就是口令表）
3. 补回归用例：全局托管块里必须出现主口令，防止以后改文档时把它弄丢

**口令表**：跟踪项目 / 记一下 / 项目状态 / 复盘 / 结项 / 出资产
```

**修复**

新增最短口令表：跟踪项目 / 记一下 / 项目状态 / 复盘 / 结项 / 出资产（词组即命令，覆盖全生命周期），并同步写入 SKILL.md（含 frontmatter 触发词）、references/00-protocol.md（随 upgrade 分发到各项目）与 install-global.py 的全局托管块（所有工具全局指令首屏即为口令表）；补第 28 项回归用例防止口令表丢失

- 修复版本：v1.2.1（2026-10-09）

## EV-0011 全局托管块里出现未转换的 @@ 占位符（转换函数本身被写坏）

- 日期：2026-10-09 . 类别：bug . 严重度：medium . 状态：applied . 发现于：v1.2.1
- 相关项目：haiwai-bianxian
- 复现命令：python scripts/install-global.py 后查看 ~/.codex/AGENTS.md
- 证据：install-global.py:104 replace(`, chr(96)) 为恒等操作；.codex/AGENTS.md:8 与 .gemini/GEMINI.md:11 出现 @@<项目根>/project-journal/@@

**症状 / 期望**

```
**现象**：在 Codex / Gemini 等工具的全局指令文件里，口令表这一行渲染成了字面占位符：

    首次：init（记录目录 = @@<项目根>/project-journal/@@）；已存在：resume

期望是行内代码（反引号）。

**根因**：install-global.py 第 104 行的占位符转换本身被写坏了 ——
源码里本应是 @@.replace("@@", chr(96))@@，但在生成该文件时同样经过了 `@@ -> 反引号` 的转换，
落盘变成了 @@.replace("`", chr(96))@@（把反引号换成反引号，恒等操作）。
于是"运行期把 @@ 转成反引号"这条路径失效；历史内容之所以看起来正常，是因为它们的反引号在**生成文件时**就已经被替换好了。

**影响面**：所有注入全局指令的工具（Claude Code / Codex / Gemini / opencode / Windsurf），
用户第一眼看到的就是占位符噪音，降低了口令表的可信度。

**修复方向**：去掉恒等的 replace；表格行直接使用真实反引号；
并补一条回归用例断言"注入结果中不得出现 @@"，防止同类占位符再次泄漏到用户可见文件。
```

**修复**

修复全局托管块泄漏 @@ 占位符：install-global.py 的占位符转换函数此前被写坏成恒等操作，导致运行期 @@ 转反引号失效；删除该恒等转换、表格行改用真实反引号，并新增回归断言（注入结果不得出现 @@，第 29 项）

- 修复版本：v1.2.2（2026-10-09）

## EV-0012 MIT 授权允许他人商用，与不允许商用的要求冲突

- 日期：2026-10-09 . 类别：docs . 严重度：high . 状态：applied . 发现于：v1.2.2
- 相关项目：haiwai-bianxian
- 复现命令：查看仓库 LICENSE 与 README
- 证据：LICENSE 首行为 MIT License；README 授权段写 MIT；GitHub 侧边栏显示 MIT

**症状 / 期望**

```
**要求**：本项目**不允许商用**，需要在 GitHub 上体现。

**缺陷**：当前 LICENSE 为 MIT —— 明确允许他人商用、闭源商用、再销售，
与"不允许商用"的要求直接冲突；README 也写着 "MIT"，对外释放了错误的授权信号。
一旦以 MIT 发布过某个版本，该版本对已获取者仍然有效（授权不可撤回），因此越早改越好。

**采取**：改用 **CC BY-NC 4.0**（Attribution-NonCommercial 4.0 International）。
理由：这是最被广泛理解的"禁止商用"许可，法律文本权威且稳定，覆盖本仓库的文档 + 脚本；
NC 条款不允许商业使用，商业授权权利保留给著作权人（可另行授权）。

**同步改动**：
1. LICENSE 换为 CC BY-NC 4.0 官方 legalcode 全文（逐字，保证 GitHub 能识别）
2. README 顶部与授权段写清允许/禁止清单与"商用需另行授权"
3. manifest.json 增加 license 字段
4. 新增回归用例：LICENSE 与 manifest 的授权必须一致且为非商用，防止将来被误改回可商用

**注意**：MIT 时代的旧版本（<= v1.2.2）已按 MIT 授权，不可撤回；从本版本起适用新授权。
```

**修复**

授权从 MIT 改为 CC BY-NC 4.0（禁止商用）：LICENSE 换为官方 legalcode 全文，README 顶部与授权段写明允许/禁止清单与商用需另行授权并声明历史版本（<=v1.2.2）仍为 MIT、授权不可撤回；manifest 增加 license 字段；新增回归用例（第 30 项）断言授权为非商用且 LICENSE 与 manifest 一致

- 修复版本：v1.3.0（2026-10-09）

## EV-0013 GitHub 无法识别 CC BY-NC 授权（平台模板库缺失），且用的是 CC legalcode 而非 SPDX 规范文本

- 日期：2026-10-09 . 类别：usability . 严重度：medium . 状态：applied . 发现于：v1.3.0
- 相关项目：haiwai-bianxian
- 复现命令：curl -s https://api.github.com/licenses/cc-by-nc-4.0
- 证据：GET /licenses/cc-by-nc-4.0 -> 404；GET /repos/... -> license.spdx_id=NOASSERTION

**症状 / 期望**

```
**现象**：LICENSE 改为 CC BY-NC 4.0 并推送后，GitHub 仓库侧边栏与 API 显示：
@@license: NOASSERTION / Other@@ —— 用户期望"在 GitHub 上设置"可见的授权标识。

**根因（已实测）**：GitHub 的授权模板库**没有** CC BY-NC 系列：
@@GET /licenses/cc-by-nc-4.0 -> 404@@，@@cc-by-nc-sa-4.0 -> 404@@，而 @@cc-by-4.0 / cc0-1.0 -> 200@@。
即：**任何**文本都不会被识别成 CC BY-NC，这不是文本问题，是平台限制。

**附带发现**：当前用的是 CC 官方 legalcode.txt（19343 字符），与 SPDX 规范文本（17609 字符）不同。
第三方授权扫描器（ScanCode / FOSSA / SBOM 工具）以 SPDX 文本为识别基准，用 SPDX 文本识别率更高。

**修复方向**：
1. LICENSE 换成 SPDX 规范全文，提高生态工具识别率（GitHub 侧边栏仍会是 Other，无法解决）
2. README 写明 @@SPDX-License-Identifier: CC-BY-NC-4.0@@，并诚实说明 GitHub 徽章不支持该许可、以 LICENSE 全文为准
3. 用仓库描述与 README 顶部承担"可见的禁止商用"信号（GitHub 侧唯一可行的做法）
4. 回归断言：LICENSE 必须含 SPDX 规范的标题格式与 NonCommercial
```

**修复**

LICENSE 换为 SPDX 规范全文并写明 SPDX-License-Identifier: CC-BY-NC-4.0；README 诚实说明 GitHub 徽章不支持 CC BY-NC（模板库 404，任何文本都识别不了，非配置问题），授权以 LICENSE 全文为准；回归断言升级为 SPDX 标题 + manifest + README 标识三者一致

- 修复版本：v1.3.1（2026-10-09）

## EV-0014 add --body-file 与 --id 一起用会重复生成记录文件

- 日期：2026-10-09 . 类别：schema . 严重度：low . 状态：applied . 发现于：v1.3.1
- 相关项目：-
- 证据：add --id MS-0001 --body-file MS-0001-bootstrap.md 后, 脚本又生成 MS-0001-vbs.md 同名不同正文

**修复**

修复 add 可用 --id 重复建档的问题：此前只校验同名文件是否存在，若 ID 已被占用但文件名不同（如已有 MS-0001-bootstrap.md 时再建 MS-0001-xxx.md）就会生成两份同 ID 档案；现在改为按 ID 全局查重并拒绝，错误信息直接给出 update 的两种用法，另加 --force 逃生口。新增第 32 项回归用例

- 修复版本：v1.3.3（2026-10-09）

## EV-0015 README 代码块渲染错误 + 版本号与缺陷数硬编码漂移

- 日期：2026-10-09 . 类别：docs . 严重度：low . 状态：applied . 发现于：v1.3.1
- 相关项目：haiwai-bianxian
- 复现命令：正则 ^当前 .v[0-9] 与 manifest 比对
- 证据：README.md:187-189 三行孤立反引号；README.md:181 写 v1.1.3 与实际 v1.3.1 不符

**症状 / 期望**

```
**现象（两处文档缺陷）**

1. README 授权段里 SPDX 标识本该是围栏代码块，实际渲染成三行孤立反引号：
@@
@@@@
SPDX-License-Identifier: CC-BY-NC-4.0
@@@@
@@
原因：编辑时占位符先被转成单反引号，随后的"三反引号"替换已无可替换对象。

2. README「版本」段硬编码 @@当前 v1.1.3@@ 与 @@累计修复 8 个真实缺陷@@，
   而实际已是 v1.3.1 / 13 条 —— 典型的手写文档漂移。
   讽刺的是：这个项目就是为了对抗"信息过期"，自己的 README 却漂了。

**修复方向**
1. SPDX 标识改为规范围栏代码块
2. README 不再硬编码版本号与统计数字，改为指向单一来源（CHANGELOG / evolution/LEDGER.md）
3. 补回归断言：README 不得再出现硬编码的 @@当前 vX.Y.Z@@（防止漂移复发）
```

**修复**

修复 README 两处文档缺陷：SPDX 标识改为规范围栏代码块；版本段不再硬编码版本号与缺陷统计（改为指向 manifest/CHANGELOG/LEDGER 单一来源），并新增回归断言禁止 README 再出现硬编码版本号（第 31 项）

- 修复版本：v1.3.2（2026-10-09）

## EV-0016 update 子命令不支持 --body-file，补档案正文需手工写 records/

- 日期：2026-10-09 . 类别：docs . 严重度：low . 状态：applied . 发现于：v1.3.3
- 相关项目：sage-counsel
- 证据：journal.py update --id MS-0001 --body-file 报 unrecognized arguments；update 仅支持 --status/--append/--note

**修复**

EV-0016 修复：update 新增 --body-file 别名（与 add 命名对齐，与 --append-file 同义）；补 selftest 用例

- 修复版本：v1.3.5（2026-10-09）

## EV-0017 AGENTS.md anchor 注入的 journal.py 路径用了错误的旧根目录

- 日期：2026-10-09 . 类别：schema . 严重度：low . 状态：applied . 发现于：v1.3.3
- 相关项目：-
- 证据：anchor 写 E:/程序/github/我的项目/project-journal/scripts/journal.py, 实际是 C:/Users/49046/.agents/skills/project-journal/scripts/journal.py

**修复**

EV-0017 修复：anchor 注入路径改为优先项目内 scripts/journal.py（相对路径），无项目内脚本时回退到本机脚本绝对路径；补 selftest 两用例

- 修复版本：v1.3.4（2026-10-09）

## EV-0018 授权单轨 CC BY-NC 堵死 B/C/D 变现路径，需双轨化

- 日期：2026-10-09 . 类别：docs . 严重度：high . 状态：applied . 发现于：v1.3.5
- 相关项目：project-journal-launch
- 证据：变现评估结论：CC BY-NC 禁止商用，案例包付费 / 企业授权 / 白标分发 3 条路径全部被堵；README 顶部单轨说明不足以承接付费请求

**修复**

EV-0018 修复：新增 LICENSE-COMMERCIAL.md（A 个人 ¥99 / B 小团队 ¥299 / C 企业 ¥3k–10k 三档授权书模板，含授权范围 / 源码约束 / 署名 / 期限 / 历史版本说明）；README 授权段改双轨摘要；manifest.json 增加 license_files 字段并 bump 到 1.4.0

- 修复版本：v1.4.0（2026-10-09）

## EV-0019 evolve-apply 非原子 + 并发发布导致版本幽灵（项目记录引用不存在的 v1.3.6）

- 日期：2026-10-09 . 类别：bug . 严重度：medium . 状态：applied . 发现于：v1.4.0
- 相关项目：repo-watch
- 复现命令：多会话并发 evolve-apply 后检查 manifest 与 CHANGELOG 是否一致
- 证据：repo-watch tracker.json: skill_version=1.3.6, upgrades 含 1.3.5->1.3.6；git log --all -S1.3.6 无结果；HEAD=v1.4.0 未推送，远程=v1.3.3

**症状 / 期望**

```
**现象（版本幽灵 + 发布未闭环）**

- repo-watch 的 tracker.json 记录：@@upgrades: 1.3.3 -> 1.3.5 -> 1.3.6@@，@@skill_version: "1.3.6"@@，@@protocol_version: "1.3.6"@@
- 但 @@git log@@ 显示 manifest 版本沿革是 @@770ad8e=v1.3.3 -> 084bf79=v1.4.0@@；
  @@git log --all -S"1.3.6"@@ 反馈该字符串**从未出现在 CHANGELOG 或 manifest 的任何提交中**。
- 即：v1.3.6 只存在于某个时刻的**工作区**里，既没有 CHANGELOG 条目，也没有独立提交；
  v1.3.4 / v1.3.5 同样没有独立提交，被一次性扫进 v1.4.0 的提交。
- 另一个后果：本地 HEAD(v1.4.0) **未推送**，远程仍停在 v1.3.3，且远程仓库描述仍是旧的"单轨禁止商用"，与本地双轨授权不一致。

**根因（两条）**
1. @@evolve-apply@@ 不是原子的：它先改 manifest 版本号，再写 CHANGELOG，最后标记台账。
   进程在中间失败或被杀，就会留下"版本号已升但无 CHANGELOG / 台账未改"的半成品。
2. 发布流程没有闭环校验：没有任何检查保证"manifest 版本 == CHANGELOG 顶 == git HEAD == 远程 HEAD"。
   多个会话（本次实测：同一 skill 被多个 Agent 会话并发使用）交替 bump 时必然踩到。

**影响**：版本追溯失真 —— 项目记录会引用一个不存在的 skill 版本，事后无法判断当时到底是哪份代码在跑。

**修复方向**：
1. @@evolve-apply@@ 改为"先写 CHANGELOG 与台账，最后一步原子换入 manifest 版本号"，任一步失败即回滚；
   并在结尾自检 manifest/CHANGELOG/git 状态。
2. 新增 @@doctor --release@@（或 publish 前置检查）：校验 manifest == CHANGELOG 顶 == 最近 commit 标题版本，
   并提示 @@git status / 未推送提交@@。
3. 文档补一条：多个 Agent 并发使用同一 skill 时，发布必须串行（谁 bump 谁提交并推送）。
```

**修复**

修复版本幽灵的根因：evolve-apply 改为两阶段原子发布（先写 CHANGELOG 与台账、最后换入 manifest 版本号，任一步失败即全量回滚），新增 evolution/.pending-release.json 标记用于进程被强杀后收敛；doctor 增加发布一致性校验，并新增 --release 用 ls-remote 权威校验远程，避免本地 origin/main 引用过期造成误判。更正：上次报告中本地 v1.4.0 未推送的结论系本地引用过期所致误判，已用 ls-remote 核实远程同步

- 修复版本：v1.4.2（2026-10-09）

## EV-0020 缺少跨项目批量巡检与批量升级（7 个项目需逐个手工处理漂移）

- 日期：2026-10-09 . 类别：feature . 严重度：medium . 状态：applied . 发现于：v1.4.0
- 相关项目：-
- 复现命令：journal.py doctor（不带项目上下文）
- 证据：巡检发现 6/7 项目版本落后；doctor 只检查 skill 自身；无 health / upgrade --all 入口

**症状 / 期望**

```
**场景**：本 skill 已被实际用在 7 个项目上（本次巡检实测）。

**缺口**：只能一个一个项目地 @@lint@@ / @@status@@ / @@upgrade@@，缺少跨项目的批量视角：
- 6/7 个项目停在旧版本（v1.2.0 / v1.3.3 / v1.3.4 / v1.3.6 / v1.3.3），需要逐条手工 upgrade
- 每个项目单独 lint 才知道是否落后，没有"一次看全部"的入口
- @@doctor@@ 只检查 skill 自身安装，不检查"skill 与各项目记录目录"的一致性

**期望能力**：
1. @@journal.py health --root <父目录>@@：扫描所有记录目录，输出 项目 / 阶段 / 记录量 / 版本差 / lint 结论 / CHARTER 待填 / 锚点状态 的健康报告
2. @@journal.py upgrade --all <父目录>@@：批量迁移到当前版本（保留"不动日记与档案"的语义）
3. @@doctor@@ 增加汇总：多少项目落后、多少缺锚点、多少 CHARTER 未填

**价值**：项目一多，"记得升级"就靠不住了；应该让工具主动把漂移摆到面前。
```

**修复**

新增跨项目健康巡检与批量迁移：journal.py health --root 父目录（版本漂移 / 锚点缺失 / CHARTER 待填 / 停滞 / 空壳 / 记录量 一表看完，支持 --json）；journal.py upgrade --all 父目录 批量迁移到当前版本，保持只动 tracker、契约与锚点、不改写日记与档案的语义；新增第 36-37 项回归用例

- 修复版本：v1.5.0（2026-10-09）

## EV-0021 命令 health 崩溃：'Namespace' object has no attribute 'json'

- 日期：2026-10-09 . 类别：bug . 严重度：high . 状态：applied . 发现于：v1.4.0
- 相关项目：C:/Users/49046/AppData/Local/Temp/pj-selftest-hc6kdrse/farm
- 复现命令：journal.py health --root C:\Users\49046\AppData\Local\Temp\pj-selftest-hc6kdrse\farm
- 证据：journal.py health --root C:\Users\49046\AppData\Local\Temp\pj-selftest-hc6kdrse\farm

**症状 / 期望**

```
Traceback (most recent call last):
  File "E:\程序\github\我的项目\project-journal\scripts\journal.py", line 2281, in main
    return HANDLERS[args.cmd](args) or 0
           ^^^^^^^^^^^^^^^^^^^^^^^^
  File "E:\程序\github\我的项目\project-journal\scripts\journal.py", line 2082, in cmd_health
    if args.json:
       ^^^^^^^^^
AttributeError: 'Namespace' object has no attribute 'json'
```

**修复**

修复 health 命令缺少 --json 参数导致的崩溃（该崩溃在首次真实运行时被崩溃自动记录机制捕获为 EV-0021）；补齐参数并新增第 38 项回归用例

- 修复版本：v1.4.1（2026-10-09）

## EV-0022 新增 Obsidian 可视化驾驶舱与一键安装（setup.py）

- 日期：2026-10-21 . 类别：feature . 严重度：high . 状态：applied . 发现于：v1.5.0
- 相关项目：project-journal
- 复现命令：python scripts/setup.py --yes && python scripts/journal.py obsidian --root <记录根> --check
- 证据：scripts/selftest.py 50/50；install-obsidian --check 识别本机 1.8.7；obsidian --check 返回 0

**症状 / 期望**

```
## 现象

项目记录只有 Markdown 文件，缺少一眼看懂"现在在哪、成败标尺、未闭环、下一步"的可视化入口；首次安装还要手工注册技能、单独安装 Obsidian、手工建 vault，无法做到装完即用。

## 影响

- 新用户要在多个步骤之间来回切换，容易漏装 Obsidian 或漏注册工具
- 记录本身可用，但项目状态需要逐文件阅读，复盘和汇报成本高
- 没有一个"零插件、不破坏 append-only、不产生双真源"的可视化层

## 修复

- 新增 `journal.py obsidian`：在记录根生成 `HOME.md` + `_views/` 五个视图（决策/问题/里程碑/数据/复盘）
- 生成层只读 `journal/`、`records/`、`metrics/`，不改写任何日记或档案；视图幂等可重建；`--check` 检测过期返回 1
- 只用 Obsidian 原生 Markdown / Mermaid / Properties / Canvas，零第三方插件；链接用相对 Markdown
- 新增 `scripts/install-obsidian.py`：注册表/常见路径/状态文件检测，官方 GitHub 下载，Authenticode 验签，NSIS/Squirrel 静默安装，D 盘优先，`/D` 被忽略时移动 + junction 回退，写状态文件
- 新增 `scripts/setup.py`：一条命令串起技能注册、Obsidian 检测/安装、起始 vault、项目接入、全局配置、`--check`/`--json`/`--open`
- `manifest.json` 增加 `scripts` 与 `requires.optional.obsidian`（min 1.8.0）；`doctor` 增加脚本/可选依赖/全局配置/Obsidian 检查
- Obsidian 1.8.x 数组格式与 1.9+ 对象格式的 `core-plugins.json` 自动识别并迁移
- 新增 12 项回归用例（Obsidian 生成/幂等/无死链/过期、安装器 dry-run、setup 一键/check/json/记录目录、manifest 可选依赖）

## 证据

- `scripts/selftest.py`：50/50 通过
- `python scripts/install-obsidian.py --check`：识别本机 Obsidian 1.8.7（`D:\Program Files (x86)\Obsidian\Obsidian.exe`）
- `python scripts/journal.py obsidian --root <示例项目> --check`：返回 0；重复生成返回 0 且内容不变
- 五个视图无死链；`HOME.md` 链接到全部视图与档案

## 复现

```bash
python scripts/setup.py --yes
python scripts/journal.py obsidian --root "<项目根>/project-journal" --check
python scripts/selftest.py
```
```

**修复**

新增 Obsidian 可视化层（HOME.md + 5 视图，零插件、不改记录）与一键安装 setup.py（技能注册 + Obsidian 静默安装 + 起始 vault + 全局配置）；补充安装器、版本兼容、回归用例与文档。

- 修复版本：v1.6.0（2026-10-21）

## EV-0023 Obsidian 官方签名主体是 Dynalist，验签误判导致首装失败

- 日期：2026-10-21 . 类别：bug . 严重度：high . 状态：applied . 发现于：v1.6.0
- 相关项目：project-journal
- 复现命令：python scripts/install-obsidian.py --yes
- 证据：Get-AuthenticodeSignature 显示 CN=Dynalist Inc；修复前 trusted_signer 返回 False

**症状 / 期望**

```
## 现象

`install-obsidian.py` 的 Authenticode 验签只接受签名主体里包含 `obsidian` 的证书。但 Obsidian 官方安装包/客户端的实际签名主体是 **`CN=Dynalist Inc`**（Obsidian 的母公司），不包含 `obsidian`。因此首次在一台干净机器上安装时，即使下载的是官方正版安装包，也会被判为“签名主体不是 Obsidian”并中止。

## 影响

- 阻断首次安装：`setup.py --yes` 在无 Obsidian 的机器上会下载 300+ MB 安装包，然后在验签阶段失败
- 用户可能误以为下载源不安全，或被迫使用 `--no-verify` 绕过安全校验
- 本机已有 Obsidian 1.8.7，所以此前 `setup.py` 直接复用，没有触发该路径；属于审查时发现的潜在首装故障

## 证据

```powershell
Get-AuthenticodeSignature -LiteralPath "D:\Program Files (x86)\Obsidian\Obsidian.exe"
# Status: Valid
# SignerCertificate.Subject: CN=Dynalist Inc, O=Dynalist Inc, L=Oakville, S=Ontario, C=CA
```

修复前 `trusted_signer("CN=Dynalist Inc")` 返回 False；修复后返回 True。

## 修复

- `trusted_signer(subject)` 同时接受 `obsidian` 与 `dynalist`（大小写不敏感）
- `verify_signature` 改用该函数，错误信息改为“签名主体不是 Obsidian/Dynalist”
- 新增回归用例：接受 `CN=Dynalist Inc` 与 `CN=Obsidian.md`，拒绝 `CN=Evil Corp`
- 自测 51/51 通过

## 复现

```bash
python scripts/install-obsidian.py --dry-run --version 1.14.4
# 修复前无法在干净机器完成 --yes；修复后可用官方 Dynalist 证书通过验签
```
```

**修复**

修复 Obsidian 官方签名主体为 Dynalist 时的验签误判：trusted_signer 同时接受 Obsidian/Dynalist，并新增回归用例，避免干净机器首次安装被错误中止。

- 修复版本：v1.6.1（2026-10-21）

## EV-0024 LEDGER.md 顶部版本落后一个 release

- 日期：2026-10-21 . 类别：bug . 严重度：low . 状态：applied . 发现于：v1.6.1
- 相关项目：project-journal
- 复现命令：python scripts/journal.py evolve-apply --id EV-XXXX --bump patch --summary x；对比 LEDGER.md 与 manifest
- 证据：v1.6.1 发布后 LEDGER.md 顶部为 v1.6.0；ledger_md 使用的是旧 manifest 版本

**症状 / 期望**

```
## 现象

`journal.py evolve-apply` 发布后，`evolution/LEDGER.md` 顶部的“当前版本”会落后一个版本：v1.6.1 发布后仍显示 `v1.6.0`。

## 影响

- 台账视图与 `manifest.json` / `CHANGELOG.md` 版本不一致，读台账的人会误判当前版本
- 不影响功能，但破坏“单一版本真源”的可信度
- 每次 `evolve-apply` 都会复现，属于系统性小问题

## 根因

`ledger_md(led)` 顶部使用 `skill_version()`（读 `manifest.json`），而 `evolve-apply` 采用“两阶段原子发布”：先写 CHANGELOG / 台账 / LEDGER.md，**最后**才写 manifest。生成 LEDGER.md 时 manifest 还是旧版本，所以头部落后一版。台账 JSON 里的 `led["version"]` 已经是新版本。

## 证据

```powershell
python scripts/journal.py --version          # 1.6.1
Select-String evolution/LEDGER.md -Pattern '当前版本'  # v1.6.0
```

## 修复

- `ledger_md` 优先使用 `led.get("version")`，缺失时才回退到 `skill_version()`
- 新增第 52 项回归用例：`ledger_md({"version": "9.9.9", ...})` 必须输出 `v9.9.9`
- 自测 52/52 通过

## 复现

```bash
python scripts/journal.py evolve-apply --id EV-XXXX --bump patch --summary "..."
python scripts/journal.py --version
# 检查 evolution/LEDGER.md 顶部版本是否一致
```
```

**修复**

修复 LEDGER.md 顶部版本落后一个 release：ledger_md 优先使用台账版本号，并新增第 52 项回归用例。

- 修复版本：v1.6.2（2026-10-21）

## EV-0025 ledger 接受非数值金额，随后 review 汇总时崩溃

- 日期：2026-12-20 . 类别：bug . 严重度：high . 状态：applied . 发现于：v1.6.2
- 相关项目：-
- 复现命令：journal.py ledger --root R --kind cost --amount abc && journal.py review --root R --period weekly
- 证据：scripts/journal.py:1062-1064 cmd_ledger 未校验 amount；scripts/journal.py:1295-1296 cmd_review float(amount) 无保护

**症状 / 期望**

```
期望：ledger 只接受数值金额；非法金额当场报错且不落盘。
实际：`ledger --root R --kind cost --amount abc` 返回 0 并把 abc 写入 metrics/ledger.csv；随后 `review --root R --period weekly` 在 cmd_review 里 float('abc') 抛 ValueError 崩溃（exit=3，并自动记一条崩溃台账）。
最小复现：init 空项目 -> ledger --amount abc -> review --period weekly。
```

**修复**

ledger 校验 --amount 必须为有限数值（非法输入当场报错退出、不落盘）；review 汇总改用安全金额解析，历史脏数据不再导致崩溃；新增 2 条回归用例。

- 修复版本：v1.6.3（2026-12-20）

## EV-0026 ledger --kind 收入/revenue 被静默记为 cost

- 日期：2026-12-20 . 类别：logic . 严重度：medium . 状态：applied . 发现于：v1.6.2
- 相关项目：-
- 复现命令：journal.py ledger --root R --kind 收入 --amount 50
- 证据：scripts/journal.py:1060 kind 判断只认 inc 前缀，其余一律 cost；对照 scripts/journal.py:527 collect_facts 认可 revenue/收入

**症状 / 期望**

```
期望：命令行帮助写明 --kind income|cost，其他写法应报错或明确映射。
实际：cmd_ledger 只把 inc 前缀识别为收入，`--kind 收入`、`--kind revenue` 被静默记成 cost，STATE 净额变负；而 collect_facts 又把 revenue/收入 当收入，两边口径不一致。
最小复现：init 空项目 -> ledger --kind 收入 --amount 50 -> 看 metrics/ledger.csv 的 kind=cost。
```

**修复**

ledger 的 --kind 统一归一化：income/inc/收入/revenue 记为 income，cost/expense/支出/成本 记为 cost，其余报错退出；同步 SKILL.md 说明；新增回归用例。

- 修复版本：v1.6.4（2026-12-20）

## EV-0027 review 指标变化表所有指标共用第一行单位且按写入顺序取期初期末

- 日期：2026-12-20 . 类别：bug . 严重度：medium . 状态：applied . 发现于：v1.6.2
- 相关项目：-
- 复现命令：journal.py metric --name 粉丝数 --value 120 --unit 人 --date D1; journal.py metric --name 收入 --value 88 --unit 元 --date D2; journal.py review --period weekly --date D2
- 证据：scripts/journal.py:1283-1291 mr 未排序；单位列固定取 mr[0] 的 unit

**症状 / 期望**

```
期望：review 的「指标变化」表每个指标用自己的单位；期初/期末按日期先后取首末值。
实际：cmd_review 输出表时单位列固定取 mr[0].get("unit")（第一行的单位），同周期内 粉丝数(人) 与 收入(元) 两个指标时，收入行的单位显示为「人」；且 first/last 按 CSV 写入顺序取值，后补录的更早日期数据会被当成「期末」。
最小复现：同一周录入 metric 粉丝数=120 人(12-19)、metric 收入=88 元(12-20) -> review --period weekly -> 表里收入单位=人。
```

**修复**

review 指标变化表按指标分组并按日期排序，期初/期末取该指标首末值、单位取该指标自身单位；新增回归用例。

- 修复版本：v1.6.5（2026-12-20）

## EV-0028 最新指标按 CSV 写入顺序而非日期取值，补录旧数据后 latest 回退

- 日期：2026-12-20 . 类别：bug . 严重度：medium . 状态：applied . 发现于：v1.6.2
- 相关项目：-
- 复现命令：journal.py metric --name MRR --value 10 --date 2026-12-15; journal.py metric --name MRR --value 5 --date 2026-12-01; journal.py status --json
- 证据：scripts/journal.py:514-517 collect_facts latest 直接按行序覆盖

**症状 / 期望**

```
期望：latest（STATE.md / status / publish / 视图里的「最新指标」）按指标日期取最新一条；同日期以后写入的为准。
实际：collect_facts 中 `for row in metrics: latest[row["metric"]] = row` 只按 CSV 行序覆盖；后补录一条更早日期的数据后，latest 回退成旧值。
最小复现：metric MRR=10 --date 2026-12-15 -> metric MRR=5 --date 2026-12-01 -> status --json 的 latest_metrics.MRR=5。
```

**修复**

collect_facts 的 latest 改为按指标日期取最新（同日期以后写入为准），补录旧日期数据不再顶掉最新值，STATE/status/publish/视图同步生效；新增回归用例。

- 修复版本：v1.6.6（2026-12-20）

## EV-0029 publish 在 sanitize.txt 替换文字含反斜杠时崩溃（bad escape）

- 日期：2026-12-20 . 类别：bug . 严重度：high . 状态：applied . 发现于：v1.6.2
- 相关项目：-
- 复现命令：在 sanitize.txt 写 X => D:\data\secret 后运行 journal.py publish --root R
- 证据：scripts/journal.py:1402-1407 redact 把 rep 直接当 re.subn 模板；load_sanitize_rules scripts/journal.py:1382-1399

**症状 / 期望**

```
期望：sanitize.txt 的替换文字按字面量替换，任意字符都不应让 publish 崩溃。
实际：load_sanitize_rules 把替换文字直接作为 re.subn 的模板；当替换文字含反斜杠（例如 Windows 路径 D:\data\secret、或 \1）时 re.subn 抛 re.error: bad escape \d，publish 崩溃（exit=3），资产包一个文件都没生成。
最小复现：sanitize.txt 增加一行 `沙盒项目 => D:\data\secret`，某条档案正文含「沙盒项目」-> publish。
```

**修复**

redact 改用函数式替换，sanitize.txt 的替换文字按字面量写入，含反斜杠（如 Windows 路径）不再触发 re.error；新增回归用例。

- 修复版本：v1.6.7（2026-12-20）

## EV-0030 --date 不校验合法日期：写命令静默接受畸形日期，review 传入则崩溃

- 日期：2026-12-20 . 类别：bug . 严重度：medium . 状态：applied . 发现于：v1.6.2
- 相关项目：-
- 复现命令：journal.py metric --root R --name x --value 1 --date 2026-13-01; journal.py review --root R --date 2026-02-30
- 证据：scripts/journal.py:109-112 parse_date 仅 review 调用；cmd_metric scripts/journal.py:1040-1041；main scripts/journal.py:2934-2940

**症状 / 期望**

```
期望：所有带 --date 的命令校验日期是合法的 YYYY-MM-DD（如 2026-13-01、2026-02-30 应报错退出，且不落盘）。
实际：cmd_add/cmd_metric/cmd_ledger/cmd_stage/cmd_update 不校验 args.date，直接用于日记文件名，生成 journal/2026-13-01.md 这种畸形文件；cmd_review 用 parse_date 则抛 ValueError 崩溃（exit=3）。
最小复现：init 空项目 -> metric --name x --value 1 --date 2026-13-01（返回 0 且生成 journal/2026-13-01.md）；review --date 2026-02-30（崩溃）。
```

**修复**

main 入口统一校验所有 --date 参数为合法 YYYY-MM-DD（严格格式并校验真实日历日），非法日期干净报错退出、不落盘、不崩溃；同步 SKILL.md；新增回归用例。

- 修复版本：v1.6.8（2026-12-20）

## EV-0031 记录 ID 大小写敏感：update --id adr-0001 找不到 ADR-0001

- 日期：2026-12-20 . 类别：usability . 严重度：low . 状态：applied . 发现于：v1.6.2
- 相关项目：-
- 复现命令：journal.py add --root R --type decision --title 测试 --id ADR-0001; journal.py update --root R --id adr-0001 --status proposed
- 证据：scripts/journal.py:459-467 find_record_path 的 startswith 大小写敏感；scripts/journal.py:959/998

**症状 / 期望**

```
期望：记录 ID 不区分大小写，`update --id adr-0001` 能找到 ADR-0001。
实际：find_record_path 用 fn.startswith(rid + "-") 做大小写敏感匹配，`update --id adr-0001` 报「找不到档案：adr-0001」（exit=2）；`add --id adr-0001` 还会写出小写 id 的档案，使 next_record_id 统计不到它。
最小复现：add --type decision --title 测试 --id ADR-0001 -> update --id adr-0001 --status proposed。
```

**修复**

记录 ID 统一归一化为大写：find_record_path / cmd_add / cmd_update / next_record_id 均大小写不敏感；新增回归用例。

- 修复版本：v1.6.9（2026-12-20）

## EV-0032 add --type experiment --status done 时 experiments.csv 仍写 open

- 日期：2026-12-20 . 类别：bug . 严重度：low . 状态：applied . 发现于：v1.6.2
- 相关项目：-
- 复现命令：journal.py add --root R --type experiment --title 已完成实验 --status done; 查看 metrics/experiments.csv
- 证据：scripts/journal.py:982-985 append_csv 时 status 硬编码为 open

**症状 / 期望**

```
期望：`add --type experiment --status done` 建出的档案与 experiments.csv 状态一致。
实际：cmd_add 写 experiments.csv 时把 status 硬编码为 "open"，忽略 --status；档案 front matter 是 done 而 CSV 仍是 open，后续按 CSV 统计实验状态会失真。
最小复现：add --type experiment --title 已完成实验 --status done -> cat metrics/experiments.csv。
```

**修复**

cmd_add 写 experiments.csv 时使用档案实际 status（不再硬编码 open）；新增回归用例。

- 修复版本：v1.6.10（2026-12-20）

## EV-0033 health 统计日记天数/条目未过滤非 .md 文件

- 日期：2026-12-20 . 类别：bug . 严重度：low . 状态：applied . 发现于：v1.6.2
- 相关项目：-
- 复现命令：在 R/journal/ 放 notes.txt 后运行 journal.py health --root R父目录 --json
- 证据：scripts/journal.py:2697-2701 health_one 未过滤扩展名，与 scan_days scripts/journal.py:382-387 口径不一致

**症状 / 期望**

```
期望：health 只统计 journal/ 下的 YYYY-MM-DD.md 日记文件。
实际：health_one 用 `sorted(f[:-3] for f in os.listdir(jd))` 未过滤扩展名，journal/notes.txt 也被当成一天（journal_days 多 1，并按 notes.txt.md 读空文件）；而 collect_facts/scan_days 是过滤 .md 的，两处口径不一致。
最小复现：init 空项目，写 journal/notes.txt -> health --root 父目录 --json -> journal_days=2。
```

**修复**

health_one 统计 journal 时只计 .md 文件，与 scan_days 口径一致；新增回归用例。

- 修复版本：v1.6.11（2026-12-20）
