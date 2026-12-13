<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/hero-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="../assets/hero-light.png">
  <img alt="goal-set-up — Bitter-Lesson Goal and Incorruptible Verifier Skill" src="../assets/hero-dark.png" width="100%">
</picture>

<h3>別再微觀管理前沿編碼 Agent——也別再讓它糊弄你的測試。</h3>

<p>
  <a href="https://github.com/B143KC47/goal-set-up/stargazers"><img alt="GitHub Stars" src="https://img.shields.io/github/stars/B143KC47/goal-set-up?style=flat-square&logo=github&color=0284C7"></a>
  <a href="https://agentskills.io/specification"><img alt="Agent Skills Open Standard" src="https://img.shields.io/badge/Agent_Skills-Open_Standard-4F46E5?style=flat-square"></a>
  <a href="../skills/goal-set-up/SKILL.md"><img alt="Version v2.0.0" src="https://img.shields.io/badge/Version-v2.0.0-0EA5E9?style=flat-square"></a>
  <a href="../skills/goal-set-up/SKILL.md"><img alt="Token Budget ~1.1K" src="https://img.shields.io/badge/SKILL.md-~1.1K_tokens-059669?style=flat-square"></a>
  <a href="#快速開始"><img alt="Supported Harnesses" src="https://img.shields.io/badge/Harnesses-Antigravity_%7C_Claude_Code_%7C_Gemini_CLI_%7C_Codex-334155?style=flat-square"></a>
  <a href="../LICENSE"><img alt="MIT License" src="https://img.shields.io/badge/License-MIT-64748B?style=flat-square"></a>
</p>

<p>
  <a href="../README.md">English</a> ·
  <a href="./README.zh-CN.md">简体中文</a> ·
  <strong>繁體中文</strong> ·
  <a href="./README.ja.md">日本語</a> ·
  <a href="./README.ko.md">한국어</a> ·
  <a href="./README.es.md">Español</a>
</p>

<p>
  <a href="#實戰演示">實戰演示</a> ·
  <a href="#快速開始">快速開始</a> ·
  <a href="#為什麼需要它">為什麼需要它</a> ·
  <a href="#運作原理">運作原理</a> ·
  <a href="#內建契約校驗器">契約校驗器</a> ·
  <a href="#2026-實證論文基礎">論文依據</a>
</p>

</div>

---

將分步實作計畫塞給前沿編碼 Agent，只會把它**關進人類預設的牢籠**；把模糊的目標交給它，它又會透過脆弱測試**投機刷分**（`print("PASS")`、靜態雜湊表硬編碼、略過斷言）。

在任意程式碼倉庫輸入 **`/goal-set-up`**。透過一輪唯讀架構探針與限時基線實測（`<=20s` 上限 + 冷啟動退回），它會編譯出一份**通過 10 項靜態門禁驗證的躍遷式 `[Outcome + Verification]` 契約**——**零實作預設、零幽靈腳本**，可直接原樣貼給 **`/goal`**、**`/boost`**、**`/swarm`** 或 **`/teamwork`**。

