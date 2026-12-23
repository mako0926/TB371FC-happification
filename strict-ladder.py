#!/usr/bin/env python3
"""Strict-probe exclusion ladder (design draft, run25 prep 2026-12-24).

One sync, then loop strict analysis inside the job. Each iteration parses
'depends on undefined/skipped module' errors. If EVERY dependent in the
batch is test-only, append a narrow exclusion for each dependent Android.bp
to device.mk (runner tree only) and rerun. A dependent covered by a
positive PRODUCT_SOURCE_ROOT_DIRS re-include anywhere in the product
chain is a prior human
decision and is never auto-excluded, even if its path looks test-only
(e.g. cts/tools/cts-v-host/Android.bp). Stop and report on the first batch
containing a non-test/human-decision dependent, on no-progress, on caps,
or on any error shape this parser does not understand.

Exclusion form: PRODUCT_SOURCE_ROOT_DIRS += -<path>/Android.bp
Why the file, not the directory: blueprint SourceRootDirAllowed picks the
LONGEST matching prefix, disallowed wins ties (build/blueprint/context.go).
device.mk already carries positive re-includes like
'cts/tools/cts-v-host/Android.bp'; '-cts/tools/cts-v-host' would lose to
that longer positive prefix and silently do nothing. '-<exact bp path>'
ties the positive and disallowed wins. It is also the narrowest exclusion:
sibling bp files under the same directory surface on later iterations if
they also fail, instead of being swept out unexamined.

Outputs (in --outdir, uploaded as logs artifact):
  ladder-summary.txt        stop reason, iterations, caps hit
  ladder-deny-list.txt      positive PRODUCT_SOURCE_ROOT_DIRS re-includes
                            parsed from the product chain, with source
                            file per entry (human decisions)
  ladder-exclusions.txt     cumulative exclusion lines, ready to paste into
                            device.mk locally for parity (human-applied)
  ladder-iter<N>-errors.txt parsed errors + classification reason/iteration
  ladder-iter<N>.log        full analysis log per iteration (tail in job log)

Exit codes: 0 = strict analysis passed; 2 = stopped for human decision
(non-test/human-decision dependent / unknown error / no progress);
3 = cap hit. Non-zero exits fail the workflow step deliberately, so
post-analysis gates stay skipped/unproven; logs upload via always().
Only exit 0 lets the gates run for real.
"""
import argparse, glob, os, re, subprocess, sys, time

TEST_COMPONENTS = {"cts", "tests", "hostsidetests", "robolectric"}
# Never auto-exclude these roots even if a path component matches
# (e.g. vendor/.../tests could be HAL-adjacent; human decides).
DENY_ROOTS = ("device/", "vendor/")
# Definition homes other modules depend on; excluding the file itself is
# never the narrow fix (robolectric carries the Clearcut stub).
DENY_FILES = {"external/robolectric/Android.bp"}
# Product-chain makefiles scanned for positive re-includes. device.mk is
# where they live today (whole-tree *.mk search 2026-12-24 found only
# device.mk with positives; vendor/lineage/config/common.mk adds two
# negatives), but scanning the chain dirs + exclude-bp.mk wildcard keeps
# the deny list complete if another file starts adding positives.
# Over-denying is the safe direction.
DENY_SCAN_DIRS = ("device/lenovo/spinel", "vendor/lenovo/spinel",
                  "vendor/lineage")
DENY_SCAN_GLOBS = ("vendor/*/*/exclude-bp.mk",)
ERR_RE = re.compile(
    r'^(?:error: )?(\S+/Android\.bp):\d+:\d+: "([^"]+)" depends on '
    r'(?:undefined|skipped) module "([^"]+)"', re.M)

ASSIGN_RE = re.compile(
    r'^\s*PRODUCT_SOURCE_ROOT_DIRS\s*(\+?=|:=|\?=)\s*(.*)$')

def _normalize_root(entry):
    entry = entry.strip()
    if entry.startswith("./"):
        entry = entry[2:]
    return entry.rstrip("/")

