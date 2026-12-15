"""LaTeX macros and table rows for the manuscript, read from the protocol v3 results.

Every number that the paper quotes from phase 5 comes from here:

    python -m experiments.phase5_report

reads ``results/fase5/{dev,test}/analysis.json``, the sealed decisions,
outcomes and latency files and ``results/fase5/dev/eta.json``, and writes
``paper/generated/vt-macros.tex`` (one ``\\newcommand`` per number) and
``paper/generated/vt-units.tex`` (one table row per test unit). Run
``phase5_analysis`` first: this script only formats its output and the sealed
records. The run-to-run noise per unit is exploratory (not preregistered).
"""

import json
from collections import Counter
from itertools import combinations
from pathlib import Path

import numpy as np

from . import phase5 as v3
from . import phase5_analysis as an

GENERATED = Path(__file__).resolve().parents[1] / "paper" / "generated"
NOISE_QUANTILE = 0.9
SHORT = {
    "freiburg3_structure_notexture_far": "fr3_str_notex_far",
    "freiburg2_flowerbouquet_brownbackground": "fr2_flower_brown",
    "freiburg2_flowerbouquet": "fr2_flower",
    "freiburg2_metallic_sphere2": "fr2_sphere2",
    "freiburg2_metallic_sphere": "fr2_sphere",
}


def pct(x, digits=1):
    return f"{100 * x:.{digits}f}"


def num(x, digits=2):
    return f"{x:.{digits}f}"


def tex_unit(dataset, unit):
    name = SHORT.get(unit, unit.replace("freiburg", "fr"))
    return ("EuRoC " if dataset == "euroc" else "TUM ") + name.replace("_", r"\_")


def harm_cause(row):
    """Which clause of the sealed harm definition a harmful pair meets (the first that applies)."""
    if row["delta_coverage"] is not None and row["delta_coverage"] < -v3.COVERAGE_DROP and row["delta_ate"] is None:
        return "noate"
    if row["delta_coverage"] is not None and row["delta_coverage"] < -v3.COVERAGE_DROP:
        return "coverage"
    return "ate"


def noise(outcome, segment=v3.SEGMENT):
    """Exploratory: quantile of |ATE_r - ATE_r'| over independent nominal runs, and the lowest coverage."""
    window = outcome["windows"][segment]
    gaps = [abs(x - y) for cfg in window["configs"].values()
            for x, y in combinations([r["ate"] for r in cfg["runs"] if r["ate"] is not None], 2)]
    coverage = min(cfg["coverage"] for cfg in window["configs"].values())
    return (float(np.quantile(gaps, NOISE_QUANTILE)) if gaps else None), coverage


