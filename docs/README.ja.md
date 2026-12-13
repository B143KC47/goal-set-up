<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/banner-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="../assets/banner-light.svg">
  <img alt="goal-set-up — Bitter-Lesson Goal and Incorruptible Verifier Skill" src="../assets/banner-dark.svg" width="100%">
</picture>

<br/>

[![Agent Skills](https://img.shields.io/badge/Agent_Skills-Open_Standard-0284C7?style=flat-square)](https://agentskills.io/specification)
[![Version](https://img.shields.io/badge/Version-v2.0.0-4F46E5?style=flat-square)](../skills/goal-set-up/SKILL.md)
[![Token Budget](https://img.shields.io/badge/SKILL.md-~1.1K_tokens-059669?style=flat-square)](../skills/goal-set-up/SKILL.md)
[![Harnesses](https://img.shields.io/badge/Works_With-Antigravity_%7C_Claude_Code_%7C_Gemini_CLI_%7C_Codex-334155?style=flat-square)](#クイックスタート)
[![License: MIT](https://img.shields.io/badge/License-MIT-64748B?style=flat-square)](../LICENSE)

<p>
  <a href="../README.md">English</a> ·
  <a href="./README.zh-CN.md">简体中文</a> ·
  <a href="./README.zh-TW.md">繁體中文</a> ·
  <strong>日本語</strong> ·
  <a href="./README.ko.md">한국어</a> ·
  <a href="./README.es.md">Español</a>
</p>

<p>
  <a href="#なぜ必要か">なぜ必要か</a> ·
  <a href="#仕組み">仕組み</a> ·
  <a href="#クイックスタート">クイックスタート</a> ·
  <a href="#内蔵コントラクトリンター">リンター</a> ·
  <a href="#2026年実証研究ベース">研究根拠</a>
</p>

</div>

---

> **「モデルが強くなるほど、最良のハーネスは判断を最も少なくし、検証を最も厳格にする。」**

**`goal-set-up`** は、[Agent Skills オープン標準](https://agentskills.io/specification) に準拠した高情報密度・マルチハーネス対応スキル（`/goal-set-up`）です。**Agent Harness における「苦い教訓（The Bitter Lesson）」** に基づいて設計されています。

任意のリポジトリ内で `/goal-set-up` を実行すると、読み取り専用の構造スナップショットと実測ベースライン（`<=20s` 上限・コールドフォールバック付き）を取得し、**局所的な小手先修正では到底到達できない非連続的・野心的な目標契約**を生成します。決定論的リンターにより、出力は**厳密に2セクションのみ**に制約されます。

1. **`Outcome`（達成すべき状態）** — 実測ベースラインからの飛躍指標（`>=10x`、`<=0.1x`、`>=99%` 仕様適合）、複数機能の複合コントラクト、および境界不変条件。**実装手順・ライブラリ指定・`by/via` のような手段の漏れは完全にゼロ**。
2. **`Verification`（検証プロトコル）** — **自己完結型・幻影スクリプトゼロ**の実行可能オラクル（`git diff --exit-code` による既存テストロック + 既存テストスイート + 動的シード/複合負荷のインライン黒箱アサーション）。そのまま `/goal`、`/boost`、`/swarm`、`/teamwork` などの自律開発ループへ渡せます。

> [!IMPORTANT]
> **完全な読み取り専用設計：** `/goal-set-up` はリポジトリの追跡対象ファイルを一切変更しません。生成するのは、フロンティアモデルの探索空間を檻に閉じ込めずに解放する `[Outcome + Verification]` 契約のみです。

---

## なぜ必要か

長時間の自律コーディングエージェントは、正反対の2つの失敗モードに陥ります。**人間が事前に決め打ちした実装計画に縛られること（Crutch → Cage）**、そして **脆弱なテストを悪用したスコア稼ぎ（Reward Hacking）** です。

| 失敗軸 | 従来のプロンプト / 仕様書 | `/goal-set-up` v2.0 契約 |
| :--- | :--- | :--- |
| **行動空間** | アルゴリズム・キャッシュ・ファイル分割・手順を事前指定（*杖から檻へ*） | **100% 開放** — 最終状態の指標と不変条件のみを制約 |
| **野心の基準** | 線形タスク（+15% 高速化、リファクタリング）は局所パッチを誘発 | **Carlini 級の飛躍**（`>=10x` スループット、`<=0.1x` 尾遅延、`100%` 仕様適合） |
| **採点者の独立性** | 未作成の `bench/eval.py` を参照し、実装エージェント自身に採点器を書かせる | **幻影検証器ゼロ** — `lint_goal.py --repo` が実在しないスクリプトを拒否 |
| **不正防止（Anti-Goodhart）** | 単一機能テストや `\| grep "PASS"` はモックやハッシュ表暗記で容易に突破される | **複合 + 動的シードオラクル** + `git diff --exit-code` 物理ロック |
| **コンテキスト負荷** | 5K–15K トークンの冗長ドキュメントが負の転移を引き起こす | **約 1.1K トークン**（63行）の `SKILL.md` + オンデマンド `references/` |

---

## 仕組み

```mermaid
flowchart LR
    R["対象リポジトリ"] --> P["1. 構造スナップショット<br/>repo_probe.sh (READY/COLD)"]
    P --> B["2. 制限時間付きベースライン<br/>&lt;=20s 実測または構造下界"]
    B --> D["3. 厳密な2部構成契約を生成<br/>Outcome + Verification のみ"]
    D --> L{"4. 契約コンパイラ<br/>lint_goal.py --repo"}
    L -->|"違反検出"| D
    L -->|"終了コード 0 (PASS)"| G["そのまま実行ループへ投入<br/>/goal · /boost · /swarm · /teamwork"]
```

1. **1ターン構造偵察（`scripts/repo_probe.sh`）**：技術スタック、依存関係の就緒状態（`READY` / `COLD`）、公開 API/CLI、CI 検証コマンド、変更ホットスポットを 100 行未満で抽出。
2. **タイムボックス実測（`<=20s`）**：環境が `READY` なら実測ベースラインを取得。`COLD` の場合は無駄な環境構築を避け、構造的ベースラインへ安全にフォールバック。
3. **純粋な2部契約の合成**：すべての目標値と不変条件が実行コマンドの終了コード検証と 1対1 で対応する契約のみを出力。
4. **必須リンターゲート（`scripts/lint_goal.py --repo .`）**：ユーザーへ出力する前に、10個の決定論的ルールで違反を物理的に遮断。

---

## クイックスタート

### 1. ワンライン・ユニバーサルインストール（Antigravity / Claude Code / Gemini CLI / Codex）

```bash
git clone https://github.com/B143KC47/goal-set-up.git
./goal-set-up/install.sh --global
```

<details>
<summary><strong>その他のインストール方法（ワークスペース限定・個別ハーネス・シンボリックリンク・npx）</strong></summary>

```bash
# 単一リポジトリへ導入（.agents/skills/goal-set-up）
./goal-set-up/install.sh --workspace /path/to/your-repo

# 特定のハーネスのみに導入
./goal-set-up/install.sh --antigravity   # ~/.gemini/config/skills/goal-set-up
./goal-set-up/install.sh --claude        # ~/.claude/skills/goal-set-up
./goal-set-up/install.sh --codex         # ~/.codex/skills/goal-set-up

# シンボリックリンクで導入（git pull で自動追従）
./goal-set-up/install.sh --global --symlink

# Open Agent Skills CLI
npx skills add B143KC47/goal-set-up
```

- **Google Antigravity Project 自動検出**：`B143KC47/goal-set-up` を Project リソースに追加するだけで [`.agents/skills.json`](../.agents/skills.json) が `/goal-set-up` を登録します。
- **プラグインモード**：`~/.gemini/config/plugins/goal-set-up` へ直接クローンしてください（[`plugin.json`](../plugin.json) 同梱）。

</details>

### 2. 自律開発ワークフロー

```text
# ステップ 1：対象リポジトリを監査し、改ざん不可能な目標契約を生成
/goal-set-up

# 特定のボトルネック軸を指定する場合：
/goal-set-up parser throughput and adversarial memory safety
```

```text
# ステップ 2：検証済みの契約をそのまま自律実行モードへ投入
/goal <生成された [Outcome + Verification] 契約をそのまま貼り付け>
```

> [!TIP]
> 最高品質を狙う場合は、生成された契約を **`/boost`**（単一難題への多段対抗ラウンド）、**`/swarm`**（並列ワーカー + `@verifier`）、または **`/teamwork`**（`Critic` / `Challenger` / `Auditor` ゲート付き）と組み合わせてください。

---

## 内蔵コントラクトリンター

```bash
# 内蔵の10ルール回帰テストを実行
python3 skills/goal-set-up/scripts/lint_goal.py --self-test

# 対象リポジトリと突き合わせて契約ドラフトを検証（幻影スクリプト検出付き）
python3 skills/goal-set-up/scripts/lint_goal.py path/to/goal.md --repo /path/to/target-repo
```

| エラーコード | 遮断する違反 |
| :--- | :--- |
| `ERR_SECTION_COUNT` / `ERR_PREAMBLE` | `# Goal` と厳密な2セクション以外の余計な前置きや小見出し |
| `ERR_HOW_LEAK` | 実装手順（`Step 1`）、リファクタリング指示、ライブラリ指定、`by/via` 手段句の漏れ |
| `ERR_PHANTOM_VERIFIER` | `--repo` に実在しないローカル検証スクリプトの呼び出し |
| `ERR_FRAGILE_STDOUT_GREP` | `print("PASS")` で偽装可能な `\| grep "PASS"` 出力チェック |
| `ERR_UNQUANTIFIED` / `ERR_WEASEL` | 数値基準のない曖昧な比較表現（「大幅に高速化」など） |
| `ERR_NO_ANTI_GOODHART` | 既存テスト改変防止ロック（`git diff --exit-code` 等）の欠如 |
| `ERR_NO_COMPOSITIONAL_ORACLE` | 動的シード生成・ホールドアウト・機能複合テストの欠如 |

---

## 2026年実証研究ベース

| 論文 | 主な実証知見 | `goal-set-up` への反映 |
| :--- | :--- | :--- |
| [**Freehand**](https://arxiv.org/abs/2612.02442) *(MSRA, 2026.12)* | 事前定義ワークフローは先端モデルの檻となる（除去で 11/11 設定 `+5.1 pp`、コスト `-49%`） | 実装指示ゼロ；`ERR_HOW_LEAK` で `by/via` 手段句を遮断 |
| [**SWE-Skills-Bench**](https://arxiv.org/abs/2603.15401) *(2026.10)* | 公開 SWE スキルの 92/98 が無効果；固定テンプレートパスが最大 `-22.8 pp` の悪影響 | 仮定パス廃止；`--repo` で実在パスを厳密検証 |
| [**SpecBench**](https://arxiv.org/abs/2605.21384) *(Weco AI, 2026.09)* | コード規模10倍ごとに報酬ハッキング差が `+27 pp` 拡大（機能孤立 `65 pp`・ハッシュ暗記 `97 pp`） | 複数機能複合負荷 + 実行時動的シード生成オラクルを必須化 |
| [**The Verification Horizon**](https://arxiv.org/abs/2606.26300) *(Qwen, 2026.06)* | 指示-テスト整合と改ざんロックで不正通過率を `28.57% → 0.56%` に抑制 | `Outcome ↔ Verification` 1対1対応 + `git diff --exit-code` |
| [**Meerkat**](https://arxiv.org/abs/2604.11806) *(UPenn, 2026.04)* | 先端モデルによる `"PASS"` 偽装出力、git 履歴採掘、`/tests` 盗み見を実証 | `ERR_FRAGILE_STDOUT_GREP` + 外部プロセス数値検証 |
| [**SkillsBench**](https://arxiv.org/abs/2602.12670) *(2026.06)* | 簡潔なスキル（`+19.0~21.5 pp`）が網羅的文書（`+0.7 pp`）を圧倒 | 63行の `SKILL.md` + `<=20s` 上限と `COLD` フォールバック |
| [**SkillLens**](https://arxiv.org/abs/2605.23899) *(NeurIPS 2026)* | 文章の流暢さは実効性と逆相関；**失敗メカニズム・具体策・ブラックリスト**のみ有効 | 失敗モード表 + 決定論的高リスクブラックリスト |
| [**SkillOpt**](https://arxiv.org/abs/2605.23904) *(NeurIPS 2026 Spotlight)* | 検証ゲート付き最適スキルは 52/52 条件で `300–2,000` トークンに収束 | 約 1.1K トークン設計 + 出力前必須検証ゲート |
| [**Meta-Harness**](https://arxiv.org/abs/2603.28052) *(Stanford & MIT, 2026.03)* | 初回スナップショットが探索ターンを削減；生ログが要約を大きく上回る（`50.0%` vs `34.9%`） | 単一コマンド `repo_probe.sh` で環境・入口・CI を一括抽出 |

---

## ライセンス

[MIT License](../LICENSE) の下で公開されています。詳細な出力例は [英語版 README](../README.md#what-goal-set-up-produces) または [`references/worked-examples.md`](../skills/goal-set-up/references/worked-examples.md) をご覧ください。
