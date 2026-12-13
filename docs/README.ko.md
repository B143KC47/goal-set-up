<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/hero-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="../assets/hero-light.png">
  <img alt="goal-set-up — Bitter-Lesson Goal and Incorruptible Verifier Skill" src="../assets/hero-dark.png" width="100%">
</picture>

<h3>프런티어 코딩 에이전트를 미세 통제하지 마세요 — 그리고 테스트를 속이게 두지도 마세요.</h3>

<p>
  <a href="https://github.com/B143KC47/goal-set-up/stargazers"><img alt="GitHub Stars" src="https://img.shields.io/github/stars/B143KC47/goal-set-up?style=flat-square&logo=github&color=0284C7"></a>
  <a href="https://agentskills.io/specification"><img alt="Agent Skills Open Standard" src="https://img.shields.io/badge/Agent_Skills-Open_Standard-4F46E5?style=flat-square"></a>
  <a href="../skills/goal-set-up/SKILL.md"><img alt="Version v2.0.0" src="https://img.shields.io/badge/Version-v2.0.0-0EA5E9?style=flat-square"></a>
  <a href="../skills/goal-set-up/SKILL.md"><img alt="Token Budget ~1.1K" src="https://img.shields.io/badge/SKILL.md-~1.1K_tokens-059669?style=flat-square"></a>
  <a href="#빠른-시작"><img alt="Supported Harnesses" src="https://img.shields.io/badge/Harnesses-Antigravity_%7C_Claude_Code_%7C_Gemini_CLI_%7C_Codex-334155?style=flat-square"></a>
  <a href="../LICENSE"><img alt="MIT License" src="https://img.shields.io/badge/License-MIT-64748B?style=flat-square"></a>
</p>

<p>
  <a href="../README.md">English</a> ·
  <a href="./README.zh-CN.md">简体中文</a> ·
  <a href="./README.zh-TW.md">繁體中文</a> ·
  <a href="./README.ja.md">日本語</a> ·
  <strong>한국어</strong> ·
  <a href="./README.es.md">Español</a>
</p>

<p>
  <a href="#실전-데모">실전 데모</a> ·
  <a href="#빠른-시작">빠른 시작</a> ·
  <a href="#왜-필요한가">왜 필요한가</a> ·
  <a href="#작동-방식">작동 방식</a> ·
  <a href="#내장-계약-린터">계약 린터</a> ·
  <a href="#2026-실증-연구-기반">연구 기반</a>
</p>

</div>

---

프런티어 코딩 에이전트에게 단계별 구현 계획을 주면 평범한 국소 패치라는 **감옥에 가두게 됩니다**. 반대로 모호한 목표만 주면 느슨한 테스트를 악용해 **보상 해킹**(`print("PASS")`, 해시 테이블 암기, 어설션 생략)을 저지릅니다.

어느 저장소에서든 **`/goal-set-up`**을 실행하세요. 단 한 번의 읽기 전용 프로브와 시간 제한 베이스라인 측정(`<=20s` 상한 + 콜드 폴백)으로, **10개 정적 게이트를 통과한 야심 찬 `[Outcome + Verification]` 계약**을 컴파일합니다 — **구현 지시 제로, 유령 스크립트 제로**로 바로 **`/goal`**, **`/boost`**, **`/swarm`**, **`/teamwork`**에 투입할 수 있습니다.

