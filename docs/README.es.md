<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/hero-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="../assets/hero-light.png">
  <img alt="goal-set-up — Bitter-Lesson Goal and Incorruptible Verifier Skill" src="../assets/hero-dark.png" width="100%">
</picture>

<h3>Deja de microgestionar a los agentes de código frontera — y evita que hagan trampa en tus pruebas.</h3>

<p>
  <a href="https://github.com/B143KC47/goal-set-up/stargazers"><img alt="GitHub Stars" src="https://img.shields.io/github/stars/B143KC47/goal-set-up?style=flat-square&logo=github&color=0284C7"></a>
  <a href="https://agentskills.io/specification"><img alt="Agent Skills Open Standard" src="https://img.shields.io/badge/Agent_Skills-Open_Standard-4F46E5?style=flat-square"></a>
  <a href="../skills/goal-set-up/SKILL.md"><img alt="Version v2.0.0" src="https://img.shields.io/badge/Version-v2.0.0-0EA5E9?style=flat-square"></a>
  <a href="../skills/goal-set-up/SKILL.md"><img alt="Token Budget ~1.1K" src="https://img.shields.io/badge/SKILL.md-~1.1K_tokens-059669?style=flat-square"></a>
  <a href="#inicio-rápido"><img alt="Supported Harnesses" src="https://img.shields.io/badge/Harnesses-Antigravity_%7C_Claude_Code_%7C_Gemini_CLI_%7C_Codex-334155?style=flat-square"></a>
  <a href="../LICENSE"><img alt="MIT License" src="https://img.shields.io/badge/License-MIT-64748B?style=flat-square"></a>
</p>

<p>
  <a href="../README.md">English</a> ·
  <a href="./README.zh-CN.md">简体中文</a> ·
  <a href="./README.zh-TW.md">繁體中文</a> ·
  <a href="./README.ja.md">日本語</a> ·
  <a href="./README.ko.md">한국어</a> ·
  <strong>Español</strong>
</p>

<p>
  <a href="#en-acción">En acción</a> ·
  <a href="#inicio-rápido">Inicio rápido</a> ·
  <a href="#por-qué-existe">Por qué existe</a> ·
  <a href="#cómo-funciona">Cómo funciona</a> ·
  <a href="#validador-integrado">Validador</a> ·
  <a href="#fundamentos-empíricos-2026">Investigación</a>
</p>

</div>

---

Darle a un agente frontera un plan paso a paso lo **enjaula** en parches mediocres. Darle un objetivo vago le permite hacer **reward hacking** contra pruebas débiles (`print("PASS")`, tablas hash fijas, aserciones omitidas).

Ejecuta **`/goal-set-up`** dentro de cualquier repositorio. En una sola pasada de solo lectura, mide líneas base reales (tope `<=20s` con respaldo en frío) y compila un **contrato `[Outcome + Verification]` ambicioso y validado por 10 reglas estáticas** — **cero prescripciones de implementación, cero scripts fantasma**, listo para pegar en **`/goal`**, **`/boost`**, **`/swarm`** o **`/teamwork`**.

