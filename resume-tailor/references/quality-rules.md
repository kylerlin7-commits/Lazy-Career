# Resume quality rules

## Content QA

- Match the role's top requirements with evidence, not keyword stuffing.
- Give every bullet one principal claim. Split compound bullets when they hide the outcome.
- Use standard section labels: `工作经历/Experience`, `项目经历/Projects`, `教育经历/Education`, `技能/Skills`.
- Keep dates consistent and reverse chronological.
- Make an inferred percentage a credible range or approximation; never attach it to an unverified company-wide revenue, user, or customer claim.
- For sales resumes, emphasize territory ownership, channel architecture, partner activation, key-account motion, pipeline-to-win process, product mix and revenue/volume outcomes. Preserve the difference between supporting a deal and owning a deal.
- Start each Chinese experience bullet with a bold, 4--8 character label and a full-width colon. Keep labels comparable in visual length; examples: `渠道重构`、`客户经营`、`产品导入`、`新品突破`.

## ATS QA

- Keep contact details in selectable text.
- Use conventional headings, literal role titles, keywords and skills.
- Do not put substantive content in tables, headers/footers, icons, text boxes, or images.
- Avoid multi-column body layouts and decorative glyph-only labels.

## Overleaf compatibility

- Default Chinese output to `article` + `CJKutf8` with `\begin{CJK*}{UTF8}{gbsn}` so a new Overleaf project compiles with its default pdfLaTeX setting.
- Do not use `ctexart`, Fandol, or XeLaTeX-only font commands unless the user explicitly requests XeLaTeX.
- Name the optional headshot `profile_photo.jpg`; guard it with `\IfFileExists` so a missing photo never blocks compilation.

## Visual QA

- Render the final PDF at normal page scale and inspect every bullet wrap.
- A continuation line under one-third of the usable text width is a failure. Rewrite the sentence; do not change the template dimensions to hide it.
- Check no text overflows, section headings are not stranded, dates align, and the page has an intentional bottom margin.
- In Chinese, prefer concise parallel clauses separated by `；`; in English, prefer one focused sentence per bullet.
- Aim for 85--95% meaningful vertical page use. If the lower page is sparse, restore relevant, non-duplicative facts from the source resume rather than inserting generic filler.
- Place the name, contacts, and summary in the header's main left block. Top-align both header minipages with `\vspace{0pt}`; use a 2.6--3.0cm square photo sized to the full text block in an inset right block. Do not waste a separate summary row below an otherwise sparse header.
- Remove ordinary spaces between numeric values and Chinese units/quantifiers, including `10+国家`, `5家`, `30+场`, `3,000+人次`, `50万美元`, `800万美元`, `95\%+`, and `0到1`.
- Enforce exactly one page. Before reducing font size or spilling into a second page, omit redundant education location metadata, combine education and skills, and remove terminal punctuation from achievement bullets.

## Director review

Before delivering a sales resume, review it as the hiring sales director. Confirm that the first half of the page makes territory, customer/channel ownership, sales mechanism, product or solution relevance, and measurable business outcome immediately clear. Reorder or rewrite to foreground verified proof; do not invent quota ownership, deal ownership, contract value, or margin data.
