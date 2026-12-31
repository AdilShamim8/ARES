#!/usr/bin/env python3
"""P-040 — How unreliable is a judgment? Position and verbosity bias in an
evaluator, measured.

Research-agent and LLM-judge evaluations compare outputs and assign scores.
Two well-documented biases make such judgments unstable: position bias (the
first-listed candidate is favoured) and verbosity bias (longer answers are
scored higher). This experiment measures how much of a measured 'improvement'
can be produced by each bias alone, and how many repetitions a comparison
needs before its sign is stable.

Pre-registered design (synthetic):
  Candidate pairs with true quality gap delta in {0.0, 0.1, 0.3} (A better).
  A judge scores each candidate: score = q + position_bonus*[listed first]
  + verbosity_bonus*length_z + noise, noise ~ N(0, sigma).
  Three judges: faithful (bonuses 0), position-biased (0.3), verbosity-biased
  (0.3 per sd of length; the 'improved' method merely lengthens output by 1 sd).
  Metrics: sign-flip rate under re-listing (A first vs B first) for delta=0;
  measured 'improvement' of a length-only change; probability that R repeated
  comparisons agree in sign with the truth, for R in {1, 3, 5, 10}.
Expectations: a position-biased judge flips about half the time on ties; a
verbosity-biased judge certifies a length-only change as an improvement;
sign stability grows roughly with sqrt(R).

Usage: python3 scripts/run_p040.py
"""
import os
import sys
import time

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from ares_exp import write_manifest  # noqa: E402

OUT = os.path.join(ROOT, "projects", "project-040", "results.json")
SEED, M, SIGMA = 4040, 4000, 0.2
JUDGES = {"faithful": (0.0, 0.0), "position_biased": (0.3, 0.0), "verbosity_biased": (0.0, 0.3)}


Q_SD = 0.3   # candidates in an evaluation are usually similar: per-candidate quality sd


def judge_scores(rng, delta, pos_bonus, ver_bonus, a_first, length_gap=0.0):
    """Return the M per-pair score gaps (A - B) for one judge configuration."""
    qa = rng.normal(0, Q_SD, M) + delta
    qb = rng.normal(0, Q_SD, M)
    sa = qa + (pos_bonus if a_first else 0) + ver_bonus * (length_gap / 2) + rng.normal(0, SIGMA, M)
    sb = qb + (0 if a_first else pos_bonus) + ver_bonus * (-length_gap / 2) + rng.normal(0, SIGMA, M)
    return sa - sb


def main():
    t0 = time.time()
    cfg = {"pairs": M, "true_gap_delta": [0.0, 0.1, 0.3], "noise_sd": SIGMA, "judges": {k: {"position": v[0], "verbosity": v[1]} for k, v in JUDGES.items()},
           "length_only_change_sd": 1.0, "repetitions": [1, 3, 5, 10]}
    out = {}
    for name, (pb, vb) in JUDGES.items():
        rng = np.random.default_rng(SEED + int(pb * 10) + int(vb * 100))
        # 1. the same true tie, judged with A listed first and with B listed first
        d_af = judge_scores(rng, 0.0, pb, vb, True)
        d_bf = judge_scores(rng, 0.0, pb, vb, False)
        p_a_first, p_b_first = float(np.mean(d_af > 0)), float(np.mean(d_bf > 0))
        # and a true gap of 0.3 in A's favour
        g_af = judge_scores(rng, 0.3, pb, vb, True); g_bf = judge_scores(rng, 0.3, pb, vb, False)
        # 2. a length-only 'improvement' (A is 1 sd longer, same quality)
        d_len = judge_scores(rng, 0.0, pb, vb, True, length_gap=1.0)
        certifies = float(np.mean(d_len > 0))
        stab = {}
        for delta in (0.1, 0.3):
            d = judge_scores(rng, delta, pb, vb, True)        # M single comparisons
            for R in (1, 3, 5, 10):
                grouped = d[: (M // R) * R].reshape(-1, R).mean(1)  # average of R comparisons
                stab[f"delta{delta}_R{R}"] = float(np.mean(grouped > 0))
        out[name] = {"tie_p_a_wins_when_a_listed_first": p_a_first,
                     "tie_p_a_wins_when_b_listed_first": p_b_first,
                     "tie_order_swing": p_a_first - p_b_first,
                     "true_gap_0.3_p_a_wins_by_order": [float(np.mean(g_af > 0)), float(np.mean(g_bf > 0))],
                     "fraction_certifying_length_only_change_as_improvement": certifies,
                     "mean_score_gap_for_length_only_change": float(d_len.mean()),
                     "sign_agreement_with_truth": stab}
    results = {"by_judge": out}
    f, p, v = out["faithful"], out["position_biased"], out["verbosity_biased"]
    interp = (f"On pairs of exactly equal quality, a position-biased judge picks whichever candidate is listed first "
              f"{p['tie_p_a_wins_when_a_listed_first']:.0%} of the time when A is first and {p['tie_p_a_wins_when_b_listed_first']:.0%} when B is "
              f"first — an order swing of {p['tie_order_swing']:.0%}; the faithful judge's swing is {f['tie_order_swing']:.0%}. Even when A is truly "
              f"better by 0.3, the biased judge's verdict follows the listing order (A wins {p['true_gap_0.3_p_a_wins_by_order'][0]:.0%} vs "
              f"{p['true_gap_0.3_p_a_wins_by_order'][1]:.0%}). A change that only makes the answer longer is certified as an improvement "
              f"{v['fraction_certifying_length_only_change_as_improvement']:.0%} of the time by the verbosity-biased judge (mean gap "
              f"{v['mean_score_gap_for_length_only_change']:+.2f}) and {f['fraction_certifying_length_only_change_as_improvement']:.0%} by the "
              f"faithful one. For a true gap of 0.1 the faithful judge's single comparisons get the sign right "
              f"{f['sign_agreement_with_truth']['delta0.1_R1']:.0%} of the time; averaging 10 comparisons raises this to "
              f"{f['sign_agreement_with_truth']['delta0.1_R10']:.0%}. Note the trap: computed with A always listed first, the position-biased judge "
              f"looks MORE reliable ({p['sign_agreement_with_truth']['delta0.1_R10']:.0%} at ten repetitions), because its bias happens to point "
              f"the same way as the hypothesis. Randomising order, controlling length and repeating are not decorations: they are what turns a "
              f"judgment into a measurement.")
    write_manifest(
        "P-040", OUT, seeds=[SEED], data_kind="synthetic", config=cfg, results=results, declared_design=cfg,
        interpretation=interp,
        limitations=["A linear additive judge model; real judges' biases interact with content in ways this cannot represent.",
                     "Noise sd 0.25 is a design choice; the repetition numbers scale with it.",
                     "Sign agreement is computed for one ordering; averaging over both orderings would remove position bias entirely, which is the recommended practice rather than the measured one."],
        reproduction="python3 scripts/run_p040.py", deterministic=True, runtime_seconds=time.time() - t0,
        implementation="scripts/run_p040.py (NumPy only)")
    print("wrote", os.path.relpath(OUT, ROOT))


if __name__ == "__main__":
    main()
