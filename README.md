# `goal-set-up` — Bitter-Lesson Goal & Verification Skill (`/goal-set-up`)

> **"As models grow stronger, the best harness is the one that decides the least — and verifies the hardest."**

`goal-set-up` 是一个符合 [Agent Skills Open Standard](https://agentskills.io/specification) 的高信息密度技能包（支持 **Google Antigravity**、**Claude Code**、**Gemini CLI**、**Codex** 与 **VS Code Copilot**）。

在任意代码仓库中输入 `/goal-set-up`（或 `/goal-set-up <关注方向>`），模型会先对该仓库进行**只读实测探针扫描**（摸清架构栈、瓶颈热点与当前真实基线），随后输出一个**极具野心、难以通过常规小修小补达成（10x / 极限测试集级别）的目标契约**——且该目标被严格锁定为**仅包含两部分**：

1. **`做到什么`（Target Outcome）**：基于实测基线的跨越式终态指标与边界不变量（**零实现步骤、零架构预设**）。
2. **`怎么验证`（Verification Protocol）**：冷启动可执行的确定性验收命令（Oracle）与反作弊/零回归锁（Anti-Goodhart Locks）。

生成的输出可直接原样喂给 Antigravity 的 **`/goal`** 命令或任意长周期自主 Agent 循环（如 Freehand / Claude Code / Codex autonomous loop）。

---

## 为什么目标只能包含「做到什么」与「怎么验证」？（理论依据）

本技能的设计直接建立在 AI Agent Harness 与自主编码领域的四项核心研究之上：

1. **From Crutch to Cage — Harness 中的苦涩教训**（*Freehand: The Bitter Lesson Comes to Agent Harnesses*, Zeng et al., MSRA, [arXiv:2612.02442](https://arxiv.org/abs/2612.02442)；Sutton, *The Bitter Lesson*, 2019）：
   在模型看到运行时证据之前，任何人为预设的“解决路径”（指定重构哪些文件、使用什么数据结构/缓存库、分几步实施）对弱模型是拐杖（Crutch），对前沿模型却会变成牢笼（Cage）——实测在 11 项基准上不仅拉低准确率，还会增加近一倍成本。**因此，Goal 只能约束状态空间的终点边界，绝不能约束动作空间的搜索轨迹。**
2. **验证器决定自主 Agent 的能力上限**（Carlini, *Building a C Compiler with Parallel Claudes*, 2026；Rajasekaran, *Harness Design for Long-Running Application Development*, 2026）：
   越过单次生成天花板（One-Shot Ceiling）后，缺少硬核验证器的 Agent 会在 80% 处横向漂移或自我吹捧，而面对脆弱指标则会触发 Goodhart 定律（删测试、硬编码缓存、牺牲准确率换延迟）。`/goal-set-up` 强制要求 **Tier-1（差分/属性/基准真值 Oracle）** 或 **Tier-2（带反作弊锁的帕累托量化指标）**。
3. **不连续野心（The Carlini Zone）**：
   “提速 15%”或“补充单元测试”只会诱发局部打补丁；只有设定在物理/数学上可达但局部修补绝无可能完成的**阶跃目标**（如吞吐量 `>=10x`、P99 延迟 `<=0.1x`、外部酷刑测试集 `>=99%` 通过率），才能迫使自主模型跳出局部最优，发挥通用搜索与算力的真正优势。
4. **高信息密度与防负迁移技能结构**（*SkillLens: A Systematic Study of Model-Generated Agent Skills*, Huang et al., [arXiv:2605.23899](https://arxiv.org/abs/2605.23899)）：
   泛泛而谈的提示词会导致高达 25% 的负迁移；真正提升下游表现的是三个维度：**失败机制编码（Failure-Mechanism Encoding）**、**可执行具体性（Actionable Specificity）** 与 **高危行为黑名单（High-Risk Blacklist）**。本仓库还内置确定性校验脚本 [`lint_goal.py`](skills/goal-set-up/scripts/lint_goal.py)，在模型输出前自动拦截任何“实现泄漏（How-Leakage）”或模糊形容词。

---

## 仓库结构（渐进式上下文披露）

```text
goal-set-up/
├── plugin.json                                     # Antigravity 原生插件清单
├── .agents/skills.json                             # Antigravity 工作区自动发现配置
├── install.sh                                      # 一键安装脚本（全局或指定仓库）
└── skills/
    └── goal-set-up/
        ├── SKILL.md                                # 核心高密度指令（<150 行，按需加载）
        ├── scripts/
        │   ├── repo_probe.sh                       # 零依赖只读仓库探针（一键提取技术栈/热点/测试面）
        │   └── lint_goal.py                        # 确定性 Goal 契约校验器（拦截实现步骤泄漏与模糊指标）
        └── references/
            ├── verification-oracles.md             # 6 大领域可执行 Oracle 与反 Goodhart 锁速查表
            └── worked-examples.md                  # ❌ 牢笼式渐进目标 vs ✅ 苦涩教训阶跃目标对比范例
```

---

## 安装方式

### 1. 一键脚本安装（推荐：同时适配 Antigravity / Gemini CLI / Claude Code）

```bash
git clone https://github.com/B143KC47/goal-set-up.git
./goal-set-up/install.sh --global
```

也可以仅安装到某个具体项目仓库中：

```bash
./goal-set-up/install.sh --workspace /path/to/your-repo
```

### 2. Google Antigravity 原生使用

- **在 Project 中直接使用**：将 `B143KC47/goal-set-up` 关联到你的 Antigravity Project 资源中，[`.agents/skills.json`](.agents/skills.json) 会自动注册 `/goal-set-up`。
- **作为全局插件安装**：将本仓库克隆至 `~/.gemini/config/plugins/goal-set-up`（或通过 `install.sh --antigravity` 安装至 `~/.gemini/config/skills/goal-set-up`）。

### 3. Open Agent Skills CLI (`npx skills`)

```bash
npx skills add B143KC47/goal-set-up
```

---

## 使用工作流（`/goal-set-up` → `/goal`）

1. **生成高上限目标契约**：
   在目标代码仓库中运行：
   ```text
   /goal-set-up
   ```
   或者指定你关心的单一维度：
   ```text
   /goal-set-up end-to-end tail latency and memory footprint
   ```

2. **移交长周期自主执行**：
   确认输出的 `做到什么` 与 `怎么验证` 契约后，直接将其喂给自主执行循环（例如 Antigravity 的 `/goal`）：
   ```text
   /goal <粘贴 /goal-set-up 生成的目标契约>
   ```

---

## 自检与校验工具

你可以随时对任意手写或模型生成的 Goal 草稿运行内置的 Bitter-Lesson 契约校验器：

```bash
# 运行内置单元测试（验证正常样本通过与违规样本拦截）
python3 skills/goal-set-up/scripts/lint_goal.py --self-test

# 校验某个目标文件是否严格只包含 [做到什么 + 怎么验证] 且无实现泄漏
python3 skills/goal-set-up/scripts/lint_goal.py path/to/goal.md
```

## License

[MIT](LICENSE)
