---
name: bilingual-resume-craft
description: Craft high-density, ATS-selectable, strictly single-page Chinese and English resumes (paired CN + EN) tailored to top Big Tech, AI startups, and cross-border finance/strategy roles, with automated HTML-to-PDF compilation and page-fill QA.
---

# Bilingual Resume Craft

Generate publication-grade, interview-defensible **1-page Chinese + 1-page English** resumes modeled on the high-density executive/tech-finance editorial standard.

## Core Design Contract (Non-Negotiable)

Read `references/layout-and-density-spec.md` before producing any final layout.

1. **Strict Single-Page Discipline (per language)**:
   - Chinese resume = **1 A4 page** (target vertical fill: **90%–96%**).
   - English resume = **1 A4 page** (target vertical fill: **90%–96%**).
   - Never shrink body font below legible limits (`9.2pt` CN / `9.0pt` EN) to cram unedited bloat; fix overflow by tightening phrasing and pruning low-signal roles.
2. **Dual-Edition Cultural & Visual Norms**:
   - **Header**: Centered full name + single-line contact row (`Email | LinkedIn | WeChat | Phone`).
   - **Portrait Rule**: Optional crisp headshot placed top-right **only on the Chinese edition** (only if supplied and requested). **Never put a headshot on the English edition** (global Wall Street / Silicon Valley ATS norm).
   - **Color Grammar**: Deep executive navy (`#0F294A`) for section titles, thin full-width horizontal rules, and company/school bold headers; crisp near-black (`#111827`) for body copy; **zero** distracting sidebar columns, skill-progress bars, or icons.
3. **High-Density Bullet Syntax**:
   - **Chinese bullets**: Start with **`4–8字粗体核心模块名：`** followed immediately by `业务背景/规模 + 具体动作与机制 + 粗体量化结果` (e.g., `**模型能力定义与评测体系**：为……协同算法团队推动模型迭代，核心指标由 **-8.85%** 提升至持平。`).
   - **English bullets**: Start with **`2–4 word bold topic`** followed by a space (NO colon), crisp past-tense active verb, mechanism, and **bolded key metrics** (e.g., `**Data Navigator** Initiated and launched an AI assistant... cutting lookup time by **60%–65%**.`).
   - **Inline Bold Highlighting**: Bold only high-leverage numbers and concrete result anchors (at most 1–2 bold metric phrases per bullet) so recruiters can scan a 6-second visual heatmap.
4. **Anti-Orphan & Visual Balance Rule**:
   - Every wrapped bullet's final line must occupy **at least 35% of the line width**. Rewrite, tighten, or enrich with real mechanism to eliminate dangling 2–4 word tails.
   - Remove redundant Chinese/number spacing inconsistently or keep clean uniform spacing (follow user's chosen style consistently across the entire page).
5. **Strict Truthfulness & Interview Defensibility**:
   - Extract an internal working ledger first (employer, title, dates, scope, mechanism, verified metrics).
   - Never fabricate employers, dates, revenue, named clients, awards, or tools not plausibly used. Every bullet must withstand 5-layer follow-up interrogation (`hiring-manager-grill`).

## Execution Workflow

1. **Ingest & Audit**: Parse existing resume(s), work logs, and target JD(s). Identify the single sharpest positioning thesis for the target role (e.g., *Hong Kong Cross-Border Finance → AI Startup Strategy/IR & Commercialization*).
2. **Evidence Ranking**: Rank all roles and projects by direct relevance to the target JD's 90-day KPIs. Allocate vertical space proportionally (most recent / highest-signal roles get 3–5 bullets; earlier internships get 1–3 crisp bullets).
3. **Draft Paired CN + EN Copy**:
   - Write CN and EN **natively** (never literal word-for-word machine translation).
   - Verify that both editions tell the exact same verified story while matching local recruiter vocabulary (e.g., CN: `从 0 到 1 搭建`, `端到端交付`, `后训练迭代`; EN: `Built from zero to one`, `End-to-end delivery`, `Post-training iteration`).
4. **Silent Director QA**:
   - Check every bullet for generic fluff (`负责……`, `协助……`, `Responsible for`, `Helped with` without mechanism) and replace with concrete ownership + mechanism.
   - Check for metric overload or unattributed claims.
5. **Compile & Visually Verify**:
   - Populate structured JSON or HTML using `scripts/compile_resume.py` (uses local Chrome headless for zero-dependency crisp ATS-selectable PDF output) OR export Overleaf-ready `.tex` when LaTeX source is requested.
   - Visually inspect rendered page images (`read_file` on rendered PNG/PDF) to verify **exact 1-page count**, clean margins, balanced whitespace, and zero orphan lines before handing to the user.

## Deliverables

- `resume_cn.pdf` and/or `resume_en.pdf` (1-page ATS-selectable PDFs)
- Editable source (`resume_data.json` / `.html` or `.tex`)
- A brief 3–5 bullet summary of targeting choices and any conservative assumptions (no verbose changelog unless asked)
