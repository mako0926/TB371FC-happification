#!/usr/bin/env python3
"""Placeholder-delivery guard (prep only, 2026-12-26).

Verifies a MANIFEST.sha256 (lines: "<sha256>  <size>  <relpath>") against a
tree root before any compile start. Fails (exit 2) on: malformed/duplicate
entries, absolute or escaping paths, missing file, size mismatch, sha256
mismatch, or all-zero head (zero-filled placeholder not yet replaced).
Logs counts only -- never per-file hashes/paths of proprietary blobs,
except a single failing relpath count summary. No network, no deletion.
Expected-count check via --expect N (e.g. 2602) when given.
"""
import argparse, hashlib, os, sys

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", required=True)
    ap.add_argument("--manifest", required=True)
    ap.add_argument("--expect", type=int, default=None)
    ap.add_argument("--expect-root", default=None, help="sha256 of sorted manifest lines")
    a = ap.parse_args()
    root = os.path.realpath(a.root)
    entries, seen = [], set()
    with open(a.manifest, "r", encoding="utf-8") as f:
        for i, line in enumerate(f, 1):
            line = line.rstrip("\n")
            if not line:
                continue
            parts = line.split("  ", 2)
            if len(parts) != 3 or len(parts[0]) != 64:
                print(f"FAIL malformed manifest line {i}"); return 2
            sha, size_s, rel = parts
            try:
                size = int(size_s); int(sha, 16)
            except ValueError:
                print(f"FAIL malformed manifest line {i}"); return 2
            if rel in seen:
                print("FAIL duplicate manifest entry"); return 2
            seen.add(rel)
            if os.path.isabs(rel) or rel.startswith("../") or "/../" in rel:
                print("FAIL escaping manifest path"); return 2
            entries.append((sha.lower(), size, rel))
    if [e[2] for e in entries] != sorted(e[2] for e in entries):
        print("FAIL manifest not sorted by relpath"); return 2
    root_hash = hashlib.sha256("".join(f"{sha}  {size}  {rel}\n" for sha, size, rel in entries).encode()).hexdigest()
    if a.expect_root is not None and root_hash != a.expect_root.lower():
        print("FAIL manifest root hash mismatch"); return 2
    if a.expect is not None and len(entries) != a.expect:
        print(f"FAIL count {len(entries)} != expected {a.expect}"); return 2
    bad = {"missing": 0, "size": 0, "sha": 0, "zero_head": 0}
    total = 0
    for sha, size, rel in entries:
        p = os.path.realpath(os.path.join(root, rel))
        if not p.startswith(root + os.sep) or not os.path.isfile(p):
            bad["missing"] += 1; continue
        if os.path.getsize(p) != size:
            bad["size"] += 1; continue
        h = hashlib.sha256(); head = b""
        with open(p, "rb") as fh:
            while True:
                chunk = fh.read(1 << 20)
                if not chunk:
                    break
                if not head:
                    head = chunk[:4096]
                h.update(chunk)
        if size > 0 and head and not any(head):
            bad["zero_head"] += 1; continue
        if h.hexdigest() != sha:
            bad["sha"] += 1; continue
        total += size
    if any(bad.values()):
        print(f"FAIL entries={len(entries)} bad={bad}"); return 2
    print(f"PASS entries={len(entries)} total_bytes={total} root={root_hash} bad={bad}")
    return 0

if __name__ == "__main__":
    sys.exit(main())
