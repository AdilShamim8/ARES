#!/usr/bin/env python3
"""Check every http(s) link and relative Markdown link in the repository.

Usage: python3 tools/check_links.py [--skip-remote]
Relative links and local anchors are checked structurally; remote URLs are
checked with HEAD (GET fallback). Exits nonzero on any failure.
"""

import concurrent.futures
import re
import socket
import ssl
import sys
import urllib.request
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
SKIP_REMOTE = "--skip-remote" in sys.argv
LINK = re.compile(r"\[[^\]]*\]\(([^\s)]+)[^)]*\)")


def collect_md_links():
    found = []
    for md in REPO.rglob("*.md"):
        if ".git" in md.parts:
            continue
        text = md.read_text(encoding="utf-8", errors="replace")
        for target in LINK.findall(text):
            found.append((md.relative_to(REPO), target))
    return found


def check_local(target):
    path = target.split("#")[0]
    if not path:
        return True, "anchor-only"
    resolved = (REPO / path).resolve()
    if resolved.exists():
        return True, "ok"
    return False, f"missing file: {path}"


def check_remote(url, timeout=15):
    if SKIP_REMOTE:
        return True, "skipped"
    try:
        req = urllib.request.Request(url, method="HEAD",
                                     headers={"User-Agent": "Mozilla/5.0 (link checker)"})
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return True, f"HTTP {resp.status}"
    except Exception:
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (link checker)"})
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return True, f"HTTP {resp.status} (GET)"
        except Exception as exc:
            return False, str(exc)[:120]


def main():
    links = collect_md_links()
    local, remote = [], {}
    for src, target in links:
        if target.startswith(("http://", "https://")):
            remote.setdefault(target, []).append(str(src))
        else:
            local.append((src, target))
    failures = 0
    for src, target in local:
        ok, why = check_local(target)
        if not ok:
            failures += 1
            print(f"LOCAL  FAIL {src} -> {target} ({why})")
    print(f"local links checked: {len(local)}")
    print(f"remote urls unique: {len(remote)}; remote checking "
          f"{'SKIPPED' if SKIP_REMOTE else 'enabled'}")
    if not SKIP_REMOTE and remote:
        def probe(pair):
            url, srcs = pair
            ok, why = check_remote(url)
            return url, srcs, ok, why
        with concurrent.futures.ThreadPoolExecutor(max_workers=16) as ex:
            for url, srcs, ok, why in ex.map(probe, list(remote.items())):
                if not ok:
                    failures += 1
                    print(f"REMOTE FAIL {url} ({why}) first seen in {srcs[0]}")
        print("remote check done")
    print(f"{'FAILURES: ' + str(failures) if failures else 'ALL LINKS OK'}")
    sys.exit(1 if failures else 0)


if __name__ == "__main__":
    main()
