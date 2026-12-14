# Send-once run protocol

Use this protocol for every ChatGPT Pro task. It creates an append-only evidence manifest under the task's dated `output/` folder without storing the prompt or answer body.

## 1. Prepare

Write the task brief first, including local judgment and unknowns. Then run:

```bash
npm run pro:run:prepare -- \
  --title "Task-Title" \
  --task-type coding \
  --packet /absolute/path/to/task-brief.md
```

Use `--required-model "visible model label"` only when the user explicitly requires an exact model. The command generates the task ID and sentinel. Insert both generated values into the packet, then seal that same manifest so its hash matches the final packet:

```bash
npm run pro:run:seal -- \
  --manifest /absolute/path/to/manifest.json \
  --packet /absolute/path/to/final-task-brief.md
```

Never hand-invent or reuse a sentinel. Never put prompt or assistant bodies into the manifest. Do not send an unsealed packet.

## 2. Verify before sending

Open the fixed Project, place the final packet in its project-specific composer, and expose the exact requested model selection when required. Then run:

```bash
npm run pro:run:verify-pre-send -- --manifest /absolute/path/to/manifest.json
```

This must verify:

- exact Project URL and project-specific composer;
- rendered task ID and sentinel;
- visible Send control;
- exact checked model label when `required_model` is set.

The manifest moves from `PREPARED` to `NOT_SENT`. Do not click Send before this gate passes.

## 3. Dispatch once

```bash
npm run pro:run:dispatch -- --manifest /absolute/path/to/manifest.json
```

The client reacquires a fresh snapshot, repeats the pre-send checks, clicks Send once, and records:

- `SENT` when a submitted user turn, generation control, or new conversation with cleared composer is visible;
- `UNKNOWN` when the click outcome cannot be proved.

Never run dispatch again from `SENT` or `UNKNOWN`.

## 4. Recover or wait

For an uncertain click:

```bash
npm run pro:run:recover -- --manifest /absolute/path/to/manifest.json
```

For a normal long response:

```bash
npm run pro:run:wait -- --manifest /absolute/path/to/manifest.json --timeout 1200 --poll 15
```

Recovery searches for the same tab or recorded conversation URL. It never creates another chat. Completion requires the latest Assistant turn—not the echoed user prompt—to contain the unique sentinel after generation stops.

## 5. Verify locally

Only after Codex reviews changes and runs the actual repository/runtime checks:

```bash
npm run pro:run:mark-verified -- \
  --manifest /absolute/path/to/manifest.json \
  --summary "lint, tests, runtime, and browser QA passed"
```

The final state is `CODEX_VERIFIED`. A Pro answer alone can reach only `COMPLETED`.

## State transitions

```text
PREPARED -> NOT_SENT -> SENT -> GENERATING -> COMPLETED -> CODEX_VERIFIED
                       \-> UNKNOWN --recover--> SENT | GENERATING | COMPLETED
```

Any unrecoverable or knowingly incomplete run may move to `INCOMPLETE`. Do not use a new conversation to hide an incomplete run.
