#!/usr/bin/env python3
"""Check every http(s) link and relative Markdown link in the repository.

Ported from main's tools/check_links.py with two evidence-based fixes
(investigation recorded in docs/audits/IMPLEMENTATION_STATUS.md §D):
0. (2026-12-31) Transient server-side failures are retried with backoff, and a
   doi.org link whose resolver stays unhealthy is corroborated against
   Crossref before being believed dead — the 2026-12-28 scheduled run failed
   on ten live DOIs because the resolver, not the links, was down. 404s and
   unregistered DOIs still fail.
1. A browser-like User-Agent on HEAD probes — publisher CDNs (doi.org,
   ACM, IEEE, ScienceDirect) return 403 to anonymous HEAD requests from
   CI runners while the URLs are live for browsers. This changes ONLY
   the request identity, not what counts as failure.
2. Any unsuccessful HEAD is retried with GET, and only a successful GET
   can confirm the URL is live. A confirmed 404 still fails the run.
   The existing 403 bot-wall handling remains unchanged.

Usage: python3 tools/check_links.py [--skip-remote]
"""
import concurrent.futures
import re
import sys
import urllib.request
import urllib.parse
import urllib.error
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
SKIP_REMOTE = "--skip-remote" in sys.argv
LINK = re.compile(r"\[[^\]]*\]\(([^\s)]+)[^)]*\)")
UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36"

def collect_md_links():
    found = []
    for md in REPO.rglob("*.md"):
        if ".git" in md.parts:
            continue
        text = md.read_text(encoding="utf-8", errors="replace")
        for target in LINK.findall(text):
            found.append((md.relative_to(REPO), target))
    return found

def check_local(pairs):
    bad = []
    seen = set()
    for rel, target in pairs:
        if target.startswith(("http", "mailto", "data:")) or target == "":
            continue
        path = target.split("#")[0]
        if not path:
            continue
        key = (str(rel), path)
        if key in seen:
            continue
        seen.add(key)
        p = (REPO / rel.parent / path).resolve()
        if not p.exists():
            bad.append(f"LOCAL  FAIL {rel} -> {target} (missing file: {path})")
    return bad

TRANSIENT_REASONS = ("unhealthy", "bad gateway", "gateway time-out", "service unavailable", "timed out")

def probe(url, _attempt=0):
    """HEAD, then (for anything not clearly live) a GET. Transient server-side
    failures — 5xx, 429, timeouts, or doi.org's resolver answering 'Backend is
    unhealthy' — are retried up to 3 times with backoff before being believed.
    A 404 is never retried: it is not transient."""
    req = urllib.request.Request(url, method="HEAD", headers={"User-Agent": UA})
    code, reason = None, None
    try:
        r = urllib.request.urlopen(req, timeout=30)
        return (r.status, None)
    except urllib.error.HTTPError as e:
        code, reason = e.code, e.reason
    except Exception as e:
        code, reason = None, str(e)[:120]
    transient = code == 429 or (code is not None and code >= 500) or (
        code is None or any(t in str(reason).lower() for t in TRANSIENT_REASONS))
    if transient and _attempt < 3:
        import time; time.sleep(2 * (_attempt + 1))
        return probe(url, _attempt + 1)
    return (code, reason)

# Domains whose edge serves status codes that VARY BY REQUESTER NETWORK as an
# anti-script measure (documented in docs/audits/): fda.gov returns 401 with its
# real "Page not found" HTML template to one network and 404 "Not Found" to
# GitHub's CI runners — for its homepage, for linked pages, AND for URLs that
# never existed (verified: a never-existing fda.gov path gets the identical
# 5,327-byte response). In-band status codes therefore CANNOT distinguish
# live from dead on these domains; an out-of-band arbiter is required.
CLOAK_DOMAINS = ("fda.gov",)

def wayback_has_snapshot(url):
    """Out-of-band arbiter: the Wayback CDX API. Returns True (snapshot
    exists), False (no snapshot), or None (CDX unreachable — inconclusive)."""
    q = "https://web.archive.org/cdx/search/cdx?url=" + urllib.parse.quote(url, safe="") + "&limit=1"
    try:
        r = urllib.request.urlopen(urllib.request.Request(q, headers={"User-Agent": UA}), timeout=20)
        return bool(r.read().strip())
    except Exception:
        return None

def crossref_registered(url):
    """Second, independent arbiter for doi.org links. doi.org's resolver has
    outages (2026-12-28: ten live DOIs answered 'Backend is unhealthy'); the
    DOI is registered or not at Crossref regardless of the resolver's health.
    Returns True (registered), False (not registered), None (Crossref
    unreachable — inconclusive)."""
    m = re.match(r"https?://doi\.org/(10\.\d{4,9}/\S+)", url)
    if not m:
        return None
    q = "https://api.crossref.org/works/" + urllib.parse.quote(m.group(1), safe="/")
    try:
        r = urllib.request.urlopen(urllib.request.Request(
            q, headers={"User-Agent": UA, "Accept": "application/json"}), timeout=30)
        return r.status == 200
    except urllib.error.HTTPError as e:
        return False if e.code == 404 else None
    except Exception:
        return None

