#!/usr/bin/env python3
"""Shared research-experiment infrastructure for ARES (schema 2.0 manifests).

Every executed project writes a `results.json` manifest. Until 2026-12-31
those manifests were free-form: 25 of 31 shared one key set, six deviated,
seeds lived only as prose inside the `reproduction` string, and nothing
recorded the environment or the dataset identity. This module gives every
experiment the same envelope so a result can be checked, compared and
reproduced mechanically:

  experiment_id   stable identifier (e.g. "P-035")
  recorded        ISO date of the run that produced the numbers
  data_kind       "synthetic" | "real" — a declaration, never inferred
  seeds           list of integers actually consumed by the run
  environment     Python/NumPy versions, platform, CPU count
  dataset         provenance for real data: source, revision, hash, licence
  config          the design parameters, hashed (config_sha256) so two runs
                  can be shown to use identical settings
  deterministic   whether a rerun reproduces every recorded value

`write_manifest` rounds floats to a fixed number of significant digits so a
rerun on the same platform is byte-identical; wall-clock timing must be
passed via `runtime_seconds`, which is kept OUT of the hashed scientific
record (see `reproducible_view`) so that timing noise never breaks a
reproduction check.

Usage from an experiment script:
    from ares_exp import write_manifest
    write_manifest("P-035", out, seeds=[3535], data_kind="real",
                   dataset=provenance, config=cfg, deterministic=True)
"""
from __future__ import annotations

import datetime as _dt
import hashlib
import json
import math
import os
import platform
import sys

SCHEMA_VERSION = "2.0"
_FLOAT_SIG = 10  # significant digits kept for floats in the scientific record


def environment():
    env = {"python": sys.version.split()[0], "platform": platform.platform(),
           "machine": platform.machine(), "cpu_count": os.cpu_count()}
    try:
        import numpy
        env["numpy"] = numpy.__version__
    except Exception:  # numpy is optional for pure-Python experiments
        pass
    return env


def _round(obj):
    if isinstance(obj, float):
        if math.isnan(obj) or math.isinf(obj):
            return obj
        return float(f"{obj:.{_FLOAT_SIG}g}")
    if isinstance(obj, dict):
        return {str(k): _round(v) for k, v in obj.items()}
    if isinstance(obj, (list, tuple)):
        return [_round(v) for v in obj]
    if hasattr(obj, "item") and not isinstance(obj, (str, bytes)):
        return _round(obj.item())  # NumPy scalars
    return obj


def config_hash(cfg):
    return hashlib.sha256(json.dumps(_round(cfg), sort_keys=True).encode()).hexdigest()


def reproducible_view(manifest):
    """The part of a manifest a rerun must reproduce exactly: everything
    except the recording date and wall-clock timing."""
    view = {k: v for k, v in manifest.items() if k not in ("recorded", "runtime_seconds", "environment")}
    return json.dumps(_round(view), sort_keys=True, indent=1)


def write_manifest(experiment_id, out_path, *, seeds, data_kind, config, results,
                   declared_design, interpretation, limitations, reproduction,
                   dataset=None, deterministic=True, runtime_seconds=None,
                   implementation=None, extra=None):
    if data_kind not in ("synthetic", "real"):
        raise ValueError("data_kind must be 'synthetic' or 'real'")
    if data_kind == "real" and not dataset:
        raise ValueError("a real-data experiment must record dataset provenance")
    if not isinstance(seeds, (list, tuple)) or not all(isinstance(s, int) for s in seeds):
        raise ValueError("seeds must be a list of integers")
    manifest = {
        "schema_version": SCHEMA_VERSION,
        "experiment_id": experiment_id,
        "data_kind": data_kind,
        "recorded": _dt.date.today().isoformat(),
        "seeds": list(seeds),
        "environment": environment(),
        "dataset": dataset,
        "declared_design": _round(config),
        "config_sha256": config_hash(config),
        "executed_results": _round(results),
        "interpretation": interpretation,
        "limitations": limitations,
        "deterministic": bool(deterministic),
        "reproduction": reproduction,
    }
    if implementation:
        manifest["implementation"] = implementation
    if runtime_seconds is not None:
        manifest["runtime_seconds"] = round(float(runtime_seconds), 3)
    if extra:
        manifest.update(_round(extra))
    os.makedirs(os.path.dirname(os.path.abspath(out_path)), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as fh:
        json.dump(manifest, fh, indent=2, ensure_ascii=False)
        fh.write("\n")
    return manifest


def load_manifest(path):
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def compare_manifests(committed, rerun):
    """Compare the reproducible view of two manifests. Returns a list of
    differences (empty when the rerun reproduces the committed record)."""
    a, b = json.loads(reproducible_view(committed)), json.loads(reproducible_view(rerun))
    diffs = []

    def walk(x, y, path="$"):
        if isinstance(x, dict) and isinstance(y, dict):
            for k in sorted(set(x) | set(y)):
                if k not in x or k not in y:
                    diffs.append(f"{path}.{k}: only in {'rerun' if k not in x else 'committed'}")
                else:
                    walk(x[k], y[k], f"{path}.{k}")
        elif isinstance(x, list) and isinstance(y, list) and len(x) == len(y):
            for i, (p, q) in enumerate(zip(x, y)):
                walk(p, q, f"{path}[{i}]")
        elif x != y:
            diffs.append(f"{path}: committed={x!r} rerun={y!r}")

    walk(a, b)
    return diffs


def write_reproduction_record(project_dir, *, experiment_id, matched, diffs=None,
                              rerun_sha256=None, external_evidence_url=None, note=None):
    """Record the outcome of a reproduction attempt next to the manifest.
    `matched=True` with external evidence promotes the project to maturity 7;
    `matched=True` without it to maturity 6; `matched=False` is recorded
    honestly and changes nothing."""
    rec = {"experiment_id": experiment_id, "matched": bool(matched),
           "checked": _dt.date.today().isoformat(),
           "reproducible_view_sha256": rerun_sha256,
           "diffs": diffs or [], "external_evidence_url": external_evidence_url,
           "note": note}
    with open(os.path.join(project_dir, "reproduction.json"), "w", encoding="utf-8") as fh:
        json.dump(rec, fh, indent=2)
        fh.write("\n")
    return rec


if __name__ == "__main__":
    print(json.dumps(environment(), indent=1))
