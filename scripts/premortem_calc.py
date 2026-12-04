#!/usr/bin/env python3
"""Planning calculator for the ship-or-kill skill. Standard library only.

Subcommands (all print human-readable text; add --json for machine output):
  pert        --tasks tasks.json [--slip M]
  montecarlo  --tasks tasks.json [--runs N] [--slip M] [--hours-per-week H] [--parallel] [--seed S]
  cpm         --tasks tasks.json
  cocomo      --kloc K [--mode organic|semi|embedded] [--salary S]
  risks       --risks risks.json
  capacity    --projects proj.json --hours H [--slip M]
  evm         --bac B --pv PV --ev EV --ac AC

tasks.json: [{"id":"A","name":"...","o":3,"m":5,"p":10,"deps":["X"]}, ...]  (units consistent, usually hours)
risks.json: [{"risk":"...","p":0.4,"impact":4,"category":"technical"}, ...]   p in 0..1, impact 1..5
proj.json : [{"name":"...","remaining_hours":60,"deadline_weeks":4,"active":true}, ...]
"""
import argparse
import json
import math
import random
import sys


# ---------- helpers ----------

def load(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def validate_tasks(tasks):
    ids = set()
    for t in tasks:
        for k in ("id", "o", "m", "p"):
            if k not in t:
                sys.exit(f"task missing field '{k}': {t}")
        if not (t["o"] <= t["m"] <= t["p"]):
            sys.exit(f"task {t['id']}: need o <= m <= p (got {t['o']}, {t['m']}, {t['p']})")
        if t["id"] in ids:
            sys.exit(f"duplicate task id {t['id']}")
        ids.add(t["id"])
    for t in tasks:
        for d in t.get("deps", []):
            if d not in ids:
                sys.exit(f"task {t['id']} depends on unknown id {d}")


def topo_order(tasks):
    by_id = {t["id"]: t for t in tasks}
    indeg = {t["id"]: len(t.get("deps", [])) for t in tasks}
    succ = {t["id"]: [] for t in tasks}
    for t in tasks:
        for d in t.get("deps", []):
            succ[d].append(t["id"])
    ready = [i for i, n in indeg.items() if n == 0]
    order = []
    while ready:
        i = ready.pop(0)
        order.append(i)
        for s in succ[i]:
            indeg[s] -= 1
            if indeg[s] == 0:
                ready.append(s)
    if len(order) != len(tasks):
        sys.exit("dependency cycle detected")
    return order, by_id, succ


def pert_stats(t):
    te = (t["o"] + 4 * t["m"] + t["p"]) / 6.0
    sd = (t["p"] - t["o"]) / 6.0
    return te, sd


def pct(sorted_vals, q):
    if not sorted_vals:
        return float("nan")
    k = min(len(sorted_vals) - 1, max(0, int(math.ceil(q * len(sorted_vals))) - 1))
    return sorted_vals[k]


def out(args, text, data):
    if getattr(args, "json", False):
        print(json.dumps(data, indent=2))
    else:
        print(text)


# ---------- pert ----------

def cmd_pert(a):
    tasks = load(a.tasks)
    validate_tasks(tasks)
    rows, total, var = [], 0.0, 0.0
    for t in tasks:
        te, sd = pert_stats(t)
        rows.append({"id": t["id"], "name": t.get("name", ""), "te": round(te, 2), "sd": round(sd, 2)})
        total += te
        var += sd * sd
    sd_total = math.sqrt(var)
    slip = a.slip
    lines = ["id   expected  sd    name"]
    for r in rows:
        lines.append(f"{r['id']:<4} {r['te']:<9} {r['sd']:<5} {r['name']}")
    lines.append(f"\nSum of expected effort : {total:.1f}")
    lines.append(f"Sigma (independent)    : {sd_total:.1f}")
    lines.append(f"~84th percentile (sum + 1 sigma): {total + sd_total:.1f}")
    lines.append(f"~97th percentile (sum + 2 sigma): {total + 2 * sd_total:.1f}")
    if slip and slip != 1:
        lines.append(f"With personal slip x{slip}: expected {total * slip:.1f}, 84th pct {(total + sd_total) * slip:.1f}")
    lines.append("Note: sigma sums assume independent tasks; real tasks are correlated, so treat as a lower bound.")
    out(a, "\n".join(lines), {"tasks": rows, "sum_expected": total, "sigma": sd_total, "slip": slip})


# ---------- cpm ----------

def cpm(tasks, dur):
    order, by_id, succ = topo_order(tasks)
    es, ef = {}, {}
    for i in order:
        deps = by_id[i].get("deps", [])
        es[i] = max((ef[d] for d in deps), default=0.0)
        ef[i] = es[i] + dur[i]
    end = max(ef.values())
    ls, lf = {}, {}
    for i in reversed(order):
        lf[i] = min((ls[s] for s in succ[i]), default=end)
        ls[i] = lf[i] - dur[i]
    return es, ef, ls, lf, end


def cmd_cpm(a):
    tasks = load(a.tasks)
    validate_tasks(tasks)
    dur = {t["id"]: pert_stats(t)[0] for t in tasks}
    es, ef, ls, lf, end = cpm(tasks, dur)
    rows, crit = [], []
    for t in tasks:
        i = t["id"]
        fl = ls[i] - es[i]
        is_c = abs(fl) < 1e-9
        if is_c:
            crit.append(i)
        rows.append({"id": i, "dur": round(dur[i], 2), "ES": round(es[i], 2), "EF": round(ef[i], 2),
                     "LS": round(ls[i], 2), "LF": round(lf[i], 2), "float": round(fl, 2), "critical": is_c})
    lines = ["id   dur    ES     EF     LS     LF     float  crit"]
    for r in rows:
        lines.append(f"{r['id']:<4} {r['dur']:<6} {r['ES']:<6} {r['EF']:<6} {r['LS']:<6} {r['LF']:<6} {r['float']:<6} {'*' if r['critical'] else ''}")
    lines.append(f"\nProject duration (unlimited parallelism): {end:.1f}")
    lines.append("Critical path: " + " -> ".join(sorted(crit, key=lambda x: es[x])))
    lines.append("Reminder: for a solo builder, tasks do not run in parallel. Use effort sum for duration; use CPM for ordering and for external waits.")
    out(a, "\n".join(lines), {"rows": rows, "duration": end, "critical_path": crit})


# ---------- monte carlo ----------

def sample(t, rng):
    o, m, p = t["o"], t["m"], t["p"]
    if p == o:
        return float(o)
    alpha = 1 + 4 * (m - o) / (p - o)
    beta = 1 + 4 * (p - m) / (p - o)
    return o + (p - o) * rng.betavariate(alpha, beta)


def cmd_montecarlo(a):
    tasks = load(a.tasks)
    validate_tasks(tasks)
    rng = random.Random(a.seed)
    efforts, durs = [], []
    crit_count = {t["id"]: 0 for t in tasks}
    for _ in range(a.runs):
        dur = {t["id"]: sample(t, rng) * a.slip for t in tasks}
        efforts.append(sum(dur.values()))
        if a.parallel:
            es, ef, ls, lf, end = cpm(tasks, dur)
            durs.append(end)
            for i in dur:
                if abs(ls[i] - es[i]) < 1e-9:
                    crit_count[i] += 1
    efforts.sort()
    res = {"runs": a.runs, "slip": a.slip,
           "effort": {"p50": pct(efforts, .5), "p80": pct(efforts, .8), "p90": pct(efforts, .9)}}
    lines = [f"Monte Carlo, {a.runs} runs, PERT-beta samples, slip x{a.slip}",
             f"Total effort  P50 {res['effort']['p50']:.1f}   P80 {res['effort']['p80']:.1f}   P90 {res['effort']['p90']:.1f}"]
    if a.hours_per_week:
        h = a.hours_per_week
        res["weeks"] = {k: v / h for k, v in res["effort"].items()}
        lines.append(f"At {h} h/week  P50 {res['weeks']['p50']:.1f} wk   P80 {res['weeks']['p80']:.1f} wk   P90 {res['weeks']['p90']:.1f} wk")
    if a.parallel:
        durs.sort()
        res["duration"] = {"p50": pct(durs, .5), "p80": pct(durs, .8), "p90": pct(durs, .9)}
        res["criticality"] = {k: v / a.runs for k, v in crit_count.items()}
        lines.append(f"Critical-path duration (parallel) P50 {res['duration']['p50']:.1f}  P80 {res['duration']['p80']:.1f}  P90 {res['duration']['p90']:.1f}")
        top = sorted(res["criticality"].items(), key=lambda kv: -kv[1])[:5]
        lines.append("Criticality index (share of runs on critical path): " + ", ".join(f"{k} {v:.0%}" for k, v in top))
    else:
        lines.append("Sequential (solo) mode: duration equals effort. Add --parallel only if work truly overlaps.")
    lines.append("Commit to P80. A P50 date is a coin flip.")
    out(a, "\n".join(lines), res)


# ---------- cocomo ----------

COCOMO = {"organic": (2.4, 1.05, 2.5, 0.38), "semi": (3.0, 1.12, 2.5, 0.35), "embedded": (3.6, 1.20, 2.5, 0.32)}


def cmd_cocomo(a):
    ca, cb, cc, cd = COCOMO[a.mode]
    effort = ca * (a.kloc ** cb)
    dev = cc * (effort ** cd)
    staff = effort / dev
    data = {"mode": a.mode, "kloc": a.kloc, "effort_pm": effort, "duration_months": dev, "avg_staff": staff}
    lines = [f"Basic COCOMO ({a.mode}), {a.kloc} KLOC",
             f"Effort   : {effort:.1f} person-months",
             f"Duration : {dev:.1f} months",
             f"Avg staff: {staff:.1f} people"]
    if a.salary:
        data["cost"] = effort * a.salary
        lines.append(f"Cost     : {effort * a.salary:,.0f} at {a.salary:,.0f} per person-month")
    lines.append("Use as a sanity bound only. Lines of code are a weak size measure for AI-assisted builds; trust the WBS and your own history first.")
    out(a, "\n".join(lines), data)


# ---------- risks ----------

def cmd_risks(a):
    rs = load(a.risks)
    rows = []
    for r in rs:
        exp = r["p"] * r["impact"]
        rows.append({"risk": r["risk"], "category": r.get("category", ""), "p": r["p"], "impact": r["impact"], "exposure": round(exp, 2)})
    rows.sort(key=lambda x: -x["exposure"])
    lines = ["rank exposure  P     impact  category    risk"]
    for n, r in enumerate(rows, 1):
        flag = "  <- plan RMMM" if r["exposure"] >= 2.0 else ""
        lines.append(f"{n:<4} {r['exposure']:<8} {r['p']:<5} {r['impact']:<7} {r['category']:<11} {r['risk']}{flag}")
    lines.append("\nRule of thumb: exposure >= 2.0 (for example 50% x impact 4) gets a written mitigation, monitor and contingency. Draw the cut-off line below the top 5 to 8.")
    out(a, "\n".join(lines), rows)


# ---------- capacity ----------

def cmd_capacity(a):
    ps = load(a.projects)
    rows, need = [], 0.0
    active = 0
    for p in ps:
        rem = p["remaining_hours"] * a.slip
        wk = max(p.get("deadline_weeks", 1), 1)
        weekly = rem / wk
        if p.get("active", True):
            active += 1
            need += weekly
        rows.append({"name": p["name"], "active": p.get("active", True), "remaining_hours_adj": round(rem, 1), "weeks": wk, "weekly_need": round(weekly, 1)})
    ratio = need / a.hours if a.hours else float("inf")
    if ratio <= 0.6:
        status = "GREEN"
    elif ratio <= 0.8:
        status = "AMBER"
    else:
        status = "RED"
    lines = ["project                active  adj. hours  weeks  hours/week needed"]
    for r in rows:
        lines.append(f"{r['name']:<22} {str(r['active']):<7} {r['remaining_hours_adj']:<11} {r['weeks']:<6} {r['weekly_need']}")
    lines.append(f"\nAvailable hours/week : {a.hours}")
    lines.append(f"Committed hours/week : {need:.1f}")
    lines.append(f"Load ratio           : {ratio:.2f}  -> {status}")
    lines.append(f"Active projects      : {active} (default WIP limit: 1 build + 1 maintenance)")
    if status == "RED":
        lines.append("Overcommitted. Something must be parked or killed before anything new starts.")
    out(a, "\n".join(lines), {"rows": rows, "available": a.hours, "committed": need, "load_ratio": ratio, "status": status, "active": active})


# ---------- evm ----------

def cmd_evm(a):
    sv = a.ev - a.pv
    cv = a.ev - a.ac
    spi = a.ev / a.pv if a.pv else float("nan")
    cpi = a.ev / a.ac if a.ac else float("nan")
    eac = a.bac / cpi if cpi and not math.isnan(cpi) else float("nan")
    etc = eac - a.ac if not math.isnan(eac) else float("nan")
    data = {"SV": sv, "CV": cv, "SPI": spi, "CPI": cpi, "EAC": eac, "ETC": etc}
    state = []
    state.append("behind schedule" if sv < 0 else "on or ahead of schedule")
    state.append("over cost" if cv < 0 else "on or under cost")
    lines = [f"SV  = EV - PV = {sv:.2f}", f"CV  = EV - AC = {cv:.2f}",
             f"SPI = EV / PV = {spi:.2f}", f"CPI = EV / AC = {cpi:.2f}",
             f"EAC = BAC / CPI = {eac:.2f}", f"ETC = EAC - AC = {etc:.2f}",
             "Status: " + ", ".join(state)]
    out(a, "\n".join(lines), data)


# ---------- main ----------

def main():
    ap = argparse.ArgumentParser(description="ship-or-kill calculator")
    sub = ap.add_subparsers(dest="cmd", required=True)

    def add_json(p):
        p.add_argument("--json", action="store_true", help="print JSON")

    p = sub.add_parser("pert"); p.add_argument("--tasks", required=True); p.add_argument("--slip", type=float, default=1.0); add_json(p); p.set_defaults(f=cmd_pert)
    p = sub.add_parser("cpm"); p.add_argument("--tasks", required=True); add_json(p); p.set_defaults(f=cmd_cpm)
    p = sub.add_parser("montecarlo"); p.add_argument("--tasks", required=True); p.add_argument("--runs", type=int, default=10000)
    p.add_argument("--slip", type=float, default=1.0); p.add_argument("--hours-per-week", type=float, dest="hours_per_week")
    p.add_argument("--parallel", action="store_true"); p.add_argument("--seed", type=int, default=7); add_json(p); p.set_defaults(f=cmd_montecarlo)
    p = sub.add_parser("cocomo"); p.add_argument("--kloc", type=float, required=True)
    p.add_argument("--mode", choices=list(COCOMO), default="organic"); p.add_argument("--salary", type=float); add_json(p); p.set_defaults(f=cmd_cocomo)
    p = sub.add_parser("risks"); p.add_argument("--risks", required=True); add_json(p); p.set_defaults(f=cmd_risks)
    p = sub.add_parser("capacity"); p.add_argument("--projects", required=True); p.add_argument("--hours", type=float, required=True)
    p.add_argument("--slip", type=float, default=1.0); add_json(p); p.set_defaults(f=cmd_capacity)
    p = sub.add_parser("evm"); p.add_argument("--bac", type=float, required=True); p.add_argument("--pv", type=float, required=True)
    p.add_argument("--ev", type=float, required=True); p.add_argument("--ac", type=float, required=True); add_json(p); p.set_defaults(f=cmd_evm)

    args = ap.parse_args()
    args.f(args)


if __name__ == "__main__":
    main()
