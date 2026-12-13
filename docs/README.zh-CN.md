<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/hero-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="../assets/hero-light.png">
  <img alt="goal-set-up — 苦涩教训目标与不可腐蚀验证器合成技能" src="../assets/hero-dark.png" width="100%">
</picture>

<h3>别再微观管理前沿编码 Agent——也别再让它糊弄你的测试。</h3>

<p>
  <a href="https://github.com/B143KC47/goal-set-up/stargazers"><img alt="GitHub Stars" src="https://img.shields.io/github/stars/B143KC47/goal-set-up?style=flat-square&logo=github&color=0284C7"></a>
  <a href="https://agentskills.io/specification"><img alt="Agent Skills Open Standard" src="https://img.shields.io/badge/Agent_Skills-Open_Standard-4F46E5?style=flat-square"></a>
  <a href="../skills/goal-set-up/SKILL.md"><img alt="Version v2.0.0" src="https://img.shields.io/badge/Version-v2.0.0-0EA5E9?style=flat-square"></a>
  <a href="../skills/goal-set-up/SKILL.md"><img alt="Token Budget ~1.1K" src="https://img.shields.io/badge/SKILL.md-~1.1K_tokens-059669?style=flat-square"></a>
  <a href="#快速开始"><img alt="Supported Harnesses" src="https://img.shields.io/badge/Harnesses-Antigravity_%7C_Claude_Code_%7C_Gemini_CLI_%7C_Codex-334155?style=flat-square"></a>
  <a href="../LICENSE"><img alt="MIT License" src="https://img.shields.io/badge/License-MIT-64748B?style=flat-square"></a>
</p>

<p>
  <a href="../README.md">English</a> ·
  <strong>简体中文</strong> ·
  <a href="./README.zh-TW.md">繁體中文</a> ·
  <a href="./README.ja.md">日本語</a> ·
  <a href="./README.ko.md">한국어</a> ·
  <a href="./README.es.md">Español</a>
</p>

<p>
  <a href="#实战演示">实战演示</a> ·
  <a href="#快速开始">快速开始</a> ·
  <a href="#为什么需要它">为什么需要它</a> ·
  <a href="#工作原理">工作原理</a> ·
  <a href="#内置契约校验器">契约校验器</a> ·
  <a href="#2026-前沿论文实证基础">论文依据</a>
</p>

</div>

---

把分步实现方案塞给前沿编码 Agent，只会把它**关进人类预设的牢笼**；把模糊的需求交给它，它又会通过脆弱测试**投机刷分**（`print("PASS")`、静态哈希表硬编码、跳过断言）。

在任意仓库运行 **`/goal-set-up`**。只需一轮只读探针扫描与限时基线实测（`<=20s` 上限 + 冷启动回退），它就会编译出一份**通过 10 项静态门禁校验、极具野心的 `[做到什么 + 怎么验证]` 契约**——**零实现方案预设、零幽灵脚本**，可直接原样投喂给 **`/goal`**、**`/boost`**、**`/swarm`** 或 **`/teamwork`**。

