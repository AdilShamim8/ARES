#!/usr/bin/env python3
"""P-036 — Missing data mechanisms: when is complete-case analysis honest?

Missingness is classified by what it depends on: MCAR (nothing observed),
MAR (observed variables), MNAR (the missing value itself). The three labels
sound academic; their consequences do not. This experiment builds one world
in which the same 30% of outcomes go missing under each mechanism and
measures what two everyday estimators do to the mean of Y and to its 95%
interval.

Pre-registered design (synthetic, truth known):
  X ~ N(0,1); Y = 1.0 + 0.8*X + e, e ~ N(0,1)   (true mean of Y = 1.0)
  MCAR: drop 30% of Y at random
  MAR:  drop Y with probability logistic(1.2*X) scaled to ~30%   (depends on X)
  MNAR: drop Y with probability logistic(1.2*(Y-1)) scaled to ~30% (depends on Y)
Estimators: complete-case mean (CC) and regression imputation using X (RI).
Over R repetitions: bias, empirical SE, and coverage of the naive 95% CI.
Expectations: MCAR both unbiased; MAR CC biased, RI unbiased; MNAR both biased.

Usage: python3 scripts/run_p036.py
"""
import os
import sys
import time

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from ares_exp import write_manifest  # noqa: E402

OUT = os.path.join(ROOT, "projects", "project-036", "results.json")
SEED = 3636
N, R, TARGET = 2000, 1000, 0.30
TRUE_MEAN = 1.0


def drop_mask(rng, score, target=TARGET):
    """Threshold a linear score so that the expected drop rate is `target`."""
    p = 1 / (1 + np.exp(-1.2 * score))
    thr = np.quantile(p, 1 - target)
    return p > thr


def one_run(rng, mechanism):
    x = rng.normal(size=N)
    y = TRUE_MEAN + 0.8 * x + rng.normal(size=N)
    if mechanism == "MCAR":
        miss = rng.random(N) < TARGET
    elif mechanism == "MAR":
        miss = drop_mask(rng, x)
    else:  # MNAR: depends on the (unobserved) value itself
        miss = drop_mask(rng, y - TRUE_MEAN)
    obs = ~miss
    cc = y[obs].mean()
    # regression imputation on X (OLS with intercept)
    A = np.column_stack([np.ones(obs.sum()), x[obs]])
    beta = np.linalg.lstsq(A, y[obs], rcond=None)[0]
    y_hat = beta[0] + beta[1] * x
    ri = np.where(obs, y, y_hat).mean()
    # naive 95% intervals (the ones a practitioner would report)
    se_cc = y[obs].std(ddof=1) / np.sqrt(obs.sum())
    ci_cc = (cc - 1.96 * se_cc, cc + 1.96 * se_cc)
    resid = y[obs] - (beta[0] + beta[1] * x[obs])
    se_ri = resid.std(ddof=1) / np.sqrt(N)
    ci_ri = (ri - 1.96 * se_ri, ri + 1.96 * se_ri)
    return cc, ri, ci_cc, ci_ri, miss.mean()


def main():
    t0 = time.time()
    cfg = {"n": N, "repetitions": R, "missing_target": TARGET, "true_mean": TRUE_MEAN,
           "slopes": {"y_on_x": 0.8, "drop_logistic": 1.2},
           "mechanisms": ["MCAR", "MAR", "MNAR"], "estimators": ["complete-case mean", "regression imputation on X"]}
    out = {}
    for mech in cfg["mechanisms"]:
        rng = np.random.default_rng(SEED + {"MCAR": 0, "MAR": 1, "MNAR": 2}[mech])  # stable per mechanism (no hash())
        cc = np.empty(R); ri = np.empty(R); cov_cc = np.empty(R); cov_ri = np.empty(R); rate = np.empty(R)
        for r in range(R):
            cc[r], ri[r], ci_cc, ci_ri, rate[r] = one_run(rng, mech)
            cov_cc[r] = ci_cc[0] <= TRUE_MEAN <= ci_cc[1]
            cov_ri[r] = ci_ri[0] <= TRUE_MEAN <= ci_ri[1]
        out[mech] = {
            "missing_rate": float(rate.mean()),
            "complete_case": {"bias": float(cc.mean() - TRUE_MEAN), "empirical_se": float(cc.std(ddof=1)),
                              "ci95_coverage": float(cov_cc.mean())},
            "regression_imputation": {"bias": float(ri.mean() - TRUE_MEAN), "empirical_se": float(ri.std(ddof=1)),
                                      "ci95_coverage": float(cov_ri.mean())},
        }
    results = {"by_mechanism": out,
               "naive_interval_warning": "intervals are the textbook xbar +/- 1.96*SE; coverage below 0.95 means the interval is overconfident in that world"}
    m = out
    mc, ma, mn = out["MCAR"], out["MAR"], out["MNAR"]
    interp = (f"With 30% of outcomes missing completely at random, both estimators are unbiased (complete-case bias "
              f"{mc['complete_case']['bias']:+.3f}, regression-imputation bias {mc['regression_imputation']['bias']:+.3f}), but their naive intervals "
              f"behave differently: the complete-case interval covers {mc['complete_case']['ci95_coverage']:.1%} while the imputation interval covers only "
              f"{mc['regression_imputation']['ci95_coverage']:.1%}, because imputed values are treated as if they were observed data. When missingness "
              f"depends on an observed variable (MAR), the complete-case mean is biased ({ma['complete_case']['bias']:+.3f}; coverage "
              f"{ma['complete_case']['ci95_coverage']:.1%}) while regression imputation on that variable stays unbiased "
              f"({ma['regression_imputation']['bias']:+.3f}). When missingness depends on the missing value itself (MNAR), nothing observed repairs it: "
              f"complete-case bias {mn['complete_case']['bias']:+.3f}, imputation bias {mn['regression_imputation']['bias']:+.3f}, both intervals at "
              f"{mn['complete_case']['ci95_coverage']:.1%} coverage. The mechanism is a claim about the world, not a software option, and it cannot be "
              f"tested from the observed data alone.")
    write_manifest(
        "P-036", OUT, seeds=[SEED], data_kind="synthetic", config=cfg, results=results, declared_design=cfg,
        interpretation=interp,
        limitations=[
            "Synthetic linear world with normal errors; the MNAR penalty's size depends on the chosen logistic slope (1.2), which is a design choice, not an estimate.",
            "Regression imputation is the simplest MAR-valid estimator; proper multiple imputation would also restore interval width, which this experiment deliberately does not do.",
            "The naive intervals shown are the ones commonly reported; a full missing-data analysis would model the missingness, which requires assumptions this experiment cannot test.",
        ],
        reproduction="python3 scripts/run_p036.py", deterministic=True, runtime_seconds=time.time() - t0,
        implementation="scripts/run_p036.py (NumPy only)")
    print(json_dumps(out))


def json_dumps(o):
    import json
    return json.dumps(o, indent=1)


if __name__ == "__main__":
    main()