def macros(test, dev, eta, records, dev_records):
    out = {}

    def put(name, value):
        key = "vt" + name
        if not key.isalpha():
            raise ValueError(f"LaTeX macro names must be letters only: {key}")
        out[key] = str(value)

    rows = [r for rec in records for r in an.pair_rows(rec)]
    p1, p2, p3, sec = test["p1"], test["p2"], test["p3"], test["secondary"]
    put("Units", test["units"])
    put("Pairs", test["pairs"])
    put("EurocUnits", sum(rec["dataset"] == "euroc" for rec in records))
    put("TumUnits", sum(rec["dataset"] == "tum" for rec in records))
    put("Auth", p1["authorized"])
    put("HarmAuth", p1["harmful"])
    put("Rate", pct(p1["estimate"]))
    put("Upper", pct(p1["upper"]))
    low, high = sec["harm_interval"]
    put("RateLow", pct(low))
    put("RateHigh", pct(high))
    put("Harmless", p1["harmless"])
    put("HarmlessAuth", p1["harmless_authorized"])
    put("Power", pct(p1["power"], 0))
    put("Saving", pct(p3["estimate"]))
    put("SavingLower", pct(p3["lower"]))
    put("SavingNoGuard", pct(p3["without_guard"]))
    put("Order", pct(p2["estimate"]))
    put("OrderLower", pct(p2["lower"]))
    for ds, name in (("euroc", "Euroc"), ("tum", "Tum")):
        sub = test["by_dataset"][ds]
        put(name + "Pairs", sub["pairs"])
        put(name + "Auth", sub["p1"]["authorized"])
        put(name + "HarmAuth", sub["p1"]["harmful"])
        put(name + "Rate", pct(sub["p1"]["estimate"]))
        put(name + "Upper", pct(sub["p1"]["upper"]))
        put(name + "Power", pct(sub["p1"]["power"], 0))
        put(name + "Saving", pct(sub["p3"]["estimate"]))
        put(name + "SavingLower", pct(sub["p3"]["lower"]))
        put(name + "Order", pct(sub["p2"]["estimate"]))
        put(name + "OrderLower", pct(sub["p2"]["lower"]))
    put("HarmUnits", sec["units_with_harm"]["with_harmful_authorization"])
    put("HarmUnitsUpper", pct(sec["units_with_harm"]["upper"], 0))
    later = sec["later_window"]
    put("LaterUnits", sum(rec["outcome"]["windows"].get(v3.LATER) is not None for rec in records))
    put("LaterAuth", later["authorized"])
    put("LaterHarmAuth", later["harmful"])
    put("LaterRate", pct(later["estimate"]))
    put("LaterUpper", pct(later["upper"]))
    proxy = sec["proxy"]
    put("ProxyAuth", proxy["authorized"])
    put("ProxyHarmAuth", proxy["harmful"])
    put("ProxyRate", pct(proxy["harmful"] / proxy["authorized"]))
    put("ProxyAgree", pct(proxy["agreement_with_geometric"], 0))
    guard = sec["guard"]
    put("Certified", guard["certified"])
    put("GuardFires", guard["fires"])
    put("GuardWithheldHarm", guard["withheld_harmful"])
    put("GuardWithheldHarmless", guard["withheld_harmless"])
    put("GuardExtra", guard["extra_atoms"])
    causes = guard["atom_causes"]
    put("Atoms", sum(causes.values()))
    put("AtomsCap", causes.get("cap", 0))
    put("AtomsFew", causes.get("few_poses", 0))
    put("AtomsFailed", causes.get("failed", 0) + causes.get("no_reference", 0))
    fires = Counter(r["unit"] for r in rows if r["certified"] and r["guard_fires"])
    unit, count = fires.most_common(1)[0]
    put("GuardTopFires", count)
    put("GuardTopUnit", tex_unit("tum" if unit.startswith("freiburg") else "euroc", unit))
    put("RoundsCuts", num(sec["rounds"]["cuts"], 1))
    put("RoundsBatch", num(sec["rounds"]["batch"], 1))
    put("Rho", num(sec["spearman"]["rho"]))
    put("RhoPairs", sec["spearman"]["pairs"])
    half, more = sec["eta_sensitivity"]["0.5"], sec["eta_sensitivity"]["1.5"]
    put("HalfEtaHarm", half["harmful"])
    put("HalfEtaUpper", pct(half["upper"]))
    put("MoreEtaHarm", more["harmful"])
    put("MoreEtaUpper", pct(more["upper"]))
    lat = sec["latency"]
    put("LatFull", f"{lat['elapsed']['full']['mean']:.0f}")
    put("LatCuts", f"{lat['elapsed']['cuts']['mean']:.0f}")
    put("LatBatch", f"{lat['elapsed']['batch']['mean']:.0f}")
    put("LatCutsRatio", num(lat["ratio_to_full"]["cuts"]["mean"]))
    put("LatBatchRatio", num(lat["ratio_to_full"]["batch"]["mean"]))
    elapsed = [rec["latency"]["schedules"] for rec in records]
    put("LatBatchFaster", sum(s["batch"]["elapsed"] < s["full"]["elapsed"] for s in elapsed))
    put("LatCutsSlower", sum(s["cuts"]["elapsed"] > s["full"]["elapsed"] for s in elapsed))
    put("AgreeFull", lat["agreement"]["full"])
    put("AgreeCuts", lat["agreement"]["cuts"])
    put("AgreeBatch", lat["agreement"]["batch"])
    changed = 0
    for rec in records:
        original = rec["decision"]["pairs"]["-".join(map(str, rec["latency"]["pair"]))]["authorized"]
        changed += any(s["authorized"] != original for s in rec["latency"]["schedules"].values())
    put("LatChanged", changed)
    harmful = [r for r in rows if r["authorized"] and r["harm"] is True]
    kinds = Counter(harm_cause(r) for r in harmful)
    put("CauseAte", kinds["ate"])
    put("CauseNoAte", kinds["noate"])
    put("CauseCoverage", kinds["coverage"])
    for ds, name in (("euroc", "Euroc"), ("tum", "Tum")):
        gaps = [r["delta_ate"] for r in harmful if r["dataset"] == ds and harm_cause(r) == "ate"]
        put(name + "HarmAteMin", f"{100 * min(gaps):.1f}")
        put(name + "HarmAteMax", f"{100 * max(gaps):.1f}")
    more = [r for r in harmful if harm_cause(r) == "ate" and r["delta_coverage"] > v3.COVERAGE_DROP]
    put("MoreCoverageHarm", len(more))
    put("MoreCoverageMin", pct(min(r["delta_coverage"] for r in more), 0))
    put("MoreCoverageMax", pct(max(r["delta_coverage"] for r in more), 0))
    put("Undetermined", sum(r["harm"] is None for r in rows))
    put("UndeterminedAuth", sum(r["harm"] is None and r["authorized"] for r in rows))
    # Exploratory: run-to-run noise against eta.
    quiet = noisy_tum = quiet_auth = quiet_harm = 0
    for rec in records:
        p90, coverage = noise(rec["outcome"])
        eta_unit = v3.eta(rec["dataset"])
        sub = [r for r in rows if r["unit"] == rec["unit"]]
        if p90 is not None and p90 < eta_unit and coverage >= 1.0:
            quiet += 1
            quiet_auth += sum(r["authorized"] for r in sub)
            quiet_harm += sum(r["authorized"] and r["harm"] is True for r in sub)
        if rec["dataset"] == "tum" and p90 is not None and p90 > eta_unit:
            noisy_tum += 1
    put("QuietUnits", quiet)
    put("QuietAuth", quiet_auth)
    put("QuietHarmAuth", quiet_harm)
    put("NoisyTum", noisy_tum)
    # Development and calibration.
    put("EtaEuroc", f"{eta['eta']:.3f}")
    put("EtaTum", f"{v3.ETA['tum']:.3f}")
    put("DevNoise", f"{eta['steps'][-1]['noise_p90']:.3f}")
    put("DevDoublings", len(eta["steps"]) - 1)
    worst = max(dev_records, key=lambda rec: noise(rec["outcome"])[0] or 0)
    put("DevNoisyUnit", worst["unit"].replace("_", r"\_"))
    put("DevNoisyP", f"{noise(worst['outcome'])[0]:.3f}")
    put("DevUnits", dev["units"])
    put("DevAuth", dev["p1"]["authorized"])
    put("DevHarmAuth", dev["p1"]["harmful"])
    put("DevLaterHarmAuth", dev["secondary"]["later_window"]["harmful"])
    put("DevRho", num(dev["secondary"]["spearman"]["rho"]))
    return out


