#!/usr/bin/env python3
"""Validate the JCtrans specification system. Stdlib only.

Checks:
  1. Every SPEC_MANIFEST.json parses and has {schema_version, node, entries};
     every entry.path exists on disk.
  2. REUSE_CATALOG.csv parses and has exactly the required 28 columns;
     every R2 row has test_evidence; every R4 row has adapter_exit_condition.
  3. Every relative markdown link in specs/ (and root *.md) resolves.
  4. SPEC_REGISTRY.json matches a fresh regeneration (no drift).

Exit non-zero on any failure.
"""
import json, sys, csv, re, subprocess, pathlib

ROOT = pathlib.Path(__file__).resolve().parents[1]
SPECS = ROOT / "specs"

REQUIRED_CSV_COLS = ["source_repo","source_commit","source_path","capability","current_owner",
"current_consumers","current_dependencies","dependency_closure_summary","data_read","data_written",
"public_contract","platform_specificity","facebook_specificity","tenant_assumptions",
"runtime_assumptions","test_evidence","reuse_class","target_repo","target_package","target_service",
"migration_method","required_refactor","temporary_adapter","adapter_exit_condition","security_risk",
"architecture_risk","status","decision_reason"]

LINK_RE = re.compile(r"\[[^\]]*\]\(([^)]+)\)")

def check_manifests(errs):
    n = 0
    for man in sorted(SPECS.rglob("SPEC_MANIFEST.json")):
        n += 1
        try:
            data = json.loads(man.read_text(encoding="utf-8"))
        except Exception as e:
            errs.append(f"{man.relative_to(ROOT)}: invalid JSON: {e}"); continue
        for key in ("schema_version", "node", "entries"):
            if key not in data:
                errs.append(f"{man.relative_to(ROOT)}: missing '{key}'")
        for e in data.get("entries", []):
            p = ROOT / e.get("path", "")
            if not p.exists():
                errs.append(f"{man.relative_to(ROOT)}: entry path missing: {e.get('path')}")
    print(f"  manifests: {n}")

def check_csv(errs):
    csvp = SPECS / "reuse/thg-tool-extraction/REUSE_CATALOG.csv"
    if not csvp.exists():
        errs.append("REUSE_CATALOG.csv missing"); return
    with csvp.open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
        cols = rows[0].keys() if rows else []
    if list(cols) != REQUIRED_CSV_COLS:
        errs.append(f"REUSE_CATALOG.csv columns mismatch: got {list(cols)}")
    for r in rows:
        if r.get("reuse_class") == "R2" and not r.get("test_evidence"):
            errs.append(f"R2 row without test_evidence: {r.get('source_path','?')[:50]}")
        if r.get("reuse_class") == "R4" and not r.get("adapter_exit_condition"):
            errs.append(f"R4 row without adapter_exit_condition: {r.get('source_path','?')[:50]}")
    print(f"  reuse catalog rows: {len(rows)}")

def check_links(errs):
    mds = list(SPECS.rglob("*.md")) + list(ROOT.glob("*.md"))
    checked = 0
    for md in mds:
        for m in LINK_RE.finditer(md.read_text(encoding="utf-8")):
            target = m.group(1).strip()
            if target.startswith(("http://", "https://", "#", "mailto:")):
                continue
            path = target.split("#", 1)[0]
            if not path:
                continue
            resolved = (md.parent / path).resolve()
            checked += 1
            if not resolved.exists():
                errs.append(f"{md.relative_to(ROOT)}: broken link -> {target}")
    print(f"  markdown links checked: {checked}")

def check_drift(errs):
    r = subprocess.run([sys.executable, str(ROOT/"scripts/build_spec_registry.py"), "--check"],
                       capture_output=True, text=True)
    if r.returncode != 0:
        errs.append("SPEC_REGISTRY.json drift: " + (r.stderr.strip() or r.stdout.strip()))
    else:
        print("  registry: up to date")

def main():
    errs = []
    print("checking specs...")
    check_manifests(errs)
    check_csv(errs)
    check_links(errs)
    check_drift(errs)
    if errs:
        print(f"\nFAILED ({len(errs)} issue(s)):")
        for e in errs:
            print("  - " + e)
        return 1
    print("\nOK: all spec checks passed")
    return 0

if __name__ == "__main__":
    sys.exit(main())
