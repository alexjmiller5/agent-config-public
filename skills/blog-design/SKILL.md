---
name: blog-design
description: Use when designing, building, or reviewing a blog, guides or article index, editorial archive, shared article template, article preview, or on-page contents navigation for long-form web articles.
---

# Blog Design

Inspect the existing routes, content schema, renderer, and design system first. Preserve published URLs and heading links. Use references for reading order, navigation, and editorial hierarchy. Draw visual choices and assets from the site's own brand and subject matter.

## Archive

- Give curated featured pieces a distinct area with a title, concise summary, and meaningful imagery where available. Keep a clearly labeled path to every published article, including older and featured pieces. Use stable newest-first ordering by default. Add pagination, search, or topic filters when readers need them to navigate the archive.
- Drive all public discovery from the same published collection. Drafts stay in the editorial preview surface.

## Article and preview

- Use one article shell, content renderer, and component styles for preview and the published page. Feed preview the draft data and keep editor controls outside the article shell.
- Provide editorial fields for byline (author reference) and optional cover image with alt text, plus caption or credit where relevant. In the reader view, format the date from the canonical publish timestamp, estimate reading time from the body text, and build contents from the rendered headings. Show a pending date or omit it for an unpublished draft without a publish timestamp.
- Use one title, a short deck when useful, compact metadata, the optional cover, and a readable prose column with a clear heading hierarchy. Let long titles and metadata wrap naturally. Keep wide code and tables within their own scrollable regions.

## On this page

For articles with enough sections to benefit from navigation, render a labeled contents list of real fragment links. Generate links and unique heading IDs together and retain published IDs when headings change. On wide layouts, keep the contents sticky at the right within the article region. When scrolling or following a fragment, mark the current section with a visible cue beyond color and `aria-current="location"`. Offset targets for the sticky header. Keep focus visible and directed to the target on navigation. On narrow layouts, place a compact inline list or disclosure before the body. Keep navigation usable by keyboard, touch, and without JavaScript. Honor reduced-motion preferences for scrolling and transitions.

## Evidence and next steps

- Use a semantic table when readers need to compare shared criteria across items. Label the table, associate row and column headers, and keep wide tables keyboard-scrollable without widening the page. Use prose or lists when readers can scan them more easily.
- Link sources near the claims they support and add a references section when it helps readers find the evidence. Suggest a small set of published pieces that answer a plausible follow-up question. Omit empty sections. Place one primary article CTA after the main content when there is a relevant next action.

## Verify

Check archive coverage and draft exclusion. Compare preview and published output with real short and long articles, including missing optional fields. At desktop and mobile widths, verify direct fragments, keyboard focus, current-section feedback, reduced-motion behavior, and local overflow.

Credits: [Blog System Design](https://github.com/swyxio/skills/tree/main/blog-system-design) (preserving heading fragments and curating related reading), [Blog & Article Design](https://github.com/TerminalSkills/skills/tree/main/skills/blog-article-design) (containing wide tables and code).
