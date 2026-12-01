# Research Documentation Skill

Set up a self-contained research catalog, run and analysis records, and a manuscript evidence map in another workspace. Clone this repository into your skills directory as `research-documentation`, then invoke `$research-documentation` from the target project. The [setup guide](references/workspace-setup.md) covers single and split repositories.

在另一个项目里复刻 SafeGVINS 的研究记录方式。新成员从项目的 `AGENTS.md` 找到当前计划、验收清单和待解决问题。作者从论文里的一张图或一个数字，可以追到实验报告、实际运行、所采用的分析版本和原始产物。

## 安装与使用

将仓库本身克隆为 Codex 的 `research-documentation` skill 目录。需要 Python 3.8 或更高版本。

```sh
git clone https://github.com/coopjz/research-documentation-skill.git \
  ~/.codex/skills/research-documentation
```

从**目标项目**打开新的 Codex 会话，例如这样说：

> 用 $research-documentation 在当前目录复刻 SafeGVINS 的研究记录系统。代码在 src/tracker，论文在 paper/。从现有项目 README 和实验记录整理当前阶段，保留已有文件和结果。

也可以直接在目标目录运行初始化命令。以下示例使用单仓库布局，项目简称为 tracker。

```sh
python3 ~/.codex/skills/research-documentation/scripts/init_workspace.py . tracker
python3 report/tracker/records.py check
```

研究入口在 `report/tracker/README.md`，论文证据表在 `papers/tracker/EXPERIMENTS.md`，每次实际运行的输出位于 `outputs/research/tracker/`。项目里的 `records.py` 和模板可以独立使用。仅需研究侧时加 `--no-paper`。已有研究档案的项目按[接入说明](references/workspace-setup.md#adopt-existing-records)就地补齐。

## 日常用法

- “接上次的进度，从当前计划和 checklist 找到下一项有验收标准的工作。”
- “这次重跑用了新的数据窗口，登记一个 RUN。分析完成后把论文图对应到实际使用的 ANL。”
- “核对表 2 的结果。找出对应分析、指标文件、评价分母和适用范围。”

[Skill instructions](SKILL.md) · [Workspace setup](references/workspace-setup.md) · [Experiment records](references/experiment-records.md) · [Manuscript workspace](references/manuscript-workspace.md)