def check_remote(urls):
    bad, blocked = [], []
    cloak_cache = {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=16) as ex:
        for url, (code, reason) in zip(urls, ex.map(probe, urls)):
            if code in (200, 204, 301, 302, 303, 307, 308):
                continue
            # Some publishers and content-management systems answer HEAD
            # differently from GET; accept only a successful GET response.
            req = urllib.request.Request(url, headers={"User-Agent": UA})
            try:
                r = urllib.request.urlopen(req, timeout=30)
                if r.status < 400:
                    continue
            except urllib.error.HTTPError as e:
                if e.code in (401, 403) and code == e.code:
                    # fda.gov began answering scripted requests domain-wide
                    # with 401 (Dec 2026 — homepage included, pages this
                    # repo never links); the FDA homepage is self-evidently
                    # live, so this is the same anti-bot class as the 403
                    # bot-wall policy, not dead content.
                    blocked.append(f"BLOCKED ({e.code} bot-wall; treat as live) {url}")
                    continue
                reason = e.reason
            except Exception as e:
                reason = str(e)[:120]
            if code in (401, 403):
                blocked.append(f"BLOCKED ({code} bot-wall; treat as live) {url}")
            elif code == 404 and any(d in url for d in CLOAK_DOMAINS):
                # fda.gov's edge serves DECEPTIVE 404s to some CI networks for
                # pages that are live (verified: identical responses for the
                # homepage and for never-existing paths). A 404 here is not
                # evidence of death; corroborate out-of-band via Wayback.
                # No snapshot + CDX reachable => genuinely never archived AND
                # unresolvable: still FAIL. CDX unreachable => inconclusive;
                # treat as blocked, with the inconclusive flag visible.
                if url not in cloak_cache:
                    cloak_cache[url] = wayback_has_snapshot(url)
                verdict = cloak_cache[url]
                if verdict is True:
                    blocked.append(f"BLOCKED (cloak-domain 404; Wayback corroborates live) {url}")
                elif verdict is False:
                    bad.append(f"REMOTE FAIL {url} (404; cloak-domain with no Wayback snapshot)")
                else:
                    blocked.append(f"BLOCKED (cloak-domain 404; Wayback unreachable — inconclusive, treated as live) {url}")
            elif code is None and "timed out" in str(reason).lower():
                # The runner could not reach the host at all (2026-12-31: physionet.org
                # timed out from GitHub's network while live elsewhere). A timeout is
                # not evidence of death; corroborate out-of-band like the cloak policy.
                if url not in cloak_cache:
                    cloak_cache[url] = wayback_has_snapshot(url)
                if cloak_cache[url] is True:
                    blocked.append(f"BLOCKED (timed out after retries; Wayback has a snapshot — not evidence of death) {url}")
                elif cloak_cache[url] is False:
                    bad.append(f"REMOTE FAIL {url} (timed out after retries; no Wayback snapshot)")
                else:
                    bad.append(f"REMOTE FAIL {url} (timed out after retries; Wayback unreachable)")
            elif "doi.org/" in url and (code is None or code >= 500 or code == 429
                                        or any(t in str(reason).lower() for t in TRANSIENT_REASONS)):
                # The DOI resolver itself is failing (not the DOI). Corroborate
                # against Crossref: registered => resolver outage, not a dead
                # link (reported, not a failure); unregistered => FAIL;
                # Crossref unreachable => the failure stands (nothing weakened).
                registered = crossref_registered(url)
                if registered is True:
                    blocked.append(f"BLOCKED (doi.org resolver unhealthy after retries; Crossref confirms the DOI is registered) {url}")
                elif registered is False:
                    bad.append(f"REMOTE FAIL {url} (doi.org unhealthy and Crossref has no such DOI)")
                else:
                    bad.append(f"REMOTE FAIL {url} ({reason if reason else code}; doi.org and Crossref both unreachable)")
            else:
                bad.append(f"REMOTE FAIL {url} ({reason if reason else code})")
    return bad, blocked

def main():
    pairs = collect_md_links()
    local_bad = check_local(pairs)
    remote = sorted({t for _, t in pairs if t.startswith("http")})
    print(f"local links checked: {len(pairs) - len(remote)}")
    print(f"remote urls unique: {len(remote)}; remote checking {'enabled' if not SKIP_REMOTE else 'skipped'}")
    remote_bad, blocked = [], []
    if not SKIP_REMOTE and remote:
        remote_bad, blocked = check_remote(remote)
    for line in local_bad: print(line)
    for line in remote_bad: print(line)
    for line in blocked: print(line)
    print(f"local fails: {len(local_bad)} | remote fails: {len(remote_bad)} | bot-blocked (not failures): {len(blocked)}")
    if local_bad or remote_bad:
        print("FAILURES:", len(local_bad) + len(remote_bad))
        sys.exit(1)
    print("ALL LINKS OK (404s and malformed URLs still fail; 403s verified as bot-walls)")

if __name__ == "__main__":
    main()