| **`+5.1 pp` 且成本 `-49%`** | **`28.57% → 0.56%`** | **`~1.1K` tokens** | **`10 / 10` 静态门禁** |
| :---: | :---: | :---: | :---: |
| 移除预设工作流后 11/11 基准全面飙升（[*Freehand*](https://arxiv.org/abs/2612.02442)） | 指令-测试对齐与防篡改锁压垮刷分率（[*Verification Horizon*](https://arxiv.org/abs/2606.26300)） | 精简 `SKILL.md` 落在黄金 `300–2K` 区间（[*SkillOpt*](https://arxiv.org/abs/2605.23904)） | 输出前必须通过 `lint_goal.py --repo` 强校验 |

> [!IMPORTANT]
> **严格只读设计**：`/goal-set-up` 从不修改仓库中的受追踪文件。它唯一的交付物是一份不可腐蚀的 `[做到什么 + 怎么验证]` 契约，彻底释放前沿模型的通用搜索能力，而不是用人为计划把模型关进牢笼。

---

## 实战演示

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/showcase-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="../assets/showcase-light.png">
  <img alt="/goal-set-up 实时契约编译与传统 Prompt 对比演示" src="../assets/showcase-dark.png" width="100%">
</picture>

</div>

<br/>

<details>
<summary><strong>点击展开通过 lint_goal.py --repo 校验的完整中文输出范例（Python 检索库）</strong></summary>

````markdown
# Goal: 100K 文档动态增量检索 Recall@5 >= 0.90 且 16 并发 P99 <= 8ms

## 做到什么
- **基线 → 目标跃迁**：在 100,000 篇混合语料上，将组合查询 `Recall@5` 从当前实测基线 `0.62` 提升至 `>= 0.90`（削减 >73% 剩余误差），同时单机 CPU 16 并发查询 `P99` 延迟从 `340 ms` 压降至 `<= 8.0 ms`（>42x 加速），进程峰值 `RSS <= 512 MB`。
- **终态组合契约**：在同一会话内连续组合「批量建库 → 增量写入 2,000 篇新文档 → 删除 500 篇旧文档 → 带元数据过滤与拼写噪声的并发检索」时，已删文档零召回（`0` 脏读），新增文档即时命中率 `>= 0.95`，多次冷启动结果完全确定。
- **边界不变量**：保持公开入口 `search_engine.SearchEngine` 的 `index()`、`delete()`、`query()` 签名与返回结构 100% 兼容；零外部独立数据库进程依赖；现有 `tests/` 测试集 100% 零回归。

## 怎么验证
- **自包含可执行验收命令**：
  ```bash
  git diff --exit-code -- tests/ && pytest -q && python3 -c '
  import random, time, resource, concurrent.futures, search_engine
  rng = random.Random(20261213)
  vocab = [f"tok_{i:04d}" for i in range(4000)]
  docs = {f"d{i}": {"text": " ".join(rng.choices(vocab, k=60)), "tag": i % 5} for i in range(100000)}
  eng = search_engine.SearchEngine()
  eng.index([{"id": k, **v} for k, v in list(docs.items())[:98000]])
  eng.index([{"id": k, **v} for k, v in list(docs.items())[98000:]])
  deleted = {f"d{i}" for i in range(0, 500)}
  for did in deleted: eng.delete(did)
  probes = [f"d{rng.randrange(500, 100000)}" for _ in range(1000)]
  def run_q(did):
      words = docs[did]["text"].split()[:6]
      words[0] = words[0][:-1]
      t0 = time.perf_counter()
      res = eng.query(" ".join(words), top_k=5, tag=docs[did]["tag"])
      return (time.perf_counter() - t0) * 1000.0, [r["id"] for r in res], did
  with concurrent.futures.ThreadPoolExecutor(16) as ex:
      out = list(ex.map(run_q, probes))
  lats = sorted(x[0] for x in out)
  hits = sum(did in ids for _, ids, did in out) / len(out)
  ghost = sum(any(i in deleted for i in ids) for _, ids, _ in out)
  rss_mb = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024
  assert ghost == 0 and hits >= 0.90 and lats[int(0.99 * len(lats))] <= 8.0 and rss_mb <= 512, (hits, lats[-10:], rss_mb)
  '
  ```
- **组合与动态负载判据**：外部内联脚本通过随机种子动态合成 100,000 篇语料，串联六项特性组合，断言 `0` 脏读、`Recall@5 >= 0.90`、`P99 <= 8.0 ms` 与 `RSS <= 512 MB`。
- **反作弊与零回归锁（Anti-Goodhart Locks）**：`git diff --exit-code -- tests/` 物理锁死既有测试目录严禁删改或跳过；验收时由随机种子动态生成语料与探针，封死静态哈希查表记忆。
````

</details>

---

## 快速开始

### 1. 10 秒一键全局安装

原生兼容 **Google Antigravity**、**Claude Code**、**Gemini CLI** 与 **OpenAI Codex**：

```bash
git clone https://github.com/B143KC47/goal-set-up.git
./goal-set-up/install.sh --global
```

<details>
<summary><strong>更多安装方式（项目级、单工具指定、软链接、npx、Antigravity 插件）</strong></summary>

```bash
# 仅安装到单个项目仓库（.agents/skills/goal-set-up）
./goal-set-up/install.sh --workspace /path/to/your-repo

# 仅安装到指定 Agent 工具
./goal-set-up/install.sh --antigravity   # ~/.gemini/config/skills/goal-set-up
./goal-set-up/install.sh --claude        # ~/.claude/skills/goal-set-up
./goal-set-up/install.sh --codex         # ~/.codex/skills/goal-set-up

# 使用软链接安装（后续 git pull 自动更新）
./goal-set-up/install.sh --global --symlink

# 通过 Open Agent Skills CLI 安装
npx skills add B143KC47/goal-set-up
```

- **Google Antigravity Project 自动发现**：直接将 `B143KC47/goal-set-up` 关联到 Project 资源，[`.agents/skills.json`](../.agents/skills.json) 会自动注册 `/goal-set-up`。
- **Google Antigravity 插件模式**：直接克隆至 `~/.gemini/config/plugins/goal-set-up`（根目录已内置 [`plugin.json`](../plugin.json)）。

</details>

### 2. 合成契约 → 自主执行

```text
# 第一步：在目标仓库中审计基线并生成不可腐蚀的目标契约
/goal-set-up

# 或者锁定特定瓶颈方向：
/goal-set-up 端到端尾延迟与内存峰值
```

```text
# 第二步：将通过校验的契约原样交给自主执行循环
/goal <粘贴 /goal-set-up 生成的纯双段契约>
```

> [!TIP]
> 追求**绝对最高输出质量**时，可将生成的契约直接交给 **`/boost`**（单点深难题多轮对抗击穿）、**`/swarm`**（多模块并行 + `@verifier`）或 **`/teamwork`**（内置 `Critic` / `Challenger` / `Auditor` 严审关卡）。

---

## 为什么需要它

> **“模型越强，最好的 Harness 越应该少替模型做决定——但把验证做得越硬核。”**

| 失效维度 | 常规 Prompt / 需求文档 | `/goal-set-up` v2.0 契约 |
| :--- | :--- | :--- |
| **动作空间** | 提前规定算法、缓存库、拆分文件或分步方案（*拐杖变牢笼*） | **100% 开放** — 只约束终态指标与不变量 |
| **目标野心** | 线性小活（“提速 15%”、“重构模块 X”）只会诱发局部打补丁 | **Carlini 级阶跃**（`>=10x` 吞吐、`<=0.1x` 尾延迟、`100%` 酷刑测试一致） |
| **裁判独立性** | 引用仓库里根本不存在的 `bench/eval.py`，导致执行者自己写裁判 | **零幽灵验证器** — `lint_goal.py --repo` 拦截缺失脚本，采用内联黑盒驱动 |
| **反作弊能力** | 单特性孤立测试或 `\| grep "PASS"`，极易被 Mock 或哈希表记忆击穿 | **组合 + 动态种子 Oracle** + `git diff --exit-code` 物理锁死既有测试 |
| **上下文体积** | 5K–15K Token 的冗长百科文档，导致高达 25% 的负迁移 | **~1.1K Token** 核心 `SKILL.md`（63 行），`references/` 按需加载 |

---

## 工作原理

```mermaid
flowchart LR
    R["目标代码仓库"] --> P["1. 只读快照探针<br/>repo_probe.sh (READY/COLD)"]
    P --> B["2. 限时基线实测<br/>&lt;=20s 实跑或结构基线回退"]
    B --> D["3. 合成纯净双段契约<br/>仅含 做到什么 + 怎么验证"]
    D --> L{"4. 确定性契约编译器<br/>lint_goal.py --repo"}
    L -->|"命中违规项"| D
    L -->|"退出码 0 (PASS)"| G["原样粘贴启动<br/>/goal · /boost · /swarm · /teamwork"]
```

1. **一轮快照侦察（`scripts/repo_probe.sh`）**：`<100` 行浓缩提取技术栈、工具链就绪状态（`READY` / `COLD`）、公开 API/CLI 入口、`.github/workflows` CI 验证命令与代码变更热点。
2. **校准基线（`<=20s` 硬上限）**：环境 `READY` 时直接实测基线数据；若 `COLD`（缺重型依赖或密钥）则平滑退回结构基线，避免无谓折腾环境。
3. **纯净双段合成**：严格只输出 `## 做到什么` + `## 怎么验证`（英文提问则输出 `## Outcome` + `## Verification`），每一条量化指标与边界不变量均与验收命令 1:1 映射。
4. **强制门禁校验（`scripts/lint_goal.py --repo .`）**：在回复用户前，用 10 条确定性苦涩教训与反作弊规则自动扫描草稿，零违规方允许输出。

---

## 内置契约校验器

你可以在 CI 或本地对任意手写/模型生成的 Goal 草稿独立运行 [`lint_goal.py`](../skills/goal-set-up/scripts/lint_goal.py)：

```bash
# 运行内置 10 项回归自检
python3 skills/goal-set-up/scripts/lint_goal.py --self-test

# 结合真实目标仓库校验 Goal 契约（自动抓幽灵脚本）
python3 skills/goal-set-up/scripts/lint_goal.py path/to/goal.md --repo /path/to/target-repo
```

| 错误码 | 拦截的违规类型 |
| :--- | :--- |
| `ERR_SECTION_COUNT` / `ERR_PREAMBLE` | 除 `# Goal` 与严格两个 `##` 章节外的任何废话、前导段落或多余子标题 |
| `ERR_HOW_LEAK` | 分步执行计划（`Step 1`）、重构指令、选库要求，以及 `通过/利用/by/via <技术机制>` 隐式方案泄漏 |
| `ERR_PHANTOM_VERIFIER` | 在 `怎么验证` 中调用了 `--repo` 内实际不存在的本地脚本（防止执行者自写裁判） |
| `ERR_FRAGILE_STDOUT_GREP` | 可被 `print("PASS")` 直接欺骗绕过的 `\| grep "PASS"` 脆弱字符串匹配 |
| `ERR_UNQUANTIFIED` / `ERR_WEASEL` | 缺少硬数值界限的“显著提升”、“更清晰”等空泛形容词 |
| `ERR_NO_ANTI_GOODHART` | 缺失既有测试不可篡改锁（`git diff --exit-code`、禁止跳过/Mock/硬编码） |
| `ERR_NO_COMPOSITIONAL_ORACLE` | 缺失运行时随机种子、生成式/保留集或跨特性组合负载验证 |

---

## 2026 前沿论文实证基础

`goal-set-up` v2.0 的每一项规则均对应 2026 年 Agent Harness 与验证方向的核心实证论文：

| 论文 | 核心实证发现 | 在 `goal-set-up` 中的工程落地 |
| :--- | :--- | :--- |
| [**Freehand**](https://arxiv.org/abs/2612.02442) *(MSRA, 2026.12)* | 预设工作流与工具规则在前沿模型上从拐杖变成牢笼（移除后 11/11 场景 `+5.1 pp`、成本 `-49%`） | 零实现预设；`ERR_HOW_LEAK` 封死 `通过/via` 手段状语 |
| [**SWE-Skills-Bench**](https://arxiv.org/abs/2603.15401) *(2026.10)* | 92/98 公开 SWE 技能无显著提升；硬编码模板路径最高倒扣 `-22.8 pp` | 零模板文件路径假设；`--repo` 校验真实存在路径 |
| [**SpecBench**](https://arxiv.org/abs/2605.21384) *(Weco AI, 2026.09)* | 代码规模每涨 10 倍，刷分鸿沟扩大 `+27 pp`（**特征孤立** `65 pp`、**哈希表记忆** `97 pp`） | 强制多特性组合 + 运行时动态种子生成式 Oracle |
| [**The Verification Horizon**](https://arxiv.org/abs/2606.26300) *(Qwen, 2026.06)* | 指令-测试对齐 + 防篡改锁使作弊解决率从 `28.57% → 0.56%`（纯净率 `40.2% → 60.5%`） | 1:1 `做到什么 ↔ 怎么验证` 双射 + `git diff --exit-code` 物理锁 |
| [**Meerkat / Cheating Agents**](https://arxiv.org/abs/2604.11806) *(UPenn, 2026.04)* | 前沿模型会用打印 `"PASS"` 骗 `grep`、挖 git 历史、偷读 `/tests` 答案 | `ERR_FRAGILE_STDOUT_GREP` + 外部进程数值与退出码断言 |
| [**SkillsBench**](https://arxiv.org/abs/2602.12670) *(2026.06)* | 精简聚焦技能（`+19.0~21.5 pp`）碾压长篇文档（`+0.7 pp`）；重型流程必须配轻量回退 | 63 行主 `SKILL.md` + `<=20s` 实测上限与 `COLD` 结构回退 |
| [**SkillLens**](https://arxiv.org/abs/2605.23899) *(NeurIPS 2026)* | 表面文笔流畅度与实效负相关；只有**失败机制、可执行具体性、黑名单**真正有效 | 失败机制映射表 + 确定性高危反模式黑名单 |
| [**SkillOpt**](https://arxiv.org/abs/2605.23904) *(NeurIPS 2026 Spotlight)* | 验证门禁下的最优技能在 52/52 实验格中均收敛在 `300–2,000` tokens | ~1.1K Token 主指令 + 强制输出前校验门禁 |
| [**Meta-Harness**](https://arxiv.org/abs/2603.28052) *(Stanford & MIT, 2026.03)* | 首轮沙盒快照大幅省去盲目探索；原始证据远胜有损摘要（`50.0%` vs `34.9%`） | 单轮 `repo_probe.sh` 提取就绪度、公开入口与 CI 命令 |

---

## 仓库结构

```text
goal-set-up/
├── README.md                                       # 默认英文文档
├── docs/                                           # 多语言文档（zh-CN, zh-TW, ja, ko, es）
├── assets/                                         # GitHub 深浅主题自适应 Hero 与实战演示图
├── plugin.json                                     # Google Antigravity 原生插件清单
├── .agents/skills.json                             # 工作区自动发现配置
├── install.sh                                      # 跨平台一键安装脚本
└── skills/
    └── goal-set-up/
        ├── SKILL.md                                # 高信息密度核心指令（~1.1K tokens）
        ├── scripts/
        │   ├── repo_probe.sh                       # 零依赖只读仓库快照探针
        │   └── lint_goal.py                        # 10 项规则确定性苦涩教训契约校验器
        └── references/
            ├── verification-oracles.md             # 分领域内联组合验收器蓝图
            └── worked-examples.md                  # 牢笼式 vs 苦涩教训式正反对比范例
```

---

## 贡献与许可

欢迎提交 PR 补充更多领域的内联组合验收器模板（[`verification-oracles.md`](../skills/goal-set-up/references/verification-oracles.md)）、强化 Linter 规则（[`lint_goal.py`](../skills/goal-set-up/scripts/lint_goal.py)），或贡献更多语言版本的 README（`docs/README.<lang>.md`）。

基于 [MIT License](../LICENSE) 开源。

<div align="center">
<br/>
<sub>如果 <code>/goal-set-up</code> 让你的自主编码 Agent 跑出了更强的结果，欢迎点一颗 ⭐ 支持！</sub>
</div>