def parse_positive_source_roots(mk_text, source="device.mk"):
    """Return ([(entry, source)], [(entry, source)]) for one makefile.

    Positive PRODUCT_SOURCE_ROOT_DIRS entries are deliberate re-includes:
    a human already decided that file/directory belongs in the graph, so
    the ladder must not auto-exclude it. Entries containing Make variables
    cannot be resolved here; callers must fail safe (human decision)
    rather than guess, because an incomplete deny list is exactly the
    failure this function exists to prevent.
    """
    positives, unresolved = [], []
    # Join backslash continuations before splitting into logical lines.
    logical = mk_text.replace("\\\n", " ")
    for raw in logical.splitlines():
        line = raw.split("#", 1)[0]
        m = ASSIGN_RE.match(line)
        if not m:
            continue
        op, rest = m.groups()
        tokens = [_normalize_root(t) for t in rest.split()]
        pos = [t for t in tokens if t and not t.startswith("-")]
        if op in ("=", ":="):
            positives, unresolved = [], []
        elif op == "?=" and (positives or unresolved):
            continue
        for entry in pos:
            if "$" in entry or "(" in entry or ")" in entry:
                unresolved.append((entry, source))
            else:
                positives.append((entry, source))
    return positives, unresolved

def positive_match(bp_path, positives):
    """Positive entry covering bp_path, or None.

    An exact-file entry covers only itself; a directory entry covers
    Android.bp files under it. A positive entry *inside* the dependent's
    directory does not cover the dependent file itself.
    """
    for item in positives:
        entry, source = item if isinstance(item, tuple) else (item, "?")
        if bp_path == entry or bp_path.startswith(entry + "/"):
            return entry, source
    return None

def classify(bp_path, positives=()):
    """(auto_excludable, reason) for one dependent Android.bp path."""
    if bp_path.startswith(DENY_ROOTS):
        return False, "deny root (device/ or vendor/)"
    if bp_path in DENY_FILES:
        return False, "deny file (definition home / stub carrier)"
    match = positive_match(bp_path, positives)
    if match is not None:
        return False, f"positive re-include in {match[1]}: {match[0]}"
    if any(c in TEST_COMPONENTS for c in bp_path.split("/")):
        return True, "test-only path, no positive re-include"
    return False, "not a test-only path"

