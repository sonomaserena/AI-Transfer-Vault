# Offers, delivery, and economics

## Choose a small first offer

Prefer an offer that tests the core buying reason with manageable delivery. Describe alternatives and why the chosen one is a better test; do not select solely by the lowest listed procurement price.

For physical goods, a shared component with a small set of bundles can reduce inventory complexity. For software, one complete user workflow may be a better test than many partial features. For services, define deliverable, human time, turnaround, and revision allowance.

Use repeat purchase as a separate hypothesis. Mechanisms include replenishment, another gifting occasion, an adjacent need, personalization, higher service depth, or learning. "Send another message after 30 days" is campaign timing, not a reason to buy. Define the trigger, incremental value, fulfillment work, measurement window, and consent requirement.

## Physical-goods comparison

Compare the same intended specification before prices:

| Item | Capture |
|---|---|
| Identity | Factory or shop, shop URL, listing ID; deduplicate aliases |
| Specification | Material, size, printing/weaving/embroidery, colors, insert, packaging |
| Quantity | Total MOQ, per-color/per-design MOQ, mixed-color rules, units per priced pack |
| Samples | Existing comparison versus original approval sample; count, fee, lead time |
| Charges | Unit, setup, revisions, packaging, inland/international freight, import costs |
| Delivery | Destination, incoterm or stated coverage, production time, transit time |
| Terms | Validity, invoice, defects, shortage, replacements, cancellation, payment milestones |
| Originality | Ownership of supplied design and permitted use where agreed |

Do not mark a supplier fully verified because a page loaded. Listing verification, comparable quote, sample acceptance, and production approval are distinct milestones. Complete a concise RFQ, recipient, and relevant attachments before requesting any missing permission to send.

A quote may include quantity tiers without committing to purchases. A coupon or starting price is not the selected total. A sample does not prove a future batch's quality; retain an approval sample and batch-specific QC plan when production begins.

## Software and service equivalents

Replace factory questions with relevant dependencies:

- Software: per-user/event infrastructure, inference/API usage, caps, storage, support minutes, payment fees, onboarding, retention evidence.
- Services: delivery hours, review/revisions, contractor cost, capacity, refunds, scope boundaries, quality checks.
- Digital content: original production, updates, platform fees, fulfillment, support, licensing.

Do not treat AI-generated content as a fulfilled human consultation. Align service promises with actual delivery capability.

## Cost model

Retain original currencies. Convert with a stated rate, date, source or explicitly labeled planning scenario. Missing costs remain unknown; a calculator may use provisional values only if it identifies assumptions and how to replace them.

For a retail order, use a consistent basis:

```text
gross collected = item price + shipping charged to customer
net revenue = gross collected minus included sales tax, where applicable
variable cost = landed product + packaging + pick/pack + outbound delivery
                + payment/platform fees + expected refunds/returns + variable service cost
pre-acquisition contribution = net revenue - variable cost
post-acquisition contribution = pre-acquisition contribution - acquisition cost
period operating result = fulfilled volume × contribution - fixed costs - owner labor
```

Tax treatment depends on jurisdiction and business. Verify primary guidance before a tax conclusion; scenario rates are not conclusions. Avoid adding recoverable input tax or returns costs twice.

For multiple offers, use mix-weighted contributions with weights summing to one. Derive break-even volume only when contribution is positive. Define whether ROAS uses item revenue or total collected. For SaaS, distinguish acquisition from monthly usage, retention, and cohort revenue instead of forcing a retail model.

Keep three views separate:

- **Unit economics:** contribution after relevant variable costs.
- **Operating result:** whether contribution covers fixed costs and labor over a period.
- **Cash:** setup, deposits, inventory, receivables, replenishment, refunds, and reserves when money moves.

Inventory consumes cash; recognize sold-unit costs without also subtracting the entire purchase as an expense. A larger budget changes runway and experiment capacity, not margins. Unknown revenue is not an observed zero-revenue period.

## Shared-component inventory

For bundles sharing parts, reserve the whole cart atomically from the bill of materials. Do not declare each SKU available for the full component stock. Include committed units, defects, and samples. Replenish against consumption and total lead time rather than choosing the cheapest bulk tier.

## Budget and release conditions

Record separately:

1. Total confirmed available for the validation stage.
2. Proposed category allocation, reserves, and assumptions.
3. Authorized transactions or policies: account, purpose, per-action/period caps, conditions.
4. Actual spend and remaining balance backed by receipts.

Do not hard-code the inspiring case's budget, first-batch quantity, or ad cap. If the user grants a bounded spending policy, operate within it without asking for each authorized step. If only a planning budget exists, prepare itemized actions before seeking missing payment authorization.

Sequence spending against evidence: buyer research → sample/prototype → delivery test → limited paid validation → conditional replenishment/growth. Preserve a reserve rather than multiplying first inventory when the budget rises.

## Experiments and expansion

Each experiment needs a question, offer, customer/cohort, time window, cost ceiling, measurable event, pass/pivot/stop criteria, and follow-up. Set business-appropriate thresholds and label proposals until accepted. A small sample reveals usability issues; it does not establish a reliable conversion rate.

Track completed delivery and refunds alongside payments. Separate friend purchases, promotions, and ordinary acquisition when they distort the signal. Do not use hypothetical lifetime value or repeat purchase to conceal losing first transactions without evidence.

For "validate locally, then expand": record the sequence, define the local learning and operations gate, and defer destination choice until evidence supports it. Expansion needs a fresh calculation of language, demand, payment, delivery, support, and returns. Do not launch multiple countries merely because the Dashboard can list them.
