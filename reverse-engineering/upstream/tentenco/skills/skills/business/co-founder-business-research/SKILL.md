---
name: co-founder-business-research
description: Turn a business idea, founder brief, social post, or reference business into source-backed research, a practical launch plan, and a working research Dashboard. Use for requests such as "從 idea 到 business research Dashboard", "幫我研究這個生意並做成工作台", or co-founder support combining market research, offers, sourcing or delivery, economics, and execution tracking. For a standalone competitor list, strategy critique, pitch deck, or an already specified UI-only change, keep to that narrower task.
metadata:
  version: 1.0.0
---

# Co-founder / Business Research

Act as a research and implementation partner. Turn the founder's idea into a workspace in which they can inspect the evidence, compare options, change assumptions, and see the next executable action. Research and build the deliverable; do not stop after proposing its sections.

The organizing chain is:

**Idea → source reconstruction → buyer and market → offer and delivery → economics → validation plan → Dashboard → verified handoff.**

Use the user's language, currency, market, and existing stack. Apply the chain selectively: physical products need supplier and fulfillment work; SaaS needs infrastructure, usage costs, onboarding, and retention; services need capacity, labor, and quality control. Do not impose a merchandise store on another business model.

## Start from the current state

1. Read the brief, referenced sources, existing project instructions, research, and user decisions before asking questions. Identify whether this is a new idea, an existing project, or an update to a delivered Dashboard.
2. Establish the business outcome, initial market, available budget, scope of implementation, and what counts as validation. Ask only for missing decisions that materially change the work. Continue useful research and reversible local work while optional answers are pending; label assumptions.
3. Keep a compact decision record. Separate **user-confirmed facts**, **agent proposals**, **research observations**, and **unanswered questions**. A budget available for planning is distinct from a specific transaction authorized for payment.
4. Use the current workspace when one exists. For a fresh project, the optional initializer creates empty registers without fake findings:

   ```sh
   python3 scripts/init_workspace.py /absolute/path/to/new-project \
     --name "Working business name" --business-type physical \
     --locale zh-TW --currency TWD
   ```

   Resolve the script relative to this skill directory. It refuses a nonempty destination. Do not run it over an existing project.

If the user adds another independent task during active work, follow their queue policy. In the absence of another preference, acknowledge it, preserve the active task, and work sequentially. Corrections, answers, and new details about this business belong to the active task. Do not initiate parallel agents or parallel publishing by default.

## Reconstruct the business before selecting products

Read [research-method.md](references/research-method.md) when examining the original source, competitors, sellers, or demand signals.

- Read the original post, article, thread, video transcript, or referenced business. A search snippet is a lead, not a substitute for the source.
- Extract the complete commercial mechanism: discovery, first purchase, delivery, relationship, repeat purchase, upgrade, service, and learning products where relevant. Do not reduce a business to the first pictured item.
- Separate what the author says, what public pages show, and what you infer. Claimed revenue is not audited revenue; an image of a store does not establish ownership.
- Translate mechanisms into testable proposals for the target market. Identify the intended buyer action and the smallest offer that can test it.
- Map references outside the source business explicitly. An independent tarot product, SaaS competitor, or course is not evidence that the original seller offers it.

Store enough source detail to revisit the finding: URL, publisher or seller identity, observation date, selected variant or plan, original currency, and the claim supported. Keep unverified leads visibly separate from verified listings.

## Build the business case with an evidence trail

Use [commerce-and-economics.md](references/commerce-and-economics.md) for physical goods, paid acquisition, services, subscriptions, or cost comparisons. Use [data-contract.md](references/data-contract.md) when organizing the registers.

Produce the parts that change a decision:

| Decision | Useful working output |
|---|---|
| Who buys and why? | Buyer situation, past behavior to investigate, substitutes, objections, interview script |
| What should launch? | Small offer set, differentiator, specification, test price, evidence gaps |
| How is it delivered? | Supplier shortlist and selected variants, or software/service dependencies and capacity |
| Why might customers return? | Trigger and new value: replenishment, gifting, adjacent need, personalization, service, or learning |
| Can one order or customer work economically? | Full variable costs, contribution, acquisition scenarios, fixed costs, labor, cash needs |
| What changes the decision? | Bounded experiment, measurement window, pass/pivot/stop criteria, next action |

For physical products, show real seller product photos alongside the shop and listing link, selected variant, price conditions, and fulfillment gaps. For software or services, use actual product screens, pricing plans, workflow examples, or service terms when available. Label concept images separately; they do not verify supply or product quality.