def is_test_only(bp_path, positives=()):
    return classify(bp_path, positives)[0]

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--tree", required=True)
    ap.add_argument("--outdir", default="/tmp/ladder")
    ap.add_argument("--max-iter", type=int, default=20)
    ap.add_argument("--wall-minutes", type=int, default=120)
    ap.add_argument("--iter-timeout-minutes", type=int, default=20)
    a = ap.parse_args()
    os.makedirs(a.outdir, exist_ok=True)
    device_mk = os.path.join(a.tree, "device/lenovo/spinel/device.mk")
    exclusions, seen_batches = [], set()
    start = time.time()
    stop = None
    # Deny list: every positive re-include already in device.mk is a
    # human decision. Parse BEFORE the loop appends any exclusions.
    positives, unresolved, scanned = [], [], []
    scan_files = []
    for d in DENY_SCAN_DIRS:
        scan_files += sorted(glob.glob(os.path.join(a.tree, d, "**", "*.mk"),
                                      recursive=True))
    for g in DENY_SCAN_GLOBS:
        scan_files += sorted(glob.glob(os.path.join(a.tree, g)))
    for path in scan_files:
        rel = os.path.relpath(path, a.tree)
        text = open(path, errors="replace").read()
        if "PRODUCT_SOURCE_ROOT_DIRS" not in text:
            continue
        scanned.append(rel)
        pos, unres = parse_positive_source_roots(text, rel)
        positives += pos
        unresolved += unres
    with open(os.path.join(a.outdir, "ladder-deny-list.txt"), "w") as f:
        f.write("# positive PRODUCT_SOURCE_ROOT_DIRS entries, product chain\n")
        f.write("# dependents covered by these are never auto-excluded\n")
        f.write(f"# files with assignments: {scanned}\n")
        for entry, source in sorted(set(positives)):
            f.write(f"{entry}\t# {source}\n")
        for entry, source in sorted(set(unresolved)):
            f.write(f"# UNRESOLVED (Make variable): {entry} in {source}\n")
    print(f"deny list: {len({e for e, _ in positives})} positive "
          f"re-includes from {scanned}, {len(set(unresolved))} unresolved",
          flush=True)
    if unresolved:
        stop = (2, "unresolved Make-variable positive "
                   f"PRODUCT_SOURCE_ROOT_DIRS entries {sorted(set(unresolved))}; "
                   "deny list incomplete, human decision")

    for it in (range(1, a.max_iter + 1) if stop is None else []):
        if time.time() - start > a.wall_minutes * 60:
            stop = (3, f"wall cap {a.wall_minutes}m before iter {it}"); break
        log = os.path.join(a.outdir, f"ladder-iter{it}.log")
        cmd = ("source build/envsetup.sh >/dev/null 2>&1; "
               "lunch lineage_spinel-bp4a-userdebug >/dev/null 2>&1; "
               "unset ALLOW_MISSING_DEPENDENCIES; "
               "GODEBUG=gctrace=1 m -j4 nothing")
        env = dict(os.environ, BUILD_USERNAME="root",
                   BUILD_HOSTNAME="htch-runtime")
        env.pop("ALLOW_MISSING_DEPENDENCIES", None)
        t0 = time.time()
        try:
            with open(log, "w") as f:
                rc = subprocess.run(["bash", "-c", cmd], cwd=a.tree, env=env,
                                    stdout=f, stderr=subprocess.STDOUT,
                                    timeout=a.iter_timeout_minutes * 60).returncode
        except subprocess.TimeoutExpired:
            stop = (3, f"iter {it} exceeded {a.iter_timeout_minutes}m"); break
        text = open(log, errors="replace").read()
        errs = ERR_RE.findall(text)
        with open(os.path.join(a.outdir, f"ladder-iter{it}-errors.txt"), "w") as f:
            for bp, mod, dep in errs:
                ok, reason = classify(bp, positives)
                f.write(f"{bp}\t{mod}\t{dep}\tauto_excludable={ok}\t{reason}\n")
        print(f"iter {it}: rc={rc} {time.time()-t0:.0f}s errors={len(errs)}",
              flush=True)
        if rc == 0:
            stop = (0, f"strict analysis PASSED at iter {it}"); break
        if not errs:
            stop = (2, f"iter {it}: failure with no parseable undefined/"
                       f"skipped errors; human reads {log}"); break
        batch = tuple(sorted({bp for bp, _, _ in errs}))
        if batch in seen_batches:
            stop = (2, f"iter {it}: same dependent batch repeated, "
                       f"exclusions not taking effect: {batch}"); break
        seen_batches.add(batch)
        non_test = [(bp, classify(bp, positives)[1]) for bp in batch
                    if not is_test_only(bp, positives)]
        if non_test:
            stop = (2, f"iter {it}: NON-TEST/human-decision dependent(s), "
                       f"nothing auto-excluded from this batch: {non_test}")
            break
        new = [bp for bp in batch if f"-{bp}" not in exclusions]
        if not new:
            stop = (2, f"iter {it}: no new exclusions, no progress"); break
        with open(device_mk, "a") as f:
            f.write("\n# strict-ladder auto-exclusion iter %d (test-only)\n" % it)
            for bp in new:
                f.write(f"PRODUCT_SOURCE_ROOT_DIRS += -{bp}\n")
                exclusions.append(f"-{bp}")
        print(f"iter {it}: excluded {new}", flush=True)
    else:
        if stop is None:
            stop = (3, f"iteration cap {a.max_iter} hit")

    code, reason = stop
    with open(os.path.join(a.outdir, "ladder-exclusions.txt"), "w") as f:
        for e in exclusions:
            f.write(f"PRODUCT_SOURCE_ROOT_DIRS += {e}\n")
    with open(os.path.join(a.outdir, "ladder-summary.txt"), "w") as f:
        f.write(f"stop_code={code}\nreason={reason}\n"
                f"exclusions={len(exclusions)}\n"
                f"deny_list_positives={len({e for e, _ in positives})}\n"
                f"deny_list_unresolved={len(set(unresolved))}\n"
                f"wall_seconds={time.time()-start:.0f}\n")
    print("LADDER STOP:", reason, flush=True)
    print("cumulative exclusions:", exclusions, flush=True)
    return code

if __name__ == "__main__":
    sys.exit(main())
