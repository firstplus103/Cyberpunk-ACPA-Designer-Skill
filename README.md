# Cyberpunk 2020 ACPA Designer Skill

[中文说明](#中文说明) | [English](#english)

## 中文说明

这是一个用于 OpenCode 等 AI 编程/对话代理的 Skill，依据《赛博朋克 2020·极限金属》中的辅助动力战斗单兵装甲（ACPA）设计规则构建。给出任务需求、限制指标和预算后，它会按规则评估可行性、核算数值，并输出一份完整的单型号技术报告。

### 先看现成型号，还是继续设计？

如果你想做一套灾害救援装甲，Skill 会先提到《Chromebook 3》里的“生命线”。它的标价是 99,000 eb，比下方示例的预算高 44,000 eb。你可以先看它的配置和局限，也可以回复“继续原创”。查看后还能指定以它为基础改装。

[相似型号查询](MATCH.md) 收录了《极限金属》的六款整机和《Chromebook 3》的两条摘要。没有合适原型时直接进入设计。想跳过提问，在需求里写“直接设计，跳过相似提示”。

### 工作流程

1. 收集并整理设计需求，包括用途、年代/制造商、地形与通行限制、驾驶员参数、装甲等级、限重、速度、续航、预算、产量与外观偏好。
2. 依据 `RULES.md` 和 `references/` 中从原书 CHM 提取的 18 份章节文本，比对骨架、装甲壳体、六区槽位、装备、弹药和环境破坏规则。
3. 建立装载清单（参考 `example.json`），运行 `scripts/check.py` 复核骨架重量、外壳重量、六区 SDP、内外槽位、满载与携带重量、SIB 取整、跑跳距离、近战伤害骰数和折前/折后成本。
4. 按 `REPORT.md` 输出七章技术报告，标注数据来源类型（原表、推算、用户、估算、裁定）。
5. 输出报告后停止，等待进一步指令。后续可以根据已定型报告撰写指定平台的生图提示词、调用 MCP 生图服务，或协助 Blender 与工业 CAD 建模。

### 目录结构

```text
cp2020-acpa-design/
├── SKILL.md          # Skill 主指令
├── RULES.md          # 核算指南与规则边界
├── REPORT.md         # 七章技术报告模板
├── example.json      # 示例装载清单
├── scripts/
│   ├── check.py      # 离线算术核算脚本（Python 标准库）
│   └── test_check.py # 单元测试
└── references/       # 从《极限金属》提取的 18 份规则文本
```

### 安装

将本目录复制到 OpenCode 的全局 Skill 目录即可：

```powershell
Copy-Item -LiteralPath '.\cp2020-acpa-design' -Destination "$HOME\.config\opencode\skills" -Recurse
```

也可以把本仓库内容直接克隆到 `~/.config/opencode/skills/cp2020-acpa-design`。

### 运行核算与测试

脚本仅依赖 Python 3.9+ 标准库：

```bash
python scripts/check.py example.json
python -B scripts/test_check.py -v
```

### 使用示例

在 OpenCode 中调用 `@cp2020-acpa-design` 并描述需求，例如：

> 为夜城工业区设计一台事故抢修 ACPA，SP40，含驾驶员不超过 550 kg，预算 55,000 eb，能拖拽、灭火，禁用武器。驾驶员 MA6。

### 说明

规则数据整理自用户提供的《赛博朋克2020不全书2.20(1).chm》中的《极限金属》章节。原书未提供所有型号的工业尺寸和机械图纸，因此尺寸、包络和部分结构细节会在报告中标为估算或裁定。

## English

This is a skill for OpenCode and compatible AI agents based on the Assisted Combat Personnel Armor (ACPA) design rules from *Cyberpunk 2020: Maximum Metal*. Given a mission brief, constraints, and a budget, it checks rule legality, runs the math, and produces a full technical report for a single suit model.

### Check existing suits first

Ask for a disaster rescue suit and the skill will flag the Lifeline in *Chromebook 3*. At 99,000 eb it exceeds the example budget below by 44,000 eb. You can inspect its specs, adapt it, or continue with an original design. Viewing a match leaves the design on hold.

The [comparison guide](MATCH.md) covers six suits from *Maximum Metal* and two summaries from *Chromebook 3*. The skill proceeds if it finds no close match. Say “skip the comparison and design it” to bypass the prompt.

### Workflow

1. Gather requirements: role, era/manufacturer, terrain and clearance limits, pilot stats, SP, weight cap, speed, endurance, budget, production run, and visual direction.
2. Cross-check frames, armor shells, six-location slots, gear, ammunition, and ground-pressure rules using `RULES.md` and the 18 reference text files in `references/`.
3. Build a loadout JSON (see `example.json`) and verify frame weight, armor weight, SDP, internal and external slots, loaded and carried mass, SIB rounding, movement, melee damage dice, and cost with `scripts/check.py`.
4. Output a seven-section report following `REPORT.md`, tagging every figure as table data, derived, user-specified, estimated, or GM ruling.
5. Stop after delivering the report and wait for further instructions before generating image prompts, calling an MCP image service, or building Blender/CAD models.

### Layout

```text
cp2020-acpa-design/
├── SKILL.md          # Main skill instructions
├── RULES.md          # Calculation guide and rule boundaries
├── REPORT.md         # Seven-section technical report template
├── example.json      # Sample loadout JSON
├── scripts/
│   ├── check.py      # Offline arithmetic checker (Python stdlib)
│   └── test_check.py # Unit tests
└── references/       # 18 extracted Maximum Metal rule files (Chinese)
```

### Installation

Copy the directory into your global OpenCode skills folder:

```powershell
Copy-Item -LiteralPath '.\cp2020-acpa-design' -Destination "$HOME\.config\opencode\skills" -Recurse
```

You can also clone this repository directly into `~/.config/opencode/skills/cp2020-acpa-design`.

### Running the checker and tests

The scripts only require Python 3.9+ standard library modules:

```bash
python scripts/check.py example.json
python -B scripts/test_check.py -v
```

### Example prompt

Invoke `@cp2020-acpa-design` in OpenCode with a brief such as:

> Design an industrial accident-rescue ACPA for Night City: SP40, total mass under 550 kg with pilot, budget 55,000 eb, towing and firefighting capability, no weapons. Pilot MA6.

### Notes

Rule tables and text are extracted from the Chinese *Cyberpunk 2020* compilation (`Maximum Metal` section) supplied locally. Because the source book does not define industrial dimensions or CAD geometry for every suit, dimensions and structural envelopes are labeled as estimates or rulings in the generated report.
