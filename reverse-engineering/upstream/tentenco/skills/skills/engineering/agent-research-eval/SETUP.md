# Setup

`agent-research-eval` coordinates logged-in AI product web interfaces, a local
frontier judge, independent source verification, and a deterministic HTML
renderer. It does not bypass quotas, access controls, or product terms.

## Requirements

- Node.js 20 or newer for the report renderer and tests.
- At least one supported browser adapter. The default order is ego-browser,
  agent-browser, eligible product-specific/CDP adapters, then raw Playwright.
- Existing user-authenticated AI product sessions. The skill never handles
  passwords, cookies, passkeys, CAPTCHA answers, or verification codes.
- A local reasoning model for blind judging and synthesis.

Install this folder as a project or global skill. Configure product-specific
browser rules in the host workspace before the first run. If ChatGPT uses the
companion `chatgpt-pro-coding-agent` setup, keep its Camoufox origin override;
do not route that origin through a competing adapter.

## Verify the installation

```bash
node --test tests/*.test.mjs
node scripts/render-report.mjs --help
```

The skill writes two self-contained files for schema 1.1 runs: a scorecard and
a fresh best-answer report. Review `references/report-schema.md` before feeding
custom JSON to the renderer.