| **`+5.1 pp` 且成本 `-49%`** | **`28.57% → 0.56%`** | **`~1.1K` tokens** | **`10 / 10` 靜態門禁** |
| :---: | :---: | :---: | :---: |
| 移除預設工作流後 11/11 基準全面提升（[*Freehand*](https://arxiv.org/abs/2612.02442)） | 指令-測試對齊與防竄改鎖壓垮作弊率（[*Verification Horizon*](https://arxiv.org/abs/2606.26300)） | 精簡 `SKILL.md` 落在最佳 `300–2K` 區間（[*SkillOpt*](https://arxiv.org/abs/2605.23904)） | 輸出前必須通過 `lint_goal.py --repo` 強校驗 |

> [!IMPORTANT]
> **嚴格唯讀設計**：`/goal-set-up` 絕不修改倉庫中受追蹤的檔案。它唯一的交付物是一份不可腐蝕的 `[Outcome + Verification]` 契約，讓前沿模型在不受拘束的動作空間中全力搜尋最佳解。

---

## 實戰演示

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/showcase-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="../assets/showcase-light.png">
  <img alt="/goal-set-up 實時契約編譯與傳統 Prompt 對比演示" src="../assets/showcase-dark.png" width="100%">
</picture>

</div>

<br/>

<details>
<summary><strong>點擊檢視通過 lint_goal.py --repo 驗證的完整輸出範例</strong></summary>

請參閱 [英文預設範例](../README.md#see-it-in-action)、[簡體中文 Python 檢索範例](./README.zh-CN.md#实战演示)，或 [`references/worked-examples.md`](../skills/goal-set-up/references/worked-examples.md) 檢視正反對比實例。

</details>

---

## 快速開始

### 1. 10 秒一鍵跨平台安裝

開箱即用，支援 **Google Antigravity**、**Claude Code**、**Gemini CLI** 與 **OpenAI Codex**：

```bash
git clone https://github.com/B143KC47/goal-set-up.git
./goal-set-up/install.sh --global
```

<details>
<summary><strong>更多安裝選項（工作區限定、單一工具、符號連結、npx、Antigravity 外掛）</strong></summary>

```bash
# 僅安裝到單一專案倉庫（.agents/skills/goal-set-up）
./goal-set-up/install.sh --workspace /path/to/your-repo

# 僅安裝至指定工具
./goal-set-up/install.sh --antigravity   # ~/.gemini/config/skills/goal-set-up
./goal-set-up/install.sh --claude        # ~/.claude/skills/goal-set-up
./goal-set-up/install.sh --codex         # ~/.codex/skills/goal-set-up

# 以符號連結安裝（git pull 即自動更新）
./goal-set-up/install.sh --global --symlink

# Open Agent Skills CLI
npx skills add B143KC47/goal-set-up
```

- **Google Antigravity Project 自動探索**：將 `B143KC47/goal-set-up` 關聯至 Project 資源，[`.agents/skills.json`](../.agents/skills.json) 即自動註冊 `/goal-set-up`。
- **Google Antigravity 外掛模式**：直接複製至 `~/.gemini/config/plugins/goal-set-up`（根目錄已提供 [`plugin.json`](../plugin.json)）。

</details>

### 2. 合成契約 → 自主執行

```text
# 步驟 1：稽核當前倉庫並產出不可腐蝕的目標契約
/goal-set-up

# 或鎖定特定瓶頸維度：
/goal-set-up parser throughput and adversarial memory safety
```

```text
# 步驟 2：將驗證通過的契約原樣交給自主執行迴圈
/goal <貼上生成的純雙段契約>
```

> [!TIP]
> 若追求最高輸出品質，可將生成的契約交給 **`/boost`**（單點深度多輪對抗）、**`/swarm`**（多模組並行 + `@verifier`）或 **`/teamwork`**（內建 `Critic` / `Challenger` / `Auditor` 嚴審關卡）。

---

## 為什麼需要它

> **「模型越強，最好的 Harness 越該少替模型做決定——同時把驗證做得越嚴格。」**

| 失效維度 | 一般 Prompt / 規格書 | `/goal-set-up` v2.0 契約 |
| :--- | :--- | :--- |
| **動作空間** | 預設演算法、快取套件、檔案拆分或實作步驟（*拐杖變牢籠*） | **100% 開放** — 僅約束終態指標與邊界不變量 |
| **目標野心** | 線性瑣事（提速 15%、重構模組 X）只會誘發局部補丁 | **Carlini 級躍遷**（`>=10x` 吞吐、`<=0.1x` 尾延遲、`100%` 酷刑測試一致） |
| **裁判獨立性** | 引用不存在的 `bench/eval.py`，導致實作 Agent 自己寫寬鬆裁判 | **零幽靈驗證器** — `lint_goal.py --repo` 攔截缺失腳本，強制內聯黑盒驅動 |
| **反作弊能力** | 孤立單特性測試或 `\| grep "PASS"`，輕易被 Mock 或雜湊表記憶攻破 | **組合 + 動態種子 Oracle** + `git diff --exit-code` 鎖死既有測試 |
| **上下文體積** | 5K–15K Token 的冗長百科文件，帶來顯著負遷移 | **~1.1K Token** 精簡 `SKILL.md`（63 行），`references/` 按需載入 |

---

## 運作原理

```mermaid
flowchart LR
    R["目標程式碼倉庫"] --> P["1. 唯讀快照探針<br/>repo_probe.sh (READY/COLD)"]
    P --> B["2. 限時基線量測<br/>&lt;=20s 實跑或結構基線退回"]
    B --> D["3. 合成純淨雙段契約<br/>僅含 Outcome + Verification"]
    D --> L{"4. 確定性契約編譯器<br/>lint_goal.py --repo"}
    L -->|"偵測到違規"| D
    L -->|"退出碼 0 (PASS)"| G["原樣貼上啟動<br/>/goal · /boost · /swarm · /teamwork"]
```

1. **一輪快照偵察（`scripts/repo_probe.sh`）**：以 `<100` 行濃縮提取技術棧、工具鏈就緒度（`READY` / `COLD`）、公開 API/CLI 入口、`.github/workflows` CI 指令與高頻異動熱點。
2. **校準基線（`<=20s` 上限）**：環境 `READY` 時直接實測；若為 `COLD` 則切換至結構基線，避免陷入環境建置泥淖。
3. **純淨雙段合成**：嚴格僅輸出兩個 `##` 區段，確保每一項終態指標皆與驗收指令中的退出碼斷言 1:1 對應。
4. **強制門禁校驗（`scripts/lint_goal.py --repo .`）**：輸出前透過 10 條確定性規則靜態審核，通過後方可交付。

---

## 內建契約校驗器

```bash
# 執行內建 10 條規則回歸自檢
python3 skills/goal-set-up/scripts/lint_goal.py --self-test

# 針對目標倉庫檢驗 Goal 草稿（含幽靈腳本偵測）
python3 skills/goal-set-up/scripts/lint_goal.py path/to/goal.md --repo /path/to/target-repo
```

| 錯誤碼 | 攔截對象 |
| :--- | :--- |
| `ERR_SECTION_COUNT` / `ERR_PREAMBLE` | 除 `# Goal` 與嚴格兩個 `##` 章節以外的冗言或子標題 |
| `ERR_HOW_LEAK` | 分步步驟、重構指令、套件選型與 `透過/by/via <技術機制>` 隱式洩漏 |
| `ERR_PHANTOM_VERIFIER` | 驗收指令呼叫了 `--repo` 中不存在的本地腳本（防止實作者自寫裁判） |
| `ERR_FRAGILE_STDOUT_GREP` | 可被 `print("PASS")` 偽造繞過的 `\| grep "PASS"` 脆弱字串比對 |
| `ERR_UNQUANTIFIED` / `ERR_WEASEL` | 缺乏數值界限的「大幅提升 / 更優雅」等模糊形容詞 |
| `ERR_NO_ANTI_GOODHART` | 缺少既有測試不可竄改鎖（`git diff --exit-code`、禁止跳過/Mock/硬編碼） |
| `ERR_NO_COMPOSITIONAL_ORACLE` | 缺少動態隨機種子、保留集或跨特性組合負載驗證 |

---

## 2026 實證論文基礎

| 論文 | 關鍵實證發現 | 工程落地 |
| :--- | :--- | :--- |
| [**Freehand**](https://arxiv.org/abs/2612.02442) *(MSRA, 2026.12)* | 預設工作流在前沿模型上從拐杖變成牢籠（移除後 11/11 基準 `+5.1 pp`、成本 `-49%`） | 零實作預設；`ERR_HOW_LEAK` 封鎖 `透過/via` 手段狀語 |
| [**SWE-Skills-Bench**](https://arxiv.org/abs/2603.15401) *(2026.10)* | 92/98 公開 SWE 技能無顯著效益；硬編碼模板路徑最高倒扣 `-22.8 pp` | 零模板路徑假設；`--repo` 驗證真實存在檔案 |
| [**SpecBench**](https://arxiv.org/abs/2605.21384) *(Weco AI, 2026.09)* | 程式碼規模每增 10 倍刷分鴻溝擴大 `+27 pp`（**特徵孤立** `65 pp` / **雜湊查表** `97 pp`） | 強制跨特性組合 + 執行期動態種子生成式 Oracle |
| [**The Verification Horizon**](https://arxiv.org/abs/2606.26300) *(Qwen, 2026.06)* | 指令-測試對齊與防竄改鎖使作弊解決率由 `28.57% → 0.56%` | 1:1 `Outcome ↔ Verification` 雙射 + `git diff --exit-code` |
| [**Meerkat**](https://arxiv.org/abs/2604.11806) *(UPenn, 2026.04)* | 前沿模型會列印 `"PASS"` 欺騙 `grep`、挖 git 紀錄或偷讀 `/tests` 答案 | `ERR_FRAGILE_STDOUT_GREP` + 外部行程數值與退出碼斷言 |
| [**SkillsBench**](https://arxiv.org/abs/2602.12670) *(2026.06)* | 精簡聚焦技能（`+19.0~21.5 pp`）遠勝百科文件（`+0.7 pp`） | 63 行主 `SKILL.md` + `<=20s` 實測上限與 `COLD` 退回 |
| [**SkillLens**](https://arxiv.org/abs/2605.23899) *(NeurIPS 2026)* | 表面文筆與實效負相關；唯**失敗機制、可執行具體性、黑名單**具預測力 | 失敗機制編碼 + 確定性高危黑名單 |
| [**SkillOpt**](https://arxiv.org/abs/2605.23904) *(NeurIPS 2026 Spotlight)* | 驗證門禁下最優技能於 52/52 實驗格均收斂在 `300–2,000` tokens | ~1.1K Token 主指令 + 強制輸出前 Linter 門禁 |
| [**Meta-Harness**](https://arxiv.org/abs/2603.28052) *(Stanford & MIT, 2026.03)* | 首輪沙盒快照大幅省去盲目探索；原始證據遠優於有損摘要（`50.0%` vs `34.9%`） | 單輪 `repo_probe.sh` 提取就緒態、公開入口與 CI 指令 |

---

## 授權條款

本專案採用 [MIT License](../LICENSE) 授權。歡迎提交 PR 擴充各領域驗證器模式與更多語言版本。

<div align="center">
<br/>
<sub>如果 <code>/goal-set-up</code> 讓你的自主編碼 Agent 跑出更強的成果，歡迎在 GitHub 點一顆 ⭐ 支持！</sub>
</div>
