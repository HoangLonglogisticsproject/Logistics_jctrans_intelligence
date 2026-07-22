#!/usr/bin/env python3
"""Generate specs/SPEC_REGISTRY.json from per-node SPEC_MANIFEST.json files and
the top-level authority docs. Deterministic; stdlib only. Never hand-edit the
registry. Original tooling (not copied from THG_tool); inspired by its R2
generic generator.

Usage:
  python scripts/build_spec_registry.py            # write registry
  python scripts/build_spec_registry.py --check    # fail if on-disk differs
"""
import json, sys, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parents[1]
SPECS = ROOT / "specs"
REGISTRY = SPECS / "SPEC_REGISTRY.json"

# Top-level authority dirs auto-indexed from disk (dir -> (type, layer)).
AUTHORITY_DIRS = {
    "business": ("policy", "business"),
    "architecture": ("architecture", "architecture"),
    "contracts": ("contract", "contract"),
    "reuse": ("reuse", "reuse"),
    "decisions": ("decision", "decision"),
}

def first_heading(md: pathlib.Path) -> str:
    for line in md.read_text(encoding="utf-8").splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    return md.stem

def slug(rel: str) -> str:
    s = rel.rsplit(".", 1)[0].lower()
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")

def collect():
    entries = {}
    # 1) manifest-declared entries (authoritative; win on id collision)
    for man in sorted(SPECS.rglob("SPEC_MANIFEST.json")):
        data = json.loads(man.read_text(encoding="utf-8"))
        node = data.get("node", {})
        for e in data.get("entries", []):
            entries[e["id"]] = {
                "id": e["id"],
                "path": e["path"],
                "title": e["title"],
                "type": e.get("type", "architecture"),
                "status": e.get("status", "draft"),
                "authority": e.get("authority", "supporting"),
                "lifecycle": e.get("lifecycle", "draft"),
                "layer": e.get("layer", ""),
                "owner": e.get("owner", "unassigned"),
                "last_reviewed": e.get("last_reviewed"),
                "node_id": node.get("id", ""),
                "node_kind": node.get("kind", ""),
                "domain": node.get("domain", ""),
                "reuse_class": node.get("reuse_class", ""),
                "notes": e.get("notes", ""),
            }
    # 2) auto-indexed top-level authority docs
    for d, (typ, layer) in AUTHORITY_DIRS.items():
        base = SPECS / d
        if not base.exists():
            continue
        for md in sorted(base.rglob("*.md")):
            rel = md.relative_to(ROOT).as_posix()
            eid = slug(md.relative_to(SPECS).as_posix())
            if eid in entries:
                continue
            entries[eid] = {
                "id": eid, "path": rel, "title": first_heading(md),
                "type": typ, "status": "active", "authority": "authoritative",
                "lifecycle": "active", "layer": layer, "owner": "unassigned",
                "last_reviewed": "2026-07-22", "node_id": "jctrans-intelligence",
                "node_kind": "domain", "domain": "jctrans-intelligence",
                "reuse_class": "", "notes": "",
            }
    return [entries[k] for k in sorted(entries)]

def build():
    entries = collect()
    reviewed = [e["last_reviewed"] for e in entries if e.get("last_reviewed")]
    updated_at = max(reviewed) if reviewed else None
    return {
        "schema_version": 1,
        "generated": True,
        "generated_from": "specs/**/SPEC_MANIFEST.json + top-level authority docs",
        "updated_at": updated_at,
        "count": len(entries),
        "entries": entries,
    }

def dump(obj) -> str:
    return json.dumps(obj, indent=2, ensure_ascii=False) + "\n"

def main():
    payload = dump(build())
    if "--check" in sys.argv:
        current = REGISTRY.read_text(encoding="utf-8") if REGISTRY.exists() else ""
        if current != payload:
            print("DRIFT: SPEC_REGISTRY.json is stale. Run build_spec_registry.py.", file=sys.stderr)
            return 1
        print("registry up to date")
        return 0
    REGISTRY.write_text(payload, encoding="utf-8")
    print(f"wrote {REGISTRY.relative_to(ROOT)} ({json.loads(payload)['count']} entries)")
    return 0

if __name__ == "__main__":
    sys.exit(main())
