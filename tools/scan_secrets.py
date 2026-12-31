#!/usr/bin/env python3
"""Secret scanning over every tracked file (CI gate).

The repository's integrity statement says it "contains no secrets". Until
2026-12-31 nothing checked that. This scanner reads every file git tracks
and fails on the shapes of live credentials — token prefixes, key material,
assigned secrets — with a self-test that proves each pattern fires.

Deliberately pattern-based (no network, no dependency): it cannot catch a
credential with no recognisable shape, and it is not a substitute for
GitHub's own secret scanning; it is the free, deterministic floor.

Usage: python3 tools/scan_secrets.py [--self-test]
"""
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PATTERNS = {
    "github_token": re.compile(r"\b(ghp|gho|ghu|ghs|ghr)_[A-Za-z0-9]{36}\b|\bgithub_pat_[A-Za-z0-9_]{22,}\b"),
    "aws_access_key": re.compile(r"\bAKIA[0-9A-Z]{16}\b"),
    "slack_token": re.compile(r"\bxox[baprs]-[0-9A-Za-z-]{10,}\b"),
    "private_key_block": re.compile(r"-----BEGIN (RSA |EC |OPENSSH |DSA )?PRIVATE KEY-----"),
    "openai_style_key": re.compile(r"\bsk-[A-Za-z0-9_-]{20,}\b"),
    "google_api_key": re.compile(r"\bAIza[0-9A-Za-z_-]{35}\b"),
    "assigned_secret": re.compile(
        r"(?i)\b(password|passwd|secret|api[_-]?key|access[_-]?token|client[_-]?secret)\b\s*[:=]\s*['\"][^'\"\s]{8,}['\"]"),
}
# Text that is ABOUT secrets (this scanner, its tests, documentation) is exempt
# by exact match so the exemption cannot hide a real credential.
ALLOWLIST = {
    "tools/scan_secrets.py", "tests/test_scan_secrets.py",
}
BINARY_SUFFIX = {".png", ".jpg", ".jpeg", ".gif", ".pdf", ".zip"}


def scan_text(text):
    hits = []
    for name, pat in PATTERNS.items():
        for m in pat.finditer(text):
            line = text.count("\n", 0, m.start()) + 1
            hits.append((name, line, m.group(0)[:6] + "…"))
    return hits


def tracked_files():
    out = subprocess.run(["git", "ls-files", "-z"], cwd=ROOT, capture_output=True, check=True).stdout
    return [p.decode() for p in out.split(b"\0") if p]


def self_test():
    samples = {
        "github_token": "token = ghp_" + "A" * 36,
        "aws_access_key": "AKIA" + "ABCDEFGHIJKLMNOPQRSTUVWXYZ"[:16],
        "slack_token": "xoxb-1234567890-abcdefghij",
        "private_key_block": "-----BEGIN RSA PRIVATE KEY-----",
        "openai_style_key": "sk-" + "a" * 24,
        "google_api_key": "AIza" + "a" * 35,
        "assigned_secret": 'API_KEY = "abcdefghijklmnop"',
    }
    bad = 0
    for name, sample in samples.items():
        names = {h[0] for h in scan_text(sample)}
        ok = name in names
        print(("PASS " if ok else "FAIL ") + f"detects {name}")
        bad += 0 if ok else 1
    clean = scan_text("the password field is required; set api_key in your env")
    print(("PASS " if not clean else "FAIL ") + "ignores prose that mentions secrets without values")
    bad += 0 if not clean else 1
    return bad


def main():
    if "--self-test" in sys.argv:
        sys.exit(1 if self_test() else 0)
    bad = self_test()
    findings = []
    for rel in tracked_files():
        if rel in ALLOWLIST or Path(rel).suffix.lower() in BINARY_SUFFIX:
            continue
        try:
            text = (ROOT / rel).read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        for name, line, shape in scan_text(text):
            findings.append(f"{rel}:{line}: {name} ({shape})")
    for f in findings:
        print("SECRET?", f)
    print(f"secret scan: {len(tracked_files())} tracked files, {len(findings)} finding(s)")
    sys.exit(1 if (findings or bad) else 0)


if __name__ == "__main__":
    main()
