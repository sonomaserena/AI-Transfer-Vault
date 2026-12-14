# Browser adapter routing

Read this file before a live multi-product collection run.

## Precedence

Apply routing rules in this order:

1. Active `AGENTS.md`, product policy, and origin-specific security rules.
2. User-required adapter for that product.
3. The installed-capability preference below.

A higher-priority adapter is not eligible when it violates an origin rule, cannot reuse the needed authenticated state, cannot expose reliable completion/readback evidence, or would require an unauthorized install or account change.

The current workspace is a concrete override: automate `chatgpt.com` only through its loopback bridge around upstream `daijro/camoufox`. The general ego-browser-first preference does not apply to that origin here.

## Installed-capability preference

Use the first eligible installed adapter. Inspect the host tool/skill registry and existing workspace configuration before attempting a browser launch. Do not install, upgrade, log in, or reconfigure an adapter merely to improve its rank during a run.

1. **ego lite (`ego-browser`)** — preferred general adapter. Use one isolated task space for the evaluation, semantic snapshots for ordinary chat UIs, fresh readback after meaningful actions, and an explicit user handoff for authentication. Close the task space after completion unless the user needs it kept open.
2. **Agent-Browser** — second choice. Load the installed `agent-browser skills get core` guidance before operation, use a named persistent session, and rely on fresh accessibility snapshots and element refs.
3. **Specialized adapter pool**, in this order when installed and suitable:
   1. Product-specific supported connector, extension, workspace bridge, or direct CDP session.
   2. Chrome DevTools for agents (`chrome-devtools-mcp` or CLI) for a live local Chrome session.
   3. Camoufox/Camofox for an origin whose workspace policy or compatibility genuinely requires a Firefox-based protected-session bridge.
   4. Stagehand when natural-language `observe`/`act`/`extract` materially improves a brittle UI and its model/API cost is authorized.
   5. Browser Use when a more autonomous multi-step browser agent is warranted and its model/cloud cost and data handling are authorized.
4. **Raw Playwright** — final fallback only, using an existing project dependency or explicitly authorized install. Prefer stable roles, labels, and test IDs; never use it to evade an origin-specific prohibition.

Before reusing a loopback browser bridge, verify the endpoint identity, expected engine/API contract, and workspace ownership. A listening port alone is not proof that it is the intended bridge. If the preferred port belongs to another process or exposes a different contract, preserve that service and start the workspace bridge on an unused loopback port. Record the selected port only in private run state; never copy connector tokens or credential-bearing URLs into logs or reports.

Puppeteer, Selenium/WebDriver BiDi, and provider-specific automation packages are compatibility adapters, not automatic additions to this chain. Use one only when the existing project already standardizes on it or the user explicitly selects it. This keeps raw Playwright the final general fallback instead of creating an endless trial list.

Useful primary references:

- Chrome DevTools for agents: <https://developer.chrome.com/docs/devtools/agents/get-started>
- Stagehand: <https://docs.stagehand.dev/v3/first-steps/introduction>
- Browser Use: <https://docs.browser-use.com/cloud/agent/quickstart>
- Camoufox: <https://github.com/daijro/camoufox>
- Playwright: <https://playwright.dev/docs/intro>

## Adapter contract

Every adapter must return the same evidence fields:

- canonical product and origin;
- displayed model label, or `not_exposed`;
- model-selection basis, reasoning mode, and post-selection verification state;
- frozen-prompt SHA-256;
- send state and completion state;
- safe conversation URL when available;
- captured-at timestamp;
- exact latest assistant answer text;
- displayed citation labels and URLs;
- adapter name and any fallback reason;
- refusal, truncation, tool-use, search, or login notes.

Never use DOM text from the composer as proof of an assistant answer. Require the assistant response container and stopped generation, then perform a fresh readback.

## Failover boundary

Before Send, troubleshoot only bounded, reversible issues: refresh the snapshot, reacquire the intended tab/session, wait for a normal load, and retry the failed navigation or selector. Then move to the next eligible adapter and record the reason.

After Send, `UNKNOWN` means the action may have happened. Preserve the tab/session and recover the same conversation. Do not submit through another adapter. A product may end as `FAILED` or `UNKNOWN`; one missing candidate must not cause duplicate external actions or erase the rest of the report.

When a user takes control or authentication appears, stop browser actions for that product. Explain the exact manual step, wait for explicit confirmation, and only then reclaim the same session.
