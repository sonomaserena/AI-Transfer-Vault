# Research Dashboard specification

## Design for the founder's decisions

The founder should be able to answer: What is the thesis? Which parts have evidence? What do the actual products look like? What does one sale cost? What is the next action? Which decision is theirs?

Create a readable editorial hierarchy with a restrained palette, meaningful whitespace, and clear data labels. Use the working brand's visual direction when appropriate. No specific font, color, library, or "premium" style is required. Preserve an existing design system when extending a project.

Use separate sections when the decisions differ, not merely to increase the tab count. A useful physical-goods workspace might expose overview, business plan, research and opportunities, brand and offers, sourcing, economics, tasks, marketing, and library. A software or service business should replace irrelevant sections with delivery, integrations, usage, capacity, or onboarding.

## Evidence at the point of use

A claim card includes its status, date or period, source link, implication, and limitation. A supplier card includes identity, product photo, selected option, price and MOQ conditions, delivery scope, and next gap. Do not make the founder hunt through a bibliography to discover that a price is for a different variant.

Use an image manifest: ID, local path, original image URL, listing URL, supplier or product ID, observed date, classification, caption, rights status. Link lightboxes to that record. Support next/previous images and retain the context when opening a photo. If only one image exists, disable unnecessary navigation.

Label photos and concepts near the image, not only in a distant disclaimer. Avoid broken remote thumbnails; use local or embedded copies only where appropriate, and preserve source links. Do not download a whole catalog when a few representative images answer the question.

## Document reader

Treat Markdown as a document format, not a preformatted text blob with enlarged headings.

- Render semantic headings, paragraphs, lists, emphasis, blockquotes, tables, and fenced code.
- Sanitize parsed output. A Markdown parser alone is not an HTML sanitizer.
- Strip unsafe URL schemes, event handlers, forms or executable embeds, and arbitrary app-action attributes. A sanitized document must not be able to manufacture a dashboard action such as export or purchase through `data-action`.
- Open external links with appropriate isolation. Resolve trusted local document links against the embedded library when practical.
- Keep CSV, JSON, source code, and other raw files escaped and readable; do not parse them as Markdown by accident.
- Preserve download/copy of the original source. Do not return the rendered HTML when the button promises the original Markdown.
- Put wide tables and code in their own horizontal scrolling regions. Wrap long ordinary URLs and prose.
- Give the dialog a readable desktop width, good mobile padding, keyboard access, and a visible close control. Reset document-specific styling when the same dialog serves other features.

For an offline report, bundle a maintained parser and sanitizer locally with pinned versions and licenses, or use a comparably safe native rendering approach. Do not depend on an external CDN while calling the file self-contained.

## Calculators and state

Keep formulas in one reusable module and display the cost basis. Inputs should show units and bounds. Test at least one independently calculated case and relevant boundary behavior: zero or negative contribution, missing input, rates, mix weights, and impossible order quantities.

Maintain researched defaults separately from saved user scenarios. Offer explicit reset behavior and predictable recalculation. Label current actual metrics, scenario metrics, cumulative metrics, and period metrics distinctly.

Budget bars should derive their scale from current data; do not hard-code a maximum from an earlier allocation. A new confirmed total must propagate to cards, tables, prose, and exports. Check the sum of categories and show reserves as reserves, not expenses already incurred.

## Functional interactions

Only include controls that have a useful implementation:

- Filters change the correct collection and show its resulting count.
- Task details expose acceptance and evidence; local and external completion remain distinct.
- Notes persist, with backup/export if persistence is browser-only.
- Downloads contain the current data and intended file type.
- File imports validate structure and do not silently overwrite unrelated state.
- A storefront prototype labels its state and does not imply a live checkout.
- A connector indicates whether it is actually connected. A disabled integration is not a completed workflow.

Do not require logins, keys, checkout, advertising, or deployment merely to review a local research Dashboard. If the user asks to connect later, finish portable drafts and integration-ready data now.

## Portable architecture

For a new lightweight workspace, one workable structure is:

```text
data/                 canonical records and separate user state
research/evidence/    dated observations and minimal supporting artifacts
brand/                optional working identity and concepts
sourcing/             optional specifications, RFQs and quote comparisons
operations/           costs, delivery and quality procedures
marketing/            experiments and drafts, if in scope
src/                  maintainable UI, styles and calculation modules
deliverables/         generated HTML and optional distribution bundle
HANDOFF.md            current goal, decisions, receipts, gaps and next step
```

The initializer provides the empty records and folders; it intentionally does not install a frontend stack or generate a fake Dashboard. Build the app after research informs the information structure.

For standalone delivery, embed only needed assets and documents, escape serialized data correctly, and test relative links. For a hosted app, follow its existing deployment and access model. Keep generated output separate from editable sources. A final archive should include source, relevant evidence, licenses, and a clear opening path while excluding secrets, account details, caches, and unrelated files.
