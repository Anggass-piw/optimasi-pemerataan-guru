"""Optimasi pemerataan guru: transfer dari sekolah surplus dan penambahan guru baru (PuLP)."""
import math
from pathlib import Path
import pandas as pd
import pulp

ROOT = Path(__file__).resolve().parents[1]


def haversine(lat1, lon1, lat2, lon2):
    r = 6371.0
    p1, p2 = math.radians(lat1), math.radians(lat2)
    a = math.sin((p2 - p1) / 2) ** 2 + math.cos(p1) * math.cos(p2) * math.sin(math.radians(lon2 - lon1) / 2) ** 2
    return 2 * r * math.asin(math.sqrt(a))


def load_data():
    existing = pd.read_csv(ROOT / "data/guru_existing.csv")
    needs = pd.read_csv(ROOT / "data/school_needs.csv")
    df = existing.merge(needs, on=["school_id", "name", "students"], how="left")
    df["ideal"] = (df["students"] / df["required_ratio"]).round().astype(int)
    df["surplus"] = (df["existing_teachers"] - df["ideal"]).clip(lower=0).astype(int)
    df["deficit"] = (df["ideal"] - df["existing_teachers"]).clip(lower=0).astype(int)
    return df


def solve_assignment(new_budget=40, transfer_cost_per_km=250_000.0, unmet_penalty=1e9, df=None):
    if df is None:
        df = load_data()
    ids = df["school_id"].tolist()
    idx = {s: i for i, s in enumerate(ids)}
    surplus = dict(zip(df["school_id"], df["surplus"])); deficit = dict(zip(df["school_id"], df["deficit"]))
    prob = pulp.LpProblem("pemerataan_guru", pulp.LpMinimize)
    x = {(a, b): pulp.LpVariable(f"pindah_{a}_{b}", lowBound=0, cat="Integer")
         for a in ids if surplus[a] > 0 for b in ids if deficit[b] > 0}
    n = {b: pulp.LpVariable(f"baru_{b}", lowBound=0, cat="Integer") for b in ids if deficit[b] > 0}
    u = {b: pulp.LpVariable(f"kurang_{b}", lowBound=0, cat="Integer") for b in ids if deficit[b] > 0}
    cost_terms = []
    for (a, b), var in x.items():
        ra, rb = df.loc[idx[a]], df.loc[idx[b]]
        km = haversine(ra["lat"], ra["lon"], rb["lat"], rb["lon"])
        cost_terms.append(var * km * transfer_cost_per_km)
    prob += pulp.lpSum(cost_terms) + pulp.lpSum(n.values()) * 2_000_000 + pulp.lpSum(u[b] * unmet_penalty for b in u)
    for a in ids:
        if surplus[a] > 0:
            prob += pulp.lpSum(x[a, b] for b in deficit if (a, b) in x) <= surplus[a]
    for b in ids:
        if deficit[b] > 0:
            prob += pulp.lpSum(x[a, b] for a in surplus if (a, b) in x) + n[b] + u[b] == deficit[b]
    prob += pulp.lpSum(n.values()) <= new_budget
    prob.solve(pulp.PULP_CBC_CMD(msg=False))
    transfers = [{"dari": a, "ke": b, "jumlah": int(round(v.value() or 0))} for (a, b), v in x.items() if (v.value() or 0) > 0.5]
    additions = {b: int(round(n[b].value() or 0)) for b in n if (n[b].value() or 0) > 0.5}
    unmet = {b: int(round(u[b].value() or 0)) for b in u if (u[b].value() or 0) > 0.5}
    return {"status": pulp.LpStatus[prob.status], "transfers": transfers, "additions": additions, "unmet": unmet,
            "new_used": int(sum(additions.values())), "data": df}


if __name__ == "__main__":
    res = solve_assignment()
    print("status:", res["status"], "| guru dipindahkan:", sum(t["jumlah"] for t in res["transfers"]),
          "| guru baru:", res["new_used"], "| kekurangan tersisa:", sum(res["unmet"].values()))
