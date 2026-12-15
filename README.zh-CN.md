<div align="center">

# Gear

**面向 harness 递归进化的模块化框架。**

[![npm version](https://img.shields.io/npm/v/rsi-gear/latest?cacheSeconds=300)](https://www.npmjs.com/package/rsi-gear)
[![项目主页](https://img.shields.io/badge/Project-website-2F6F5E)](https://rsi-gear.github.io/)
[![Hugging Face](https://img.shields.io/badge/Hugging_Face-Paper-FFD21E?logo=huggingface&logoColor=black)](https://huggingface.co/spaces/WizardTY/GEAR)
![arXiv: Coming soon](https://img.shields.io/badge/arXiv-Coming_soon-B31B1B?logo=arxiv&logoColor=white)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Discord](https://img.shields.io/badge/Discord-加入讨论-5865F2?logo=discord)](https://discord.gg/KH6D8Bezm)

[English](README.md) | [简体中文](README.zh-CN.md) · [用户指南](https://rsigear.xyz/docs/gear/zh) · [案例](https://rsigear.xyz/docs/gear/zh/examples/evolution-search)

</div>

![RSI 实践：AutomationBench 进化实验回放](docs/guide/assets/automationbench-evolution-replay-zh.gif)

<p align="center">
  <strong>RSI 实践：AutomationBench 进化实验回放</strong>
</p>

Gear 是一套开源优化框架，用于提升 AI Agent 在真实世界任务中的表现。

要让 Agent 适应目标场景，首先准备一个包含代表性任务、具有明确验收标准的 benchmark。你可以使用现有 benchmark，也可以[构建自己的任务集](docs/guide/zh-CN/datasets.md)。通过 Python SDK 或 [Refine Skill](skills/refine/SKILL.md) 运行算法。Gear 利用任务反馈改进 Agent 的指令、工具和工作流程；模型训练使用独立的实验性流程。

下面两个案例对比了 Luna Max 搭配 Gear 优化的 harness，与 Astra Max 搭配 Codex 在相同 AutomationBench 任务中的执行轨迹，展示它们如何读取信息、应用规则，并交付最终结果。

<table>
  <tr>
    <th width="50%">落地页告警</th>
    <th width="50%">精选摘要优化</th>
  </tr>
  <tr>
    <td><a href="docs/guide/assets/landing-page-alerts-replay.mp4"><img src="docs/guide/assets/landing-page-alerts-replay.gif" width="100%" alt="轨迹回放：Luna Max 搭配 GEAR 将 Careers 纳入告警，Astra Max 搭配 Codex 则遗漏了该页面。"></a></td>
    <td><a href="docs/guide/assets/featured-snippet-replay.mp4"><img src="docs/guide/assets/featured-snippet-replay.gif" width="100%" alt="轨迹回放：Luna Max 搭配 GEAR 将用户点名的 crm pricing 加入队列，Astra Max 搭配 Codex 则遗漏了该关键词。"></a></td>
  </tr>
  <tr>
    <td>计分项通过数：Luna <strong>5/5</strong> · Astra <strong>4/5</strong><br><a href="docs/guide/assets/landing-page-alerts-replay.mp4">观看完整尺寸视频</a></td>
    <td>计分项通过数：Luna <strong>2/2</strong> · Astra <strong>1/2</strong><br><a href="docs/guide/assets/featured-snippet-replay.mp4">观看完整尺寸视频</a></td>
  </tr>
</table>

## 实验结果

![GPT 5.6 Luna + DSH 在 Coding、Marketing 和 Support 上的任务通过率，对比 Base（medium）、Gear（medium）和 Gear（max）；右侧展示 Marketing 各已评测 harness 轮次的任务通过率和目标完成率。](https://rsi-gear.github.io/assets/marketing-evolution-overview.svg?v=f0a2e5849038)

### 同模型、同推理档位的 harness 对比

每组对比固定模型和推理档位。Luna 对比原始 DSH harness 与 Gear 优化后的 DSH harness；Astra 对比 Codex 与 Gear 优化后的 DSH harness。

| 模型（推理档位） | Harness | Marketing 通过率 | Marketing 目标完成率 | Support 通过率 | Support 目标完成率 | Terminal-Bench 2.1 通过率 |
| --- | --- | --- | --- | --- | --- | --- |
| GPT 5.6 Luna (medium) | DSH (Base) | 27.0% | 75.4% | 17.0% | 72.9% | 52.8% |
| GPT 5.6 Luna (medium) | DSH + Gear | **40.0%** | **83.9%** | **25.0%** | **81.3%** | **62.9%** |
| Δ（百分点） | | +13.0 | +8.5 | +8.0 | +8.4 | +10.1 |
| GPT 6 Astra (max) | Codex | 57.0% | 84.1% | 35.0% | 88.4% | 86.7% |
| GPT 6 Astra (max) | DSH + Gear | **61.0%** | **86.3%** | **39.0%** | **88.7%** | **87.6%** |
| Δ（百分点） | | +4.0 | +2.2 | +4.0 | +0.3 | +0.9 |

### 补充评测：Luna 的 max 推理档位

优化后的 DSH harness 还使用 GPT 5.6 Luna 的 max 推理档位进行了评测：

| 任务集 | 任务通过率 | 目标完成率 |
| --- | --- | --- |
| AutomationBench / Marketing | **53.0%** | **88.9%** |
| AutomationBench / Support | **27.0%** | **82.4%** |
| Terminal-Bench 2.1 | **84.3%** | — |

这些结果来自另行开展的更高推理档位评测；相对 Luna medium 基线的提升同时包含 harness 和推理档位的变化。破折号表示该指标未报告。

在 Marketing 上，Luna max 搭配 Gear 的目标完成率为 **88.88%**，Astra max 搭配 Codex 为 **84.08%**；两者任务通过率分别为 **53%** 和 **57%**。另一次费用对比中，两种模型使用同一版优化后的 DSH harness（`a0740800`），**Luna max 平均每题 API 等价费用约为 $0.0568，Astra max 为 $1.1858，Luna 低 95.21%**。详见 [Token 消耗与计费口径](docs/marketing-token-cost.zh-CN.md)。

## 赞助商

<p align="center">
  <a href="https://www.infistar.cc/register?aff=GEAR&amp;ref_source=link"><img src="docs/sponsors/infistar.png" width="680" alt="Infistar 无限星河AI"></a>
</p>

[**Infistar 无限星河AI**](https://www.infistar.cc/register?aff=GEAR&ref_source=link)：Claude/GPT/Grok/DeepSeek 官方价的零头：低至 0.1 折，注册送 ¥5

## 快速开始

### Python SDK

按照[快速开始指南](docs/guide/zh-CN/quickstart.md)构建匹配的 Gear 源码并准备项目。DSH 项目的 benchmark、执行 profile 和预算配置好后：

```python
from gear import Project
from gear.algorithms import OPRO

project = Project.open("./my-benchmark")
run = project.refine(
    algorithm=OPRO(prompt_path="prompts/system.md"),
    rounds=2,
)
print(run.id, run.report.summary)
```

Pi 的提示词路径使用 `AGENTS.md`。继续阅读[算法选择](docs/guide/zh-CN/algorithms.md)、[组件定制](docs/guide/zh-CN/example-algorithm.md)和[运行恢复](docs/guide/zh-CN/evolutions.md)。Python 示例对应当前源码版本，应使用由匹配源码构建的包。

### Refine Skill

通过 **Refine Skill**，你可以在 Codex、Claude Code、DSH 或其他兼容的 Agent 环境中使用 Gear。你可以使用已有 benchmark，也可以用 [Harbor 格式](docs/guide/zh-CN/datasets.md)定义自己的任务。

安装及依赖准备步骤，见[快速开始](docs/guide/zh-CN/quickstart.md)。

**让 Agent 帮你安装。** 把下面的 prompt 复制给你正在使用的 Agent：

```text
请按照 https://rsigear.xyz/docs/gear/zh/quickstart 在当前环境中安装 Gear。
安装相互兼容、支持本指南 API 与所需 Hitch 能力的 Gear 和 Hitch 构建，并检查所需依赖。
把 Gear 自带的完整 Refine Skill 接入我当前使用的 Agent，并配置它与 Gear 的连接。
使用我实际的任务路径、目标 harness 和模型配置；缺少必要信息时再询问我。
完成后验证 Skill 能否连接 Gear，告诉我检查结果，以及如何开始第一次优化。
```

也可以手动安装 Gear 和负责运行评测的 [Hitch](https://github.com/rsi-gear/agent-hitch)。下面用 DSH 作为执行任务的 Agent：

```bash
npm install --global rsi-gear@latest agent-hitch@latest @deepseek-ai/dsh@latest
hitch eval setup harbor
```

Gear 0.2.5 新增 `gear.curriculum`，可根据失败反馈生成练习，并通过 `gear.algorithms.ReflectiveSearch` 在固定模型权重下搜索提示词。请使用 Hitch 0.2.19 或更新版本，并通过 `gear doctor` 确认其提供 `isolated_agent_run: "1"` 和 `generation_budget: "1"` 能力。升级后运行 `gear setup` 准备匹配的 Python 环境，并按[作者指南](docs/search-algorithm-authoring.zh-CN.md)更新自定义算法的导入路径。

按照[安装指南](docs/guide/zh-CN/quickstart.md)，把随包的 [Refine Skill](skills/refine/SKILL.md) 接入你的 Agent，并连接任务集。然后使用宿主支持的 `/refine`，或者直接用自然语言说：

```text
使用 Refine Skill 优化 AutomationBench 中 Marketing 的任务表现。
用 Codex + Astra 提出改进，用 DSH + Luna 执行任务。
运行一轮优化。
```

负责提出改进的 Agent 叫作 **Meta Agent**。它和执行任务的 Agent 可以使用不同的模型。

## 算法设计

![Gear 的内外层学习循环：通过执行、诊断与进化，迭代 harness、seed tasks 和模型。](docs/guide/assets/gear-loop-light.svg)

Gear 采用受 **meta-learning（元学习）** 启发的双层架构，将任务级执行与评测反馈驱动的 harness 优化分为内外两层。

- **内层：任务执行与评测。** 在给定且固定的模型与 harness 配置下，任务 Agent 与任务环境交互，生成执行轨迹和任务结果。评测器依据预先定义的标准对其进行评估，为外层优化提供证据。
- **外层：harness 优化。** Meta Agent 分析执行轨迹与评测反馈，识别失败模式并提出候选 harness 修改。Gear 的优化算法根据配置的优化目标与评测预算，对候选进行评估和选择，确定后续迭代使用的 harness。

模型周围的指令、工具和工作流程，合称 **harness**。Gear 的设计目标是让**模型与 harness 共同进化**：修改 harness，改善做事方法；训练模型，提升模型本身的能力；两者都由任务结果指导。当前已实现 harness 进化，模型训练已有实验性路径，完整的联合迭代闭环仍在建设中。

### 哪些组件可以进化？

优化仅限于你授权 Gear 修改的组件。

| 组件 | 可以改变什么 | 当前状态 |
| --- | --- | --- |
| Prompt 与策略 | 任务指令、系统提示、采取行动时遵循的规则。 | 已支持 |
| 工具与 hooks | 工具实现，以及工具执行前后运行的 hooks。 | 已支持 |
| Skills 与工作流 | 可复用的操作方法、辅助脚本和执行步骤。 | 已支持 |
| 上下文管理 | 让 Agent 看到哪些信息，如何压缩和总结较长的历史记录。 | 已支持 |
| 模型权重 | 利用任务反馈，通过训练更新模型参数。 | 实验性；完整训练与评测闭环仍在建设中 |

### 可定制的算法组件

可复用算子按用途放在 `gear.core`、`gear.evaluation`、`gear.memory`、`gear.curriculum`、`gear.training` 和 `gear.search`，完整算法放在 `gear.algorithms`。`gear.curriculum` 提供独立的 [failure→data 算子与 CPU 闭环示例](docs/curriculum.zh-CN.md)，转换与执行由调用方处理。例如 `ApplyEdits`、`CheckEdits` 属于 `gear.core`。搜索策略分为六个模块：

| 模块 | 可定制内容 |
| --- | --- |
| `search.parents` | 父代选择和候选配额。 |
| `search.sampling` | 任务子集、重复次数和权重。 |
| `search.proposal` | 诊断和候选提案规划。 |
| `search.ranking` | 在匹配评测范围内比较候选。 |
| `search.stopping` | 搜索结束条件。 |
| `search.workflow` | 阶段顺序和策略组合。 |

任务奖励由 benchmark/scorer 定义，优化目标负责聚合声明的指标和约束。Python 组件定义算法，运行层协调执行、预算、持久化和恢复。详见[组件定制教程](docs/guide/zh-CN/example-algorithm.md)和[算子作者指南](docs/algorithm-operators.zh-CN.md)。

你可以[定义加权优化目标](docs/guide/zh-CN/configuration.md#加权目标和保护任务)，组合已声明的通过率、过程分、费用或 token，并保留所有原始计量。

## 支持的算法

完整、可调用的实现统一从 `gear.algorithms` 导入，算法中的组件可以独立替换。

| 算法 | 当前实现 |
| --- | --- |
| [GEPA](docs/guide/zh-CN/algorithms.md#gepa) | 按 local → bridge → global 分阶段评估和筛选候选。 |
| [RandomSearch](docs/guide/zh-CN/algorithms.md#randomsearch) | 随机选择父代、提出探索性修改并进行全任务评估。 |
| [OPRO](docs/guide/zh-CN/algorithms.md#opro) | 根据评分历史迭代优化提示词。 |
| [ACE](docs/guide/zh-CN/algorithms.md#ace) | 增量维护 playbook，评估后采纳更新。 |
| [RRSI](docs/guide/zh-CN/algorithms.md#rrsi) | 候选先经过编辑检查和 Meta critic 筛查，再执行任务评测。 |
| [DarwinX](docs/guide/zh-CN/algorithms.md#darwinx) | 提示词优化，并通过新的执行样本确认结果。 |
| [Harness2](docs/guide/zh-CN/algorithms.md#harness2) | 根据目标输出和轨迹持续学习，算法侧不接触评分。 |

## 看看两个完整案例

- [优化 Marketing harness](docs/guide/zh-CN/example-harness.md)：了解五轮 harness 优化，从初始配置到最终保留的 harness。
- [定制优化算法](docs/guide/zh-CN/example-algorithm.md)：修改 Gear 如何提出候选改动、选择评测任务和保留候选。Marketing 实验采用 GEPA 的一种变体，将更多评测预算分配给有潜力的候选。

## 架构

![Gear 架构：Task Registry 与 Agent 汇入优化引擎，Evaluator 将轨迹写入 Trajectory Storage，存储向引擎返回反馈并为 Trainer 提供训练数据。引擎更新 seed task 和 harness，Trainer 更新模型；右上角的 Serve、Diagnose、Evolve 圆形循环与数据流动画同步，底层由 Hitch 支持。](docs/guide/assets/gear-architecture-light.svg)

[深入了解 Hitch](https://github.com/rsi-gear/agent-hitch)

## Roadmap

Gear 目前已支持 harness 优化。完整学习循环中的两个组件仍在建设中：

- [ ] **迭代模型训练与评测。** 利用任务反馈训练模型、评测更新后的模型，并重复这一过程。已有[实验性训练流程](docs/guide/zh-CN/training.md)，但完整的模型迭代闭环尚未完成。
- [ ] **自动生成 seed tasks。** 根据任务失败情况，构造有针对性的练习任务，即 *seed tasks*，并将其纳入后续优化轮次。这套自动生成任务的闭环尚未完成。

## 引用

如果在研究中使用 Gear，请引用以下预印本。[项目主页](https://rsi-gear.github.io/#citation)提供当前引用信息；arXiv 链接尚未发布。

```bibtex
@unpublished{tang2026gear,
  title  = {{GEAR}: An Open General Evolutionary Architecture for
            Recursive Self-Improvement of {LLM} Agent Harness},
  author = {Tang, Yehui and Zhu, Guanqi and Xia, Shao-Jun and
            Chen, Xin and Geng, Mengzhe and Du, Hongyang and Tang, Yuhao},
  year   = {2026},
  note   = {Preprint},
  url    = {https://github.com/rsi-gear/gear}
}
```

## 一起完善 Gear

阅读[用户指南](docs/guide/zh-CN/index.md)，查看[示例代码](examples/evolution-search/README.zh-CN.md)，或加入 [Discord](https://discord.gg/KH6D8Bezm) 讨论。

本地开发：

```bash
npm ci
npm run typecheck
npm run build
npm test
```

[贡献指南](CONTRIBUTING.md) · [文档维护说明](docs/guide/README.md) · [GitHub Issues](https://github.com/rsi-gear/gear/issues) · [MIT 许可](LICENSE)

模型评测可接入[独立推理副本池](docs/training/standalone-inference.zh-CN.md)，显式配置张量并行、副本与 trial 并发。
