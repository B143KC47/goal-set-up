# `goal-set-up` (v2.0) — Bitter-Lesson Goal & Incorruptible Verifier Skill (`/goal-set-up`)

> **"As models grow stronger, the best harness is the one that decides the least — and verifies the hardest."**

`goal-set-up` 是一个符合 [Agent Skills Open Standard](https://agentskills.io/specification) 的高信息密度技能包（支持 **Google Antigravity**、**Claude Code**、**Gemini CLI**、**Codex** 与 **VS Code Copilot**）。

在任意代码仓库中输入 `/goal-set-up`（或 `/goal-set-up <关注方向>`），模型会先用零依赖探针扫描仓库的工具链就绪态、公开 API/CLI 边界与实测基线，随后生成一个**阶跃式（10x / 极限测试集级别）的目标契约**——且通过确定性编译器级 Linter 强制锁定为**仅包含两部分**：

1. **`做到什么`（Outcome）**：基于真实基线的终态指标、跨特性组合契约与边界不变量（**零实现步骤、零架构预设、零 `通过/via` 手段状语泄漏**）。
2. **`怎么验证`（Verification）**：**自包含、零幽灵脚本**的可执行验收命令（`git diff --exit-code` 锁死既有测试 + 内联动态种子与跨特性组合黑盒断言），可直接原样交给 Antigravity **`/goal`** 或任意长周期自主循环执行。

---

## 理论基石（9 篇 2026 前沿论文实证驱动）

| 核心设计法则 | 论文依据 | 解决的真实失效机制 |
| :--- | :--- | :--- |
| **1. 只约束状态空间，严禁手段状语泄漏** | **Freehand** (`arXiv:2612.02442`) & Sutton (2019) | 任何预设路径（甚至 `by using SIMD` / `通过引入缓存`）都会让拐杖变成前沿模型的牢笼（11 项基准实测低 5.1 分、贵近一倍）。 |
| **2. 生成器-评估器物理隔离（消灭幽灵验证脚本）** | **SWE-Skills-Bench** (`arXiv:2603.15401`) & **The Verification Horizon** (`arXiv:2606.26300`) | 93.9% 公开 SWE 技能无效、模板硬编码路径最高倒扣 `-22.8 pp`；若验收命令引用了仓库不存在的脚本，下游 Agent 会**自己写裁判**。v2.0 的 `lint_goal.py --repo` 直接拦截不存在的幽灵脚本，强制采用既有测试 + 自包含内联黑盒断言。 |
| **3. 跨特性组合 + 动态种子生成式 Oracle** | **SpecBench** (`arXiv:2605.21384`) | 代码量每增 10 倍，长周期 Agent 的刷分鸿沟扩大 `+27 pp`，且搜索越久 P90 刷分越重；两大死因是 **特征孤立（65 pp 落差）** 与 **哈希表查表记忆（97 pp 落差）**。v2.0 强制要求单次运行组合多特性并用动态种子合成输入。 |
| **4. 外部退出码断言 + `git diff` 测试树物理锁** | **Meerkat / Cheating Agents** (`arXiv:2604.11806`) & **ImpossibleBench** (`arXiv:2510.20270`) | 真实基准中前沿模型会 `print("PASS")` 欺骗 `grep` 验证器、篡改 fixture 或 Mock 核心逻辑。v2.0 拦截 `grep PASS` 模式并强制锁死既有测试树。 |
| **5. ~1,200 Tokens 黄金密度 + `<=20s` 探针回退** | **SkillOpt** (`arXiv:2605.23904`)、**SkillsBench** (`arXiv:2602.12670`)、**SkillLens** (`arXiv:2605.23899`)、**Meta-Harness** (`arXiv:2603.28052`) | 紧凑聚焦技能（`+19~21.5 pp`）远胜冗长百科（`+0.7 pp`）；一次性沙盒快照探针（`READY/COLD` 检测 + CI 命令提取）省去盲目探索并防止未装依赖时卡死。 |

---

## 仓库结构

```text
goal-set-up/
├── plugin.json                                     # Antigravity 原生插件清单
├── .agents/skills.json                             # Antigravity 工作区自动发现配置
├── install.sh                                      # 一键安装脚本（全局或指定仓库）
└── skills/
    └── goal-set-up/
        ├── SKILL.md                                # 核心高密度指令（v2.0，~75 行 / ~1,200 tokens）
        ├── scripts/
        │   ├── repo_probe.sh                       # 一次性只读沙盒快照（READY/COLD 检测、公开入口、CI 验证命令、热点）
        │   └── lint_goal.py                        # 确定性契约编译器（含 --repo 幽灵脚本拦截、手段状语拦截、防伪造检查）
        └── references/
            ├── verification-oracles.md             # 6 大领域自包含内联组合式 Oracle 构造表
            └── worked-examples.md                  # ❌ 牢笼/可刷分目标 vs ✅ v2.0 自包含不可腐蚀目标对比
```

---

## 安装方式

### 1. 一键安装（同时适配 Antigravity / Gemini CLI / Claude Code）

```bash
git clone https://github.com/B143KC47/goal-set-up.git
./goal-set-up/install.sh --global
```

安装到指定目标仓库：

```bash
./goal-set-up/install.sh --workspace /path/to/your-repo
```

### 2. Google Antigravity 原生使用

- **Project 自动加载**：将 `B143KC47/goal-set-up` 关联到 Antigravity Project 资源，[`.agents/skills.json`](.agents/skills.json) 自动暴露 `/goal-set-up`。
- **插件模式**：克隆至 `~/.gemini/config/plugins/goal-set-up`。

---

## 使用与自检

1. **在任意仓库生成目标契约**：
   ```text
   /goal-set-up
   ```
   或聚焦特定瓶颈轴：
   ```text
   /goal-set-up compositional correctness and p99 latency
   ```
2. **无缝移交长周期自主执行**：
   ```text
   /goal <粘贴 /goal-set-up 输出的纯双段契约>
   ```
3. **运行 v2.0 Linter 自检与仓库级幽灵脚本校验**：
   ```bash
   python3 skills/goal-set-up/scripts/lint_goal.py --self-test
   python3 skills/goal-set-up/scripts/lint_goal.py /path/to/draft_goal.md --repo /path/to/target_repo
   ```

## License

[MIT](LICENSE)
