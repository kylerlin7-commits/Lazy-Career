# Lazy-Career · Cybernetic Offer OS

> **Build sharp, evidence-backed career weapons to land high-leverage Tech, AI, and Cross-Border Finance offers — with zero fluff.**

`Lazy-Career` is a modular Agent Skills suite designed for experienced candidates (AI / Product / Engineering / Cross-Border Finance / Strategy) transitioning into high-growth roles and **Next-Winner** AI startups. Instead of generating generic HR-friendly prose, every skill enforces a strict **Evidence → Positioning → High-Density Bilingual Presentation → Pressure Verification → Risk-Adjusted Offer EV** loop.

---

## Architecture (5-Stage Cybernetic Career Loop)

```mermaid
flowchart LR
    A["1. career-radar<br/>JD透视 & Next-Winner尽调"] --> B["2. fact-vault<br/>战绩事实库 & 指标归因"]
    B --> C["3. bilingual-resume-craft<br/>中英双语一页精排简历"]
    C --> D["4. hiring-manager-grill<br/>5层压力追问 & Founder反问"]
    D --> E["5. offer-ev-model<br/>期权EV建模 & 谈薪博弈"]
    E -.->|复盘反馈闭环| B
```

---

## Skills Included

| Skill | Focus | Core Output |
| :--- | :--- | :--- |
| **`career-radar`** | JD reverse-engineering & AI startup due diligence | Real 90-day hiring pain points, red-flag radar, Bull/Bear memo, and 3-tier positioning verdict |
| **`fact-vault`** | Raw career achievement extraction & audit | Interview-defensible Claim-Metric Ledger (`Constraint → Decision → Mechanism → Attributable Metric`) |
| **`bilingual-resume-craft`** | High-density CN + EN 1-page executive/tech-finance resume forge | Strict 1-page CN (optional top-right portrait) + 1-page EN (zero-photo serif) HTML/PDF & LaTeX resumes |
| **`hiring-manager-grill`** | Ruthless mock interview & Founder Coffee Chat simulator | 5-layer ownership/mechanism/failure/attribution interrogation + 90-second spoken answer scripts |
| **`offer-ev-model`** | Comp & equity decision engine | Cash vs. Equity risk-adjusted EV table (Big Tech vs. Early AI Startup), runway audit & negotiation scripts |

---

## Highlight: The Bilingual 1-Page High-Density Standard (`bilingual-resume-craft`)

Built specifically for top-tier Big Tech, AI startups, and global finance/strategy roles:

- **Paired CN + EN Dual Delivery**:
  - **Chinese Edition (1 A4 page)**: Clean centered header + single-line contact bar + optional subtle top-right portrait; deep navy section rules (`#0F294A`); **`4–8字粗体模块名：`** bullet anchors + bolded key metrics (`-8.85%`, `20万条`, `3周缩短至3天`, `60%–65%`).
  - **English Edition (1 A4 page)**: Global zero-photo serif layout (`Georgia` / `Times New Roman`); crisp navy headers; **`2–3 word bold topic`** lead-ins (no colon) + active-verb outcomes + bolded metrics.
- **Zero-Dependency Local PDF Compilation**: Includes a pure-Python + headless Chrome renderer (`scripts/compile_resume.py`) with automated single-page overflow detection — no heavy LaTeX environment required (Overleaf `.tex` templates also supported).
- **Strict Anti-Hallucination Guardrail**: Never fabricates employers, dates, revenue, or credentials; every quantified bullet must survive Layer-4 metric attribution interrogation.

---

## Quick Install

### Antigravity / Claude Code / Codex / Cursor (Global Skills)

```bash
git clone https://github.com/kylerlin7-commits/Lazy-Career.git
bash Lazy-Career/scripts/install.sh
```

Or copy any individual skill folder under `skills/<skill-name>/` into:
- **Antigravity**: `~/.gemini/config/skills/` (global) or `.agents/skills/` (workspace)
- **Claude Code / Cursor / Codex**: `~/.claude/skills/` or `~/.agents/skills/`

---

## License

MIT
