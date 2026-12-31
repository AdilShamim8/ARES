#!/usr/bin/env python3
"""Force-test the link checker's verdict policy.

The checker decides what counts as a dead link. Every relaxation of that
policy has to be shown, by construction, to (a) excuse the failure class it
targets and (b) still fail every failure class it must not excuse. This suite
drives `check_remote` with a stubbed network so each verdict path is
deterministic; nothing here depends on the real network.

Run: python3 tests/test_link_checker.py
"""
import importlib.util
import io
import os
import sys
import time
import urllib.error

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
spec = importlib.util.spec_from_file_location("cl", os.path.join(REPO, "tools", "check_links.py"))
cl = importlib.util.module_from_spec(spec)
spec.loader.exec_module(cl)

LIVE_DOI = "https://doi.org/10.1038/nbt.3117"
REAL_PROBE = cl.probe


class Resp(io.BytesIO):
    status = 200


def run(probe_result, url, crossref=None, wayback=None):
    """(bad, blocked) for one URL under a fully stubbed network."""
    cl.probe = lambda u, _attempt=0: probe_result
    cl.crossref_registered = lambda u: crossref
    cl.wayback_has_snapshot = lambda u: wayback

    def fake_urlopen(req, timeout=None):
        method = getattr(req, "method", None) or "GET"
        full = req.full_url if hasattr(req, "full_url") else str(req)
        if "web.archive.org" in full:
            if wayback is False:
                raise urllib.error.URLError("no snapshot")
            return Resp(b"snapshot")
        if method == "GET" and probe_result[0] == 200:
            return Resp(b"ok")
        raise urllib.error.HTTPError(full, probe_result[0] or 503, probe_result[1] or "x", {}, None)

    cl.urllib.request.urlopen = fake_urlopen
    return cl.check_remote([url])


def main():
    fails = []

    def expect(label, got, want_bad, blocked_contains=None):
        bad, blocked = got
        ok = len(bad) == want_bad and (blocked_contains is None or any(blocked_contains in b for b in blocked))
        print(("PASS " if ok else "FAIL ") + label)
        if not ok:
            fails.append(label)
            print("   bad:", bad, "| blocked:", blocked)

    # (a) the failure class the new policy excuses: the resolver, not the DOI, is down
    expect("doi.org unhealthy + Crossref registered => not a failure",
           run((503, "Backend is unhealthy"), LIVE_DOI, crossref=True), 0, "Crossref confirms the DOI is registered")
    expect("doi.org 502 + Crossref registered => not a failure",
           run((502, "Bad Gateway"), LIVE_DOI, crossref=True), 0, "Crossref confirms the DOI is registered")

    # (b) everything that must still fail
    expect("doi.org unhealthy + Crossref: no such DOI => FAIL",
           run((503, "Backend is unhealthy"), LIVE_DOI, crossref=False), 1)
    expect("doi.org unhealthy + Crossref unreachable => FAIL (nothing weakened)",
           run((503, "Backend is unhealthy"), LIVE_DOI, crossref=None), 1)
    expect("plain 404 on a non-cloak domain => FAIL",
           run((404, "Not Found"), "https://example.org/missing"), 1)
    expect("persistent 5xx on a non-doi URL => FAIL",
           run((503, "Service Unavailable"), "https://example.org/x"), 1)
    expect("cloak-domain 404 with Wayback snapshot => blocked, not a failure",
           run((404, "Not Found"), "https://www.fda.gov/about-fda/fda-organization", wayback=True), 0,
         "Wayback corroborates live")
    expect("cloak-domain 404 with no snapshot => FAIL",
           run((404, "Not Found"), "https://www.fda.gov/never-existed", wayback=False), 1)
    expect("403 bot-wall => blocked, not a failure",
           run((403, "Forbidden"), "https://example.org/walled"), 0, "bot-wall")
    expect("timeout + Wayback snapshot => blocked, not a failure",
           run((None, "timed out"), "https://example.org/slow", wayback=True), 0, "not evidence of death")
    expect("timeout + no Wayback snapshot => FAIL",
           run((None, "timed out"), "https://example.org/slow", wayback=False), 1)
    expect("timeout + Wayback unreachable => FAIL",
           run((None, "timed out"), "https://example.org/slow", wayback=None), 1)
    expect("200 => nothing reported", run((200, None), "https://example.org/ok"), 0)

    # retry policy: transient statuses retried 3 times; a 404 never is.
    # (restore the real probe first: run() replaced the module global that the
    # real probe recurses through.)
    cl.probe = REAL_PROBE
    attempts = {"n": 0}

    def always(status, reason):
        def f(req, timeout=None):
            attempts["n"] += 1
            raise urllib.error.HTTPError(req.full_url, status, reason, {}, None)
        return f

    real_sleep, real_urlopen = time.sleep, cl.urllib.request.urlopen
    time.sleep = lambda s: None
    try:
        cl.urllib.request.urlopen = always(503, "Backend is unhealthy")
        attempts["n"] = 0
        REAL_PROBE(LIVE_DOI)
        print(("PASS " if attempts["n"] == 4 else "FAIL ") + f"5xx retried three times (attempts: {attempts['n']})")
        if attempts["n"] != 4:
            fails.append("5xx retry count")
        cl.urllib.request.urlopen = always(404, "Not Found")
        attempts["n"] = 0
        REAL_PROBE(LIVE_DOI)
        print(("PASS " if attempts["n"] == 1 else "FAIL ") + f"404 never retried (attempts: {attempts['n']})")
        if attempts["n"] != 1:
            fails.append("404 retry count")
    finally:
        time.sleep, cl.urllib.request.urlopen = real_sleep, real_urlopen

    if fails:
        print(f"link-checker policy: {len(fails)} FAILURE(S): {fails}")
        sys.exit(1)
    print("link-checker policy PASS: every verdict path behaves as documented")


if __name__ == "__main__":
    main()
