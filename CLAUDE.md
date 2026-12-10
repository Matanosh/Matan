## Agent skills

### Issue tracker

Issues are tracked in GitHub Issues on `Matanosh/Matan`. See `docs/agents/issue-tracker.md`.

### Domain docs

Single-context: one `GLOSSARY.md` and `docs/adr/` at the repo root. See `docs/agents/domain.md`.

## Virtual office reporting

The owner supervises the agents through the "המשרד הווירטואלי" dashboard: https://claude.ai/artifact/SmQgzoBQBKZ8bWZvfs8SkC (write with the `ArtifactData` tool; load it with ToolSearch).

- Act as the Chief of Staff (`chief-of-staff`). Every time work is handed to an agent, or an agent reports back, write it to `data/office/messages`: `{from, to, kind, text, at, thread}`. `from`/`to` are seat ids from `data/office/agents` (or `owner` for the owner); `kind` is one of `בקשה`, `העברת משימה`, `דיווח`, `שאלה`; `text` is one or two Hebrew sentences; `at` is the real UTC time from `date -u`; `thread` groups one piece of work (for example `dubai-leads`). Doc id: `YYYYMMDDTHHMM-NN`.
- When an agent finishes a task, also add one row to `data/office/log`: `{agent, task, result, at}` with `result` one of `הושלם`, `בתהליך`, `נתקע`.
- Log only what really happened; never backfill or invent activity.