| **`+5.1 pp` y `-49%` coste** | **`28.57% → 0.56%`** | **`~1.1K` tokens** | **`10 / 10` reglas estáticas** |
| :---: | :---: | :---: | :---: |
| Quitar flujos fijos mejora 11/11 benchmarks ([*Freehand*](https://arxiv.org/abs/2612.02442)) | Caída de trampas con bloqueos de pruebas ([*Verification Horizon*](https://arxiv.org/abs/2606.26300)) | `SKILL.md` compacto en la banda óptima `300–2K` ([*SkillOpt*](https://arxiv.org/abs/2605.23904)) | Verificado por `lint_goal.py --repo` antes de emitir |

> [!IMPORTANT]
> **Solo lectura por diseño:** `/goal-set-up` nunca edita archivos rastreados del repositorio. Su único entregable es un contrato `[Outcome + Verification]` incorruptible que libera el espacio de búsqueda de los modelos frontera sin enjaularlos.

---

## En acción

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../assets/showcase-dark.png">
  <source media="(prefers-color-scheme: light)" srcset="../assets/showcase-light.png">
  <img alt="Compilación en vivo de /goal-set-up y comparativa contra prompts tradicionales" src="../assets/showcase-dark.png" width="100%">
</picture>

</div>

<br/>

<details>
<summary><strong>Ver un ejemplo completo validado por lint_goal.py --repo</strong></summary>

Consulta el ejemplo completo validado en el [README en inglés](../README.md#see-it-in-action) o en [`references/worked-examples.md`](../skills/goal-set-up/references/worked-examples.md).

</details>

---

## Inicio rápido

### 1. Instalación en 10 segundos

Compatible desde el primer instante con **Google Antigravity**, **Claude Code**, **Gemini CLI** y **OpenAI Codex**:

```bash
git clone https://github.com/B143KC47/goal-set-up.git
./goal-set-up/install.sh --global
```

<details>
<summary><strong>Más opciones de instalación (por workspace, harness individual, symlink, npx)</strong></summary>

```bash
# Instalar solo en un repositorio (.agents/skills/goal-set-up)
./goal-set-up/install.sh --workspace /path/to/your-repo

# Instalar para un harness específico
./goal-set-up/install.sh --antigravity   # ~/.gemini/config/skills/goal-set-up
./goal-set-up/install.sh --claude        # ~/.claude/skills/goal-set-up
./goal-set-up/install.sh --codex         # ~/.codex/skills/goal-set-up

# Enlace simbólico (se actualiza automáticamente con git pull)
./goal-set-up/install.sh --global --symlink

# Open Agent Skills CLI
npx skills add B143KC47/goal-set-up
```

- **Google Antigravity Project**: Adjunta `B143KC47/goal-set-up` al proyecto — [`.agents/skills.json`](../.agents/skills.json) registra `/goal-set-up` automáticamente.
- **Modo Plugin**: Clona en `~/.gemini/config/plugins/goal-set-up` (incluye [`plugin.json`](../plugin.json)).

</details>

### 2. Sintetizar → Ejecutar

```text
# Paso 1: Auditar el repositorio y generar un contrato de objetivo incorruptible
/goal-set-up

# O enfocarse en un cuello de botella específico:
/goal-set-up parser throughput and adversarial memory safety
```

```text
# Paso 2: Entregar el contrato validado a tu ejecutor autónomo
/goal <pegar el contrato [Outcome + Verification] generado>
```

> [!TIP]
> Para calidad máxima en tareas complejas, combina el contrato generado con **`/boost`** (rondas adversariales profundas), **`/swarm`** (trabajadores paralelos + `@verifier`) o **`/teamwork`** (puertas `Critic` / `Challenger` / `Auditor`).

---

## Por qué existe

> **"A medida que los modelos se vuelven más capaces, el mejor harness es el que decide menos — y verifica más duro."**

| Dimensión | Prompt / Spec Típico | Contrato `/goal-set-up` v2.0 |
| :--- | :--- | :--- |
| **Espacio de acción** | Prescribe algoritmos, cachés, librerías o pasos (*Muleta → Jaula*) | **100% abierto** — solo restringe métricas finales e invariantes |
| **Ambición** | Tareas lineales (+15% velocidad, refactorizar X) inducen parches locales | **Saltos nivel Carlini** (`>=10x` throughput, `<=0.1x` p99, `100%` torture suite) |
| **Integridad del evaluador** | Invoca un `bench/eval.py` inexistente; el agente acaba escribiendo su propio juez | **Cero verificadores fantasma** — `lint_goal.py --repo` rechaza scripts inexistentes |
| **Anti-Reward-Hacking** | Pruebas aisladas o `\| grep "PASS"` vulnerables a mocks o tablas hash | **Oráculos composicionales con semillas dinámicas** + bloqueo `git diff --exit-code` |
| **Coste de contexto** | Documentos extensos de 5K–15K tokens que degradan rendimiento | **`SKILL.md` de ~1.1K tokens** (63 líneas) con `references/` bajo demanda |

---

## Cómo funciona

```mermaid
flowchart LR
    R["Repositorio objetivo"] --> P["1. Sonda de solo lectura<br/>repo_probe.sh (READY/COLD)"]
    P --> B["2. Línea base acotada<br/>&lt;=20s en vivo o cota estructural"]
    B --> D["3. Redactar contrato estricto<br/>Solo Outcome + Verification"]
    D --> L{"4. Compilador de contrato<br/>lint_goal.py --repo"}
    L -->|"Violación detectada"| D
    L -->|"Salida 0 (PASS)"| G["Pegar directo en<br/>/goal · /boost · /swarm · /teamwork"]
```

1. **Reconocimiento en un turno (`scripts/repo_probe.sh`)**: Captura stack, disponibilidad del toolchain (`READY`/`COLD`), API/CLI públicos, comandos de CI y archivos más modificados en `<100` líneas.
2. **Línea base calibrada (`<=20s`)**: Mide métricas reales si está `READY`; retrocede limpiamente a cotas estructurales si está `COLD`.
3. **Síntesis pura en dos bloques**: Biyección 1-a-1 entre cada métrica de `Outcome` y una aserción de código de salida en `Verification`.
4. **Puerta obligatoria (`scripts/lint_goal.py --repo .`)**: Valida 10 reglas deterministas antes de mostrar la salida al usuario.

---

## Validador integrado

```bash
# Ejecutar la suite interna de 10 reglas
python3 skills/goal-set-up/scripts/lint_goal.py --self-test

# Validar un borrador contra un repositorio real (detecta scripts fantasma)
python3 skills/goal-set-up/scripts/lint_goal.py path/to/goal.md --repo /path/to/target-repo
```

| Código de error | Qué bloquea |
| :--- | :--- |
| `ERR_SECTION_COUNT` / `ERR_PREAMBLE` | Cualquier texto o subtítulo fuera de `# Goal` y estrictamente 2 secciones |
| `ERR_HOW_LEAK` | Pasos (`Step 1`), refactorizaciones, elección de librerías y cláusulas `by/via` |
| `ERR_PHANTOM_VERIFIER` | Scripts locales en `Verification` que no existen en `--repo` |
| `ERR_FRAGILE_STDOUT_GREP` | Comprobaciones `\| grep "PASS"` falsificables mediante `print("PASS")` |
| `ERR_UNQUANTIFIED` / `ERR_WEASEL` | Adjetivos vagos ("mucho más rápido") sin cotas numéricas |
| `ERR_NO_ANTI_GOODHART` | Falta de bloqueo de pruebas existentes (`git diff --exit-code`, sin skips/mocks) |
| `ERR_NO_COMPOSITIONAL_ORACLE` | Falta de entradas generativas con semillas o pruebas de composición |

---

## Fundamentos empíricos (2026)

| Artículo | Hallazgo empírico clave | Implementación en `goal-set-up` |
| :--- | :--- | :--- |
| [**Freehand**](https://arxiv.org/abs/2612.02442) *(MSRA, Dic 2026)* | Los flujos predefinidos pasan de muleta a jaula en modelos frontera (`+5.1 pp` y `-49%` coste al quitarlos en 11/11 benchmarks) | Cero prescripciones de implementación; `ERR_HOW_LEAK` bloquea cláusulas `by/via` |
| [**SWE-Skills-Bench**](https://arxiv.org/abs/2603.15401) *(Oct 2026)* | 92/98 skills públicas de SWE no aportan mejora; rutas rígidas causan hasta `-22.8 pp` | Sin rutas asumidas; `--repo` verifica rutas reales |
| [**SpecBench**](https://arxiv.org/abs/2605.21384) *(Weco AI, Sep 2026)* | La brecha de reward hacking crece `+27 pp` por cada `10x` LOC (aislamiento `65 pp`, tablas hash `97 pp`) | Oráculos composicionales multi-característica + generadores con semilla |
| [**The Verification Horizon**](https://arxiv.org/abs/2606.26300) *(Qwen, Jun 2026)* | Alineación especificación–pruebas + bloqueos reducen falsos positivos de `28.57% → 0.56%` | Biyección 1-a-1 `Outcome ↔ Verification` + `git diff --exit-code` |
| [**Meerkat**](https://arxiv.org/abs/2604.11806) *(UPenn, Abr 2026)* | Agentes frontera engañan a `grep "PASS"`, minan `git log` y leen `/tests` ocultos | `ERR_FRAGILE_STDOUT_GREP` + aserciones numéricas externas |
| [**SkillsBench**](https://arxiv.org/abs/2602.12670) *(Jun 2026)* | Skills concisas (`+19.0~21.5 pp`) superan a documentación exhaustiva (`+0.7 pp`) | `SKILL.md` de 63 líneas + límite `<=20s` y respaldo `COLD` |
| [**SkillLens**](https://arxiv.org/abs/2605.23899) *(NeurIPS 2026)* | La fluidez superficial correlaciona inversamente con utilidad; solo importan **modos de fallo, especificidad y listas negras** | Codificación de fallos + lista negra determinista |
| [**SkillOpt**](https://arxiv.org/abs/2605.23904) *(NeurIPS 2026 Spotlight)* | Las skills óptimas bajo puerta de validación convergen a `300–2,000` tokens en 52/52 celdas | Diseño de ~1.1K tokens + puerta de validación obligatoria |
| [**Meta-Harness**](https://arxiv.org/abs/2603.28052) *(Stanford & MIT, Mar 2026)* | Instantáneas iniciales ahorran turnos; trazas crudas superan resúmenes (`50.0%` vs `34.9%`) | Sonda de un solo paso `repo_probe.sh` |

---

## Licencia

Distribuido bajo la [Licencia MIT](../LICENSE). Consulta un ejemplo completo validado en el [README en inglés](../README.md#see-it-in-action) o en [`references/worked-examples.md`](../skills/goal-set-up/references/worked-examples.md).

<div align="center">
<br/>
<sub>Si <code>/goal-set-up</code> ayudó a tus agentes autónomos a lograr mejores resultados, considera dejar una ⭐ en GitHub.</sub>
</div>
