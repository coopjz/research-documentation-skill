# Research Documentation Skill

A Codex skill for keeping research plans, experiment records and manuscript evidence connected across agent sessions.

这个 skill 帮助科研人员和 AI agent 在同一个项目里持续工作。研究者把问题、实验设计和判断依据写进项目文件，agent 把每次运行用到的代码、配置、数据和分析结果关联起来。下次换一个会话或合作者，从 `AGENTS.md` 就能找到当前计划、已经验证的结果，以及下一项工作要回答的问题。

写论文时，假如合作者问起**表 2 的数字来自哪次运行、用了哪些样本、由哪个版本的脚本算出**，就可以顺着证据表查回去。 论文里的每一行证据都可以指向实验报告、运行记录、分析版本和实际采用的指标文件。

## 文档系统的结构

以简称为 `retrieval` 的单仓库项目为例。下面列出日常交接、做实验和写论文时最常用的文件。

```text
AGENTS.md                               新会话入口，指向研究记录和论文工作区
report/retrieval/
  README.md                             当前阶段、活动计划、优先问题和近期实验
  catalog.json                          按 ID 查找记录，标明当前采用的分析版本
  plans/                                研究计划、里程碑和验收清单
  methods/  decisions/                  方法假设，以及采用某个方案的理由
  issues/   notes/                      待解决的问题、中间观察和诊断线索
  experiments/EXP-001/report.md         一项实验的问题、对照、评价规则和结果
  records.py                            创建记录、查找 ID、刷新索引和检查引用
outputs/research/retrieval/
  EXP-001/RUN-…/                        一次运行的清单、输入、日志和原始输出
    analyses/ANL-…/                     一版分析的输入、参数、指标或图表
papers/retrieval/
  PAPER_BRIEF.md  OUTLINE.md            文章主张和章节安排
  CHECKLIST.md    ISSUES.md             写作里程碑和待定的编辑问题
  EXPERIMENTS.md                        论文中的结论、图表与所用证据的对应表
```

同一个 **EXP** 可以包含基线和新方法的多次 **RUN**。如果预测结果不变，只修正了统计脚本，就在原 RUN 下新增一个 **ANL**，保留两个版本，在目录和论文证据表中标明采用哪一版。研究文档和索引适合随代码提交，运行产物默认保存在 Git 之外。

## 科研者怎样和 agent 配合

假设你想比较两种检索方法，看哪一种更常把相关文档排进前五。研究者决定怎样比较才公平、什么证据足以支持结论；agent 可以沿着这些决定准备实验、记录执行过程，并核对论文引用的数字。

| 研究阶段 | 可以怎样交给 agent | 留给下一位接手者的记录 |
| --- | --- | --- |
| 设计实验 | “两种方法使用同一批标注查询。前五条里出现相关文档就算命中，没有返回结果也计入分母。把比较方案写进计划和实验报告。” | 活动计划和 EXP 报告写明假设、对照、分母及验收条件。 |
| 执行与分析 | “按约定运行两种方法，分别保存配置和逐条查询结果，再计算各自的命中数与查询总数。” | 两条 RUN 记录实际命令、代码版本和输入。ANL 记录读取了哪些输出、指标怎么算，以及结果文件的位置。 |
| 核对并写入论文 | “核对表 2。两种方法各评了多少条查询？空结果算进去了吗？把采用的分析和指标文件链接到证据表。” | 研究者据此判断比较是否成立。论文 `EXPERIMENTS.md` 指向选用的 RUN、ANL 和指标文件。 |
| 下次继续 | “从当前计划接手。上次比较得出了什么结论，还有哪项验收条件缺证据？” | 新 agent 从研究入口找到清单和相关记录，给出有出处的回答。 |

## 安装与首次使用

需要 Codex 和 Python 3.8 或更高版本。先将仓库克隆到 Codex 的 skill 目录。

```sh
git clone https://github.com/coopjz/research-documentation-skill.git \
  ~/.codex/skills/research-documentation
```

在**自己的研究项目目录**打开一个新的 Codex 会话，输入下面的请求。

> 用 $research-documentation 为这个项目建立研究记录系统。先读现有的 README、实验笔记和论文草稿，整理出当前研究问题、下一项实验及其验收条件。把已有结果链接到原始位置，并告诉我下次从哪个文件接手。

也可以在新项目根目录手动初始化。把 `retrieval` 换成自己的项目简称。

```sh
python3 ~/.codex/skills/research-documentation/scripts/init_workspace.py . retrieval
python3 report/retrieval/records.py check
```

初始化后，打开 `report/retrieval/README.md`，跟随当前计划填入第一个研究问题。只需要研究记录时，初始化命令可加 `--no-paper`。已有研究档案或代码与论文分仓维护的项目，可以沿用原来的目录和记录编号。[工作区接入指南](references/workspace-setup.md)

[实验与分析记录指南](references/experiment-records.md) · [论文工作区指南](references/manuscript-workspace.md)
