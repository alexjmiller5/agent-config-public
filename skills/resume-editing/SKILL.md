---
name: resume-editing
description: Use when editing a resume or CV, rewriting experience bullets, adding technical skills, or improving the line lengths and page fit of an existing LaTeX, Word or PDF resume. Does not cover resuming an agent session or writing a cover letter.
---

# Resume Editing

Edit the user's existing source and preserve its visual style. Use the format's document/PDF skill, if available, for production mechanics. A job description is needed for tailoring, not for a clearly specified addition.

## Content contract

Read the existing employer bullets and current feedback before drafting. Maintain a compact checklist of requested additions, removals, wording and layout constraints; later feedback replaces earlier wording choices.

Write each bullet as **distinct action verb + concrete technical work + supported outcome**. Inspect the other bullets under that employer to avoid repeated opening verbs. Keep the candidate's ownership, dates, scope and delivery status accurate. A capability enabled is a valid impact when no measured improvement is known. Add no metrics, adoption, production rollout or leadership that the evidence does not establish.

Bold selected technical keywords, following the existing emphasis style, rather than entire clauses. Prefer concrete skills and activities the candidate actually practices; retain the user's explicit terminology when they name a skills list. Personal agent workflows do not establish employer experience.

Make authorized edits directly. Ask only for missing facts that materially affect a claim or for a decision outside the authorized scope. Editing does not authorize submitting applications, sending messages or publishing profiles.

## Fit the actual page

Build and render before judging line lengths. A character count cannot predict wrapping across proportional fonts and bold spans.

For each targeted employer bullet, inspect its line count and final line's occupied width relative to the usable text width after the bullet indent. When line fill is requested, use PDF text coordinates when available: final-line right edge = x + width; compare it with the actual right text margin. Otherwise inspect a readable rendering. Reword and rebuild, then compare before and after. Treat a user-specified minimum fill as a lower bound, not a target to maximize. Once it is met, prioritize concise, natural, specific wording over extra line coverage. Prefer a concise one-line bullet to a padded second line. Add meaningful supported detail, or compress to remove an orphan; filler and invented impact do not earn space.

Preserve the intended page count, readable type and existing margins. Try wording first, then modest spacing adjustments. Recheck the whole document after changing shared layout settings; confirm the final bullet has not spilled, clipped or disappeared.

## Verify and deliver

Require a successful build, an independently opened PDF, expected text and page count, and a visual check of every page. A `%PDF` header, file size or timestamp-based “up to date” result is insufficient. On macOS, PDFKit can load, extract and render when other PDF tools are unavailable. For invalid output skipped by LaTeX's cache, force regeneration through the existing build tool, then rerun validation.

Deliver the updated editable source and PDF in their established home, with a preview and concise verification. Preserve original private material and keep personal resume content out of source control, skill examples and test fixtures. Capture reusable editing guidance in the skill, not career facts or machine paths.

Credits: SkillMedev/skills@resume-writer (evidence-based accomplishment bullets); davi-web/claude-code-skills@latex-resume-formatter (preserve editable structure and rendered-line review); OpenAI pdf skill (render-and-verify workflow). Ideas adapted in original wording; no third-party text or scripts copied.
