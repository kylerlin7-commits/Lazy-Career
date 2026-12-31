# Bilingual 1-Page Executive/Tech-Finance Layout Specification

This specification codifies the high-density visual geometry for `bilingual-resume-craft`.

## 1. Page Geometry (A4)

- **Page size**: A4 (`210mm × 297mm`)
- **Margins**: Top `10mm`, Bottom `10mm`, Left `13mm`, Right `13mm`
- **Column layout**: Single column only (100% ATS-linear reading order; zero multi-column traps)
- **Target vertical fill**: `90% – 96%` of 1 page

## 2. Typography Scale

| Element | Chinese Edition | English Edition | Color |
| :--- | :--- | :--- | :--- |
| **Candidate Name** | `17.5pt` Bold (`Songti SC` / `Noto Serif SC` / `PingFang SC`) | `17.5pt` Bold (`Georgia` / `Times New Roman`) | `#111827` |
| **Contact Line** | `8.8pt` Regular, pipe-separated (`\|`) | `8.8pt` Regular, pipe-separated (`\|`) | `#374151` |
| **Section Heading** | `10.8pt` Bold + `1px` bottom rule | `10.8pt` Bold + `1px` bottom rule | `#0F294A` |
| **Org / Role Line** | `9.5pt` Bold (Org + Role in `#0F294A`; City in `#1F2937`; Right-aligned bold Dates) | `9.5pt` Bold (Org in `#0F294A`; Role & City `#1F2937`; Right-aligned bold Dates) | `#0F294A` / `#1F2937` |
| **Bullet Body** | `8.7pt – 9.1pt`, line-height `1.38` | `8.6pt – 9.0pt`, line-height `1.32` | `#1F2937` |
| **Metric Highlights** | Inline `<strong>` on key numbers only | Inline `<strong>` on key numbers only | `#111827` |

## 3. Header Structure

- **Chinese Edition**:
  - Centered Name + single-line contact info (`Email: ... | LinkedIn: ... | WeChat: ... | Phone: ...`).
  - If a professional portrait is supplied, position it top-right (`24mm × 30mm`, subtle `2px` radius, clean top alignment with the name block) so it creates zero wasted vertical gap.
- **English Edition**:
  - Strictly **no photo**. Centered Name + single-line contact bar.

## 4. Section Order (Default for Experienced & Early-Mid Career)

1. **教育背景 / Education** (Top when prestigious degrees or recent transition add immediate signal; move below Experience if 8+ years senior technical track without degree pivot)
2. **工作经历 / Experience** (Reverse chronological; bold Org | Role | Location on left, Dates on right)
3. **项目经历或技能补充 / Selected Projects & Skills** (Include only if space permits and adds distinct verified keywords not already proven inside Experience)

## 5. Pre-Delivery Visual QA Checklist

- [ ] Page count is **strictly 1 page** per language (check PDF page count programmatically).
- [ ] No bullet ends with a short orphan line (<35% width).
- [ ] Every Chinese bullet opens with a consistent `4–8字粗体短标题：`; every English bullet opens with a consistent `2–4 word bold lead-in` (no colon).
- [ ] Dates follow one strict format (`2024年12月 – 2025年12月` in CN; `Dec. 2024 – Dec. 2025` in EN).
- [ ] Contact links and text are fully copy-selectable in PDF (no rasterized text).