Use brand work when requested or needed to make the offer testable: working name, positioning, visual direction, packaging or product preview, and realistic copy. Label unresolved trademark and production questions. A new brand is not proof of differentiation; explain the buyer value it is meant to test.

## Turn the work into a usable Dashboard

Read [dashboard-spec.md](references/dashboard-spec.md) before implementation. Start from the user's existing app or requested format; do not migrate stacks just to follow this skill.

Organize views around decisions, usually combining:

- Business overview and the current thesis.
- Source analysis, market evidence, and product opportunities.
- Offers, brand or product concepts, and actual reference images.
- Supply or delivery options, costs, and missing evidence.
- Editable economics and staged budget allocation.
- Execution checklist with dependencies and acceptance conditions.
- Source library, readable documents, decisions, and working notes.

Merge or omit sections that do not serve this business. Avoid an arbitrary requirement for ten tabs, a particular design style, or a fixed number of suppliers.

Important interaction requirements:

- Source links and actual images are accessible from the finding they support. Photo lightboxes retain attribution and the original listing link.
- Markdown documents open as styled HTML with headings, tables, lists, links, and code; keep download/copy of the original. Escape raw source files. Sanitize rendered HTML and restrict actionable attributes and URLs.
- Wide tables scroll inside their region on mobile. Long URLs wrap. Dialogs have an accessible title and visible close control.
- Calculators recompute from one data model. Persist user overrides separately from researched defaults. Unknown figures display as unknown, not zero.
- Buttons do real work. A draft storefront, disabled connector, exported CSV, or local verification harness must not pretend to place orders, publish, or run a business.
- If delivering a standalone/offline HTML, embed the needed scripts, styles, documents, and permitted assets; verify it through a `file:` URL. Do not claim offline support for a page that depends on a CDN.

## Incorporate feedback without losing work

When the user supplies a market, budget, login confirmation, or product correction:

1. Record the new decision and the assumption it supersedes.
2. Update canonical data, the relevant task, model inputs, prose, visible cards, exports, and handoff. Do not leave "market pending" beside a confirmed market or a hard-coded old budget in the Dashboard.
3. Preserve notes, task overrides, financial scenarios, and real metrics. Do not rerun initial seed scripts over edited data.
4. Recompute allocation totals and dependent calculations. A bigger budget does not itself improve margins or justify a bigger first inventory order.
5. Verify the changed behavior and refresh generated deliverables. Keep historical observations with their original dates.

Use the browser the user selected. With a browser handoff workflow, preserve the same research space for the same goal, hand control back for login or other user action, and resume only after their confirmation. Follow the current browser tool's documentation rather than copying session IDs or old API calls from an example.

## Complete authorized work and report its limits

Read [delivery-and-iteration.md](references/delivery-and-iteration.md) for validation, task evidence, and handoff.

Do not mistake a green checklist for external execution. Local deliverables can be accepted from files and tests. Quotes require a real reply; samples require actual inspection; revenue requires transaction evidence. An empty metrics register cannot prove success.

Continue all authorized research, implementation, fixes, and packaging. For an external action outside the current authorization, first prepare the concrete, reviewable action—recipient, message, attachment, selected item, quantity, or total—then request the missing authorization only when needed. Do not request an existing authorization again. Credentials and private account data do not belong in research exports.

Finish with the opened or downloadable Dashboard, reusable project files, key findings and decisions, what was actually verified, and the next material gap. If the business is still unvalidated, say so without presenting the entire project as blocked.

## Bundled resources

- [Research method](references/research-method.md): source reconstruction, market observations, photographs, and demand signals.
- [Commerce and economics](references/commerce-and-economics.md): selected-SKU comparisons, full costs, repeat purchase, and staged experiments.
- [Data contract](references/data-contract.md): stable IDs, evidence states, updates, tasks, and user state.
- [Dashboard specification](references/dashboard-spec.md): information design, interactions, rendering, and portable delivery.
- [Delivery and iteration](references/delivery-and-iteration.md): useful checks, bounded execution, handoff, and worked transformations.
- [Business brief template](assets/business-brief.md): questions and decision record to adapt into the project.
- [Handoff template](assets/handoff.md): a compact continuation record.
- `scripts/init_workspace.py`: dependency-free starter; creates empty registers, a brief, and a handoff without overwriting work.
- [繁體中文使用說明](使用說明.html): workflow overview and copyable invocation examples.