def unit_rows(test, records):
    """One row per test unit: authorized, harmful, harmful authorized, savings, noise / eta."""
    lines = []
    for rec in records:
        key = f"{rec['dataset']}-{rec['unit']}"
        u = test["by_unit"][key]
        p90, coverage = noise(rec["outcome"])
        ratio = "--" if p90 is None else num(p90 / v3.eta(rec["dataset"]), 1)
        if coverage < 1.0:
            ratio += r"$^\dagger$"
        lines.append(" & ".join([
            tex_unit(rec["dataset"], rec["unit"]), str(u["authorized"]), str(u["harmful"]),
            str(u["harmful_authorized"]), pct(u["saving_with_guard"]), pct(u["random_saving"]), ratio,
        ]) + r" \\" + "\n")
    return lines


def main():
    test = json.loads((v3.OUT["test"] / "analysis.json").read_text())
    dev = json.loads((v3.OUT["dev"] / "analysis.json").read_text())
    eta = json.loads((v3.OUT["dev"] / "eta.json").read_text())
    records, _ = an.load("test")
    dev_records = [rec for rec in an.load("dev")[0] if rec["dataset"] == "euroc"]
    GENERATED.mkdir(parents=True, exist_ok=True)
    header = "% Generated by experiments.phase5_report from results/fase5; do not edit.\n"
    values = macros(test, dev, eta, records, dev_records)
    (GENERATED / "vt-macros.tex").write_text(
        header + "".join(f"\\newcommand{{\\{k}}}{{{v}}}\n" for k, v in sorted(values.items())))
    (GENERATED / "vt-units.tex").write_text(header + "".join(unit_rows(test, records)))
    print(json.dumps(values, indent=1))


if __name__ == "__main__":
    main()
