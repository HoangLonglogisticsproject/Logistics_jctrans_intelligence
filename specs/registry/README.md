# Spec Registry

`specs/SPEC_REGISTRY.json` is the machine-readable authority index. It is
**generated** — never hand-edit it.

## Model

Lighter than a full metadata-V3 registry (the audited THG tooling is R2 and
generic, but this repo's registry is intentionally minimal — see
`../reuse/thg-tool-extraction/CURRENT_CAPABILITY_MAP.md`).

- Each package folder and the domain folder own a `SPEC_MANIFEST.json`
  (schema: `spec-manifest.schema.json`).
- Top-level authority docs (`business/`, `architecture/`, `contracts/`,
  `reuse/`, `decisions/`) are **auto-indexed** by the generator from disk — no
  manual manifest entry needed for those.

## Workflow

```bash
python scripts/build_spec_registry.py     # regenerate specs/SPEC_REGISTRY.json
python scripts/check_specs.py             # validate manifests, links, CSV, drift
```

Regenerate and commit `SPEC_REGISTRY.json` in the same change as any manifest or
authority-doc edit. `check_specs.py --strict` fails on registry drift.

## Determinism

Entries are sorted by `id`; `updated_at` is the max `last_reviewed` across
entries (no wall-clock); 2-space JSON, LF, trailing newline. Same inputs →
byte-identical output.
