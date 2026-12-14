# Setup

This skill coordinates Codex, ChatGPT Pro Web, CodexPro MCP, and upstream
Camoufox. It is an orchestration and verification workflow, not a model proxy,
quota bypass, or account-sharing mechanism.

## Requirements

- ChatGPT Pro access with Developer Mode/Apps enabled.
- Node.js 20+, Python 3.12, `uv`, and upstream `daijro/camoufox`.
- CodexPro 0.29+ or the version pinned by the host workspace.
- A host workspace that implements the `preflight`, `pro:*`, and `camofox:*`
  commands referenced by `SKILL.md`.

Install this folder as a project or global skill, then adapt the host command
wrappers to your workspace. Configure `camofox:open-project` and
`camofox:project-status` to verify the exact Project URL and its project-specific
composer. Never fall back to ChatGPT's global New chat when verification fails.

The send-once protocol also requires `pro:run:prepare`, `pro:run:seal`,
`pro:run:verify-pre-send`, `pro:run:dispatch`, and `pro:run:wait`. Use
`scripts/run-manifest.mjs` and `scripts/protocol.mjs` as the deterministic state
and validation layer rather than reimplementing these transitions ad hoc.

## Verify the installation

```bash
node --test tests/*.test.mjs
node -e "import('./scripts/protocol.mjs').then(() => console.log('protocol loaded'))"
```

Never use standalone Playwright, Chromium, Google Chrome for Testing, or
agent-browser directly against `chatgpt.com`; use the upstream Camoufox bridge
described in `references/camofox-chatgpt.md`.