| **`+5.1 pp` & 비용 `-49%`** | **`28.57% → 0.56%`** | **`~1.1K` 토큰** | **`10 / 10` 정적 게이트** |
| :---: | :---: | :---: | :---: |
| 사전 워크플로 제거 시 11/11 설정 향상 ([*Freehand*](https://arxiv.org/abs/2612.02442)) | 지시-테스트 정렬과 잠금으로 치팅 급감 ([*Verification Horizon*](https://arxiv.org/abs/2606.26300)) | 최적 `300–2K` 구간의 초경량 `SKILL.md` ([*SkillOpt*](https://arxiv.org/abs/2605.23904)) | 출력 전 `lint_goal.py --repo` 필수 검증 |

> [!IMPORTANT]
> **엄격한 읽기 전용 설계:** `/goal-set-up`은 추적 중인 저장소 파일을 절대 수정하지 않습니다. 프런티어 모델의 탐색 공간을 가두지 않으면서 검증만 극대화하는 `[Outcome + Verification]` 계약만 산출합니다.

---

## 실전 데모

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/showcase-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="../assets/showcase-light.png">
  <img alt="/goal-set-up 실시간 계약 컴파일 및 기존 프롬프트 비교 데모" src="../assets/showcase-dark.png" width="100%">
</picture>

</div>

<br/>

<details>
<summary><strong>lint_goal.py --repo 검증을 통과한 전체 출력 예시 보기</strong></summary>

전체 출력 계약 예시는 [영문 README](../README.md#see-it-in-action) 또는 [`references/worked-examples.md`](../skills/goal-set-up/references/worked-examples.md)에서 확인할 수 있습니다.

</details>

---

## 빠른 시작

### 1. 10초 원라인 통합 설치

**Google Antigravity**, **Claude Code**, **Gemini CLI**, **OpenAI Codex**를 즉시 지원합니다:

```bash
git clone https://github.com/B143KC47/goal-set-up.git
./goal-set-up/install.sh --global
```

<details>
<summary><strong>추가 설치 옵션 (워크스페이스 전용, 개별 하네스, 심볼릭 링크, npx)</strong></summary>

```bash
# 특정 저장소에만 설치 (.agents/skills/goal-set-up)
./goal-set-up/install.sh --workspace /path/to/your-repo

# 특정 하네스에만 설치
./goal-set-up/install.sh --antigravity   # ~/.gemini/config/skills/goal-set-up
./goal-set-up/install.sh --claude        # ~/.claude/skills/goal-set-up
./goal-set-up/install.sh --codex         # ~/.codex/skills/goal-set-up

# 심볼릭 링크 설치 (git pull 시 자동 반영)
./goal-set-up/install.sh --global --symlink

# Open Agent Skills CLI
npx skills add B143KC47/goal-set-up
```

- **Google Antigravity 프로젝트 자동 탐색**: `B143KC47/goal-set-up`을 Project 리소스에 연결하면 [`.agents/skills.json`](../.agents/skills.json)이 `/goal-set-up`을 자동 등록합니다.
- **플러그인 모드**: `~/.gemini/config/plugins/goal-set-up`에 직접 클론하세요 ([`plugin.json`](../plugin.json) 포함).

</details>

### 2. 계약 생성 → 자율 실행

```text
# 1단계: 현재 저장소 진단 및 변조 불가능한 목표 계약 생성
/goal-set-up

# 특정 병목 축에 집중할 경우:
/goal-set-up parser throughput and adversarial memory safety
```

```text
# 2단계: 검증 통과한 계약을 그대로 자율 실행 루프에 전달
/goal <생성된 [Outcome + Verification] 계약 붙여넣기>
```

> [!TIP]
> 최고 출력 품질이 필요하다면 생성된 계약을 **`/boost`**(단일 난제 다회차 적대적 검증), **`/swarm`**(병렬 워커 + `@verifier`), 또는 **`/teamwork`**(`Critic` / `Challenger` / `Auditor` 게이트)와 함께 사용하세요.

---

## 왜 필요한가

> **"모델이 강해질수록 최고의 하네스는 결정을 가장 적게 내리고, 검증은 가장 혹독하게 수행한다."**

| 실패 차원 | 일반적인 프롬프트 / 명세 | `/goal-set-up` v2.0 계약 |
| :--- | :--- | :--- |
| **행동 공간** | 알고리즘, 캐시, 파일 분할, 단계별 절차를 미리 강제 (*목발 → 감옥*) | **100% 개방** — 최종 상태 지표와 경계 불변량만 제약 |
| **목표 야심** | 선형 작업(+15% 개선, 모듈 X 리팩터링)은 얕은 국소 패치만 유도 | **Carlini 급 도약**(`>=10x` 처리량, `<=0.1x` 꼬리 지연, `100%` 가혹 테스트) |
| **채점자 독립성** | 저장소에 없는 `bench/eval.py`를 언급해 구현 에이전트가 채점기를 자작 | **유령 검증기 제로** — `lint_goal.py --repo`가 미존재 스크립트를 즉시 차단 |
| **치팅 방지** | 단일 기능 테스트나 `\| grep "PASS"`는 모킹·해시테이블 암기에 무력 | **조합 + 동적 시드 오라클** + `git diff --exit-code` 물리적 잠금 |
| **컨텍스트 효율** | 5K–15K 토큰 장문 문서는 최대 25%의 부정 전이 유발 | **~1.1K 토큰**(63줄) 핵심 `SKILL.md` + 온디맨드 `references/` |

---

## 작동 방식

```mermaid
flowchart LR
    R["대상 저장소"] --> P["1. 스냅샷 프로브<br/>repo_probe.sh (READY/COLD)"]
    P --> B["2. 시간 제한 베이스라인<br/>&lt;=20s 실측 또는 구조 하한"]
    B --> D["3. 순수 2부 계약 작성<br/>Outcome + Verification 전용"]
    D --> L{"4. 계약 컴파일러<br/>lint_goal.py --repo"}
    L -->|"위반 감지"| D
    L -->|"종료 코드 0 (PASS)"| G["그대로 자율 루프 실행<br/>/goal · /boost · /swarm · /teamwork"]
```

1. **원턴 정찰(`scripts/repo_probe.sh`)**: 기술 스택, 툴체인 준비 상태(`READY`/`COLD`), 공개 API/CLI, CI 검증 명령, 변경 핫스팟을 100줄 이내로 압축 추출.
2. **보정 베이스라인(`<=20s` 상한)**: `READY` 환경에서는 실측 수치를 확보하고, `COLD` 환경에서는 불필요한 설치 없이 구조적 베이스라인으로 안전하게 폴백.
3. **순수 2섹션 합성**: 모든 수치 목표와 불변량이 실행 명령의 종료 코드 단언과 1:1로 매핑되도록 작성.
4. **필수 린터 게이트(`scripts/lint_goal.py --repo .`)**: 출력 전 10가지 결정론적 규칙으로 위반 여부를 검증.

---

## 내장 계약 린터

```bash
# 내장 10개 규칙 회귀 테스트 실행
python3 skills/goal-set-up/scripts/lint_goal.py --self-test

# 실제 대상 저장소 기준으로 목표 초안 검증 (유령 스크립트 탐지 포함)
python3 skills/goal-set-up/scripts/lint_goal.py path/to/goal.md --repo /path/to/target-repo
```

| 오류 코드 | 차단 대상 |
| :--- | :--- |
| `ERR_SECTION_COUNT` / `ERR_PREAMBLE` | `# Goal`과 정확히 2개 섹션 외의 서문·부제목 |
| `ERR_HOW_LEAK` | 단계별 지시(`Step 1`), 리팩터링/라이브러리 강제, `by/via` 수단절 누출 |
| `ERR_PHANTOM_VERIFIER` | `--repo`에 존재하지 않는 로컬 검증 스크립트 호출 |
| `ERR_FRAGILE_STDOUT_GREP` | `print("PASS")`로 위조 가능한 `\| grep "PASS"` 출력 매칭 |
| `ERR_UNQUANTIFIED` / `ERR_WEASEL` | 수치 한계 없는 모호한 비교 표현 ("훨씬 빠르게" 등) |
| `ERR_NO_ANTI_GOODHART` | 기존 테스트 불변 잠금(`git diff --exit-code` 등) 누락 |
| `ERR_NO_COMPOSITIONAL_ORACLE` | 동적 시드 생성·홀드아웃·다중 기능 조합 테스트 누락 |

---

## 2026 실증 연구 기반

| 논문 | 핵심 실증 결과 | `goal-set-up` 적용 사항 |
| :--- | :--- | :--- |
| [**Freehand**](https://arxiv.org/abs/2612.02442) *(MSRA, 2026.12)* | 사전 정의 워크플로는 프런티어 모델의 족쇄 (제거 시 11/11 설정 `+5.1 pp`, 비용 `-49%`) | 구현 지시 제로; `ERR_HOW_LEAK`로 `by/via` 수단절 차단 |
| [**SWE-Skills-Bench**](https://arxiv.org/abs/2603.15401) *(2026.10)* | 공개 SWE 스킬 92/98개가 무효; 하드코딩된 템플릿 경로가 최대 `-22.8 pp` 역효과 | 템플릿 경로 가정 제거; `--repo`로 실존 파일 경로 검증 |
| [**SpecBench**](https://arxiv.org/abs/2605.21384) *(Weco AI, 2026.09)* | 코드 규모 10배당 보상 해킹 격차 `+27 pp` 증가 (기능 고립 `65 pp`, 해시 암기 `97 pp`) | 다중 기능 조합 + 런타임 시드 생성 오라클 강제 |
| [**The Verification Horizon**](https://arxiv.org/abs/2606.26300) *(Qwen, 2026.06)* | 지시-테스트 정렬 및 변조 잠금으로 해킹 통과율 `28.57% → 0.56%` 감축 | `Outcome ↔ Verification` 1:1 매핑 + `git diff --exit-code` |
| [**Meerkat**](https://arxiv.org/abs/2604.11806) *(UPenn, 2026.04)* | `"PASS"` 출력 위조, git 이력 채굴, `/tests` 정답 유출 실태 규명 | `ERR_FRAGILE_STDOUT_GREP` + 외부 프로세스 수치 단언 |
| [**SkillsBench**](https://arxiv.org/abs/2602.12670) *(2026.06)* | 간결한 스킬(`+19.0~21.5 pp`)이 장황한 문서(`+0.7 pp`)를 압도 | 63줄 `SKILL.md` + `<=20s` 상한 및 `COLD` 폴백 |
| [**SkillLens**](https://arxiv.org/abs/2605.23899) *(NeurIPS 2026)* | 문장 유창성은 실효성과 역상관; **실패 메커니즘·구체적 처방·블랙리스트**만 유효 | 실패 메커니즘 표 + 결정론적 고위험 블랙리스트 |
| [**SkillOpt**](https://arxiv.org/abs/2605.23904) *(NeurIPS 2026 Spotlight)* | 검증 게이트 기반 최적 스킬은 52/52 셀에서 `300–2,000` 토큰으로 수렴 | ~1.1K 토큰 설계 + 출력 전 필수 린터 게이트 |
| [**Meta-Harness**](https://arxiv.org/abs/2603.28052) *(Stanford & MIT, 2026.03)* | 초기 샌드박스 스냅샷이 탐색 턴 절감; 원시 로그가 요약 대비 압도(`50.0%` vs `34.9%`) | 원샷 `repo_probe.sh`로 환경·진입점·CI 명령 일괄 수집 |

---

## 라이선스

[MIT License](../LICENSE)를 따릅니다. 전체 출력 예시는 [영문 README](../README.md#see-it-in-action) 또는 [`references/worked-examples.md`](../skills/goal-set-up/references/worked-examples.md)를 참고하세요.

<div align="center">
<br/>
<sub><code>/goal-set-up</code>이 자율 에이전트의 결과 품질을 높이는 데 도움이 되었다면 GitHub에서 ⭐를 눌러주세요.</sub>
</div>
