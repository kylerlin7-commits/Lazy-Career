---
name: resume-tailor
description: Create a Chinese or English, ATS-readable, one-page LaTeX resume from an existing resume plus a target JD or intended role. Use when tailoring a resume, extracting and rewriting career achievements, matching a resume to a role, generating an Overleaf-ready LaTeX resume, or enforcing dense professional single-page resume layout.
---

# Resume Tailor

Create a role-specific resume that stays defensible in interviews while maximizing keyword and outcome relevance. Produce an editable LaTeX source, a PDF when compilation is available, and an Overleaf-ready file set.

## Inputs and defaults

Accept an old resume plus a JD or intended role. Also accept a headshot and portfolio/personal-site links. Treat the JD as the primary targeting signal when both a JD and intended role are supplied.

Use Chinese as the default language and a dense, professional, single-column one-page layout. Use English when requested. Keep the result ATS-readable: real text, conventional headings, no tables for core content, no text rendered as images, and a simple contact header.

Before writing, extract these facts into a working ledger: employer, title, dates, scope, product/domain, actions, tools, explicitly stated outcomes, evidence from portfolio links, and unknowns. Never expose this ledger unless requested.

## Research and claim policy

If research is requested or useful, search the target company and its industry only to identify terminology, current priorities, likely evaluation dimensions, and relevant keywords. Do not present external market data as the candidate's result.

Rewrite and infer impact from the candidate's actual scope. Reasonable directional quantification is permitted when it is plausibly grounded in the described work, but do not invent named customers, confidential metrics, regulated credentials, awards, funding, publication records, employment dates, employers, or technologies the candidate did not plausibly use.

Prefer bounded percentage language such as `效率提升约 15%–25%` or `将交付周期缩短约 20%` when a precise metric is absent. Keep every bullet interview-defensible: it must have a credible explanation of baseline, action, mechanism, and result. When even a directional estimate would be speculative, use a concrete non-numeric outcome instead.

## Workflow

1. Parse the old resume and all supplied links/files. Ask only for missing information that blocks a usable resume (for example, target role, language, or unreadable source content). Do not invent employment history.
2. Decompose the JD into role outcomes, must-have capabilities, domain vocabulary, seniority signals, and ATS keywords. Rank resume evidence against these requirements.
3. Select the strongest experience, projects, skills, and education. Put the most relevant evidence first; compress or omit low-relevance material.
4. Write each experience bullet as **bold short label + scope/context + action + mechanism + outcome**. Keep Chinese labels within 4--8 characters and consistent in length across a role; use a sales label such as `渠道重构` or `客户经营`, not a generic label. Use active verbs and specific nouns. Avoid generic claims such as “responsible for,” “excellent communication,” and unsupported superlatives.
5. Build the LaTeX source from `assets/one-page-resume.tex`. Preserve the template's semantic sections and replace only placeholders/content. Put name, contact details, and the personal summary in the wide left portion of the header; place the optional `profile_photo.jpg` in a larger, inset right header block. Force both header blocks to top-align (use `\vspace{0pt}` at the start of each LaTeX `minipage`) so no blank band appears above the name. Size the photo approximately to the full left header text block. Do not create a separate summary section below the header when this creates unused header whitespace.
6. For Chinese resumes, use the bundled pdfLaTeX-compatible `article` + `CJKutf8` template by default. It must compile in a new Overleaf project without changing the compiler. Use XeLaTeX only when the user explicitly requests it. If a local TeX toolchain is present, create the PDF. Otherwise still deliver a self-contained `.tex` file and explain that it can be uploaded to Overleaf.
7. Run a silent **target-role director review** before finalizing. For sales roles, review as a sales director: check that account ownership, territory, channel design, funnel/decision process, product mix, customer value, revenue or conversion result, and cross-functional ownership are clear; elevate the strongest verified evidence and remove marketing-only phrasing that does not prove sales execution. Do not invent missing facts. Correct the draft from this review before delivery.
8. Perform an ATS and visual QA pass. Read `references/quality-rules.md` before finalizing. For PDF inspection, use the PDF skill's render-and-verify workflow when available.
9. Revise wording—not font size, margins, or line spacing—until the page is balanced and the continuation-line rule passes. Then report the output paths and a compact summary of what was optimized.

## Layout requirements

- Fit a single A4 page unless the user explicitly requests otherwise.
- Target 85--95% meaningful vertical page use for dense Chinese resumes. Prefer adding verified sales scope, commercial mechanism, customer/partner actions, and distinct outcomes over increasing font size or adding filler. Do not leave a large blank lower half when substantiated content is available.
- Preserve the template's type scale, margins, and spacing. Do not shrink typography to force content onto one page.
- Start every Chinese work-experience bullet with a bold 4--8 character summary label followed by `：`; keep labels visually consistent within the resume.
- Remove ordinary spaces between numbers/symbols and their Chinese units or quantifiers: write `10+国家`, `5家ND`, `30+场`, `3,000+人次`, `50万美元`, `95\%+`, and `0到1`, not spaced variants. Preserve spaces only where they improve legibility in dates, English phrases, or contact details.
- For any bullet that wraps, its last (or only continuation) line must visually occupy at least one-third of the text measure. Rewrite, shorten, expand with meaningful context, or split the bullet to remove short orphan tails. Never solve this by adding filler.
- Keep every job heading and at least one following bullet together; avoid widows/orphans around section headings.
- Use a clear hierarchy: contact header, summary, experience, selected projects, education, skills. Omit empty sections.
- Use the supplied photo only if it is professional and the user requests it. Crop it square; default to a visually balanced 2.6--3.0cm header photo inset from the right edge, not a small image pinned to the outermost corner.
- For a strict single-page resume, compact low-value metadata first: omit a redundant education city, combine education and skills into one compact lower section, and remove trailing punctuation after achievement bullets. Do not move any meaningful content to a second page.

## Deliverables

Return:

1. `resume.tex`, ready for Overleaf;
2. `resume.pdf` if compiled successfully;
3. `profile_photo.jpg` when one is used;
4. a short note naming the target role/language and any intentionally conservative assumptions.

Do not show a change log unless asked. Do not claim an actual Overleaf link has been created unless a link was created through an available integration.
