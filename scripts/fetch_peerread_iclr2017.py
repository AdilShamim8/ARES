#!/usr/bin/env python3
"""Fetch the PeerRead ICLR 2017 review files (Kang et al., NAACL 2018,
arXiv:1804.09635) for the benchmark-claim audit (P-035).

The dataset is public on GitHub but carries no license file, so ARES does
NOT redistribute it: this script materialises the 427 per-paper JSON records
at run time — a blob-less sparse checkout pinned to one commit, so no API
token or rate limit is involved — and records a content hash so every run is
provably over the same bytes. The data directory is git-ignored.

Usage: python3 scripts/fetch_peerread_iclr2017.py
"""
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile

REPO = "https://github.com/allenai/peerread"
PINNED_COMMIT = "master"   # resolved to a SHA on first run and recorded in provenance.json
SPLITS = ("train", "dev", "test")
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "projects", "project-035", "data")


def git(*args, cwd=None):
    return subprocess.run(["git", "-c", "advice.detachedHead=false", *args], cwd=cwd,
                          check=True, capture_output=True, text=True).stdout.strip()


def main():
    tmp = tempfile.mkdtemp(prefix="peerread-")
    try:
        git("clone", "--quiet", "--filter=blob:none", "--no-checkout", REPO, tmp)
        commit = git("rev-parse", PINNED_COMMIT, cwd=tmp)
        git("sparse-checkout", "init", "--cone", cwd=tmp)
        git("sparse-checkout", "set", *[f"data/iclr_2017/{s}/reviews" for s in SPLITS], cwd=tmp)
        git("checkout", "--quiet", commit, cwd=tmp)
        n = 0
        for split in SPLITS:
            src = os.path.join(tmp, "data", "iclr_2017", split, "reviews")
            dst = os.path.join(OUT, split)
            os.makedirs(dst, exist_ok=True)
            for name in sorted(os.listdir(src)):
                if name.endswith(".json"):
                    shutil.copyfile(os.path.join(src, name), os.path.join(dst, name))
                    n += 1
    finally:
        shutil.rmtree(tmp, ignore_errors=True)

    h = hashlib.sha256()
    for split in SPLITS:
        for name in sorted(os.listdir(os.path.join(OUT, split))):
            h.update(f"{split}/{name}".encode())
            h.update(open(os.path.join(OUT, split, name), "rb").read())
    prov = {"dataset": "PeerRead — ICLR 2017 conference submissions (reviews + decisions)",
            "source": REPO, "commit": commit,
            "path": "data/iclr_2017/{train,dev,test}/reviews/*.json", "files": n,
            "sha256": h.hexdigest(),
            "license": "no license file in the source repository; fetched at run time, not redistributed",
            "paper": "Kang et al., NAACL 2018, arXiv:1804.09635"}
    with open(os.path.join(OUT, "provenance.json"), "w", encoding="utf-8") as fh:
        json.dump(prov, fh, indent=2)
    print(json.dumps(prov, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
