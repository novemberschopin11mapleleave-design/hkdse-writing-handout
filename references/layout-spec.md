# Layout spec

## Page

- A4 portrait, 210 × 297 mm.
- Margins: 16 mm top/bottom, 17 mm left/right.
- Background: white. Text: #111111.
- No cover, no table of contents, no running header, no footer, no page numbers.

## Type

- Chinese: DengXian / Microsoft YaHei.
- English: Georgia / Times New Roman.
- Body: 9.8 pt, line-height 1.62.
- H1: 17.5 pt, bold.
- H2: 13.2 pt, bold.
- H3: 10.8 pt, bold.
- Translation: 9.2 pt, indented 4 mm, colour #333333.
- Vocabulary term: Georgia 11.2 pt bold.
- Pattern heading: 10.8 pt; formula 10 pt.

## Highlighter palette

Use at most three:

- Yellow `#ffe97a`: main headings (H1) and the main section title.
- Green `#bfe9d8`: subheadings, pattern headings, formula labels.
- Pink `#ffc9d8`: only for a key warning, a banned phrase, or an ellipsis slot that must stand out.

Highlighter is a lower-half gradient, not a solid block:

```css
mark.y { background: linear-gradient(transparent 48%, #ffe97a 48%); }
mark.g { background: linear-gradient(transparent 48%, #bfe9d8 48%); }
mark.p { background: linear-gradient(transparent 48%, #ffc9d8 48%); }
```

## Rules and spacing

- One thin black rule (`1px solid #222`) between vocabulary/pattern items.
- No cards, shadows, rounded corners, icons or coloured backgrounds.
- Paragraph spacing: 2.2 mm.
- List indent: 5 mm.
- Item break rule: `break-inside: avoid; page-break-inside: avoid;`.
- Keep each sample paragraph and its translation in one `.keep` block.
- Remove forced page breaks that create pages with fewer than about 500 characters.
- Major sections may start a new page, but only when the previous page is reasonably full.

## Structure

- First content is `题目`, then the English prompt, then `译：`.
- Section headings are black bold text with a yellow highlighter.
- Vocabulary item: number, term, part-of-speech tag, English definition, Chinese meaning, example, translation, optional usage/ellipsis note.
- Pattern item: number and name, formula, "省略号填什么", "语法", example, translation.
- No extra "how to use", "copyright", "about this handout" or "AI generated" blocks.
