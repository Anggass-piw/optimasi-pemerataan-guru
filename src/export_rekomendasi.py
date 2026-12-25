"""Ekspor rekomendasi pemerataan guru (transfer dan penambahan)."""
from pathlib import Path
import pandas as pd
from assignment_solver import solve_assignment

ROOT = Path(__file__).resolve().parents[1]


def build_recommendation(res=None):
    res = res or solve_assignment()
    df = res["data"]
    rows = []
    for t in res["transfers"]:
        rows.append({"jenis": "transfer", "dari": t["dari"], "ke": t["ke"], "jumlah_guru": t["jumlah"]})
    for b, qty in res["additions"].items():
        rows.append({"jenis": "guru_baru", "dari": "-", "ke": b, "jumlah_guru": qty})
    rec = pd.DataFrame(rows)
    summary = df[["school_id", "name", "existing_teachers", "ideal", "surplus", "deficit"]].copy()
    summary["guru_baru"] = summary["school_id"].map(res["additions"]).fillna(0).astype(int)
    summary["diterima_transfer"] = summary["school_id"].map(
        pd.Series({t["ke"]: t["jumlah"] for t in res["transfers"]})).fillna(0).astype(int)
    summary["dikirim_transfer"] = summary["school_id"].map(
        pd.Series({t["dari"]: t["jumlah"] for t in res["transfers"]})).fillna(0).astype(int)
    summary["guru_setelah"] = summary["existing_teachers"] - summary["dikirim_transfer"] + summary["diterima_transfer"] + summary["guru_baru"]
    summary["rasio_setelah"] = (summary["guru_setelah"] / summary["existing_teachers"] * df["required_ratio"]).round(1)
    return rec, summary, res


if __name__ == "__main__":
    rec, summary, res = build_recommendation()
    rec_path = ROOT / "rekomendasi_guru.csv"; summary.to_csv(ROOT / "ringkasan_pemerataan.csv", index=False)
    print("status:", res["status"], "| guru baru terpakai:", res["new_used"])
    print(rec.to_string(index=False) if len(rec) else "tidak ada transfer")
    print("rekomendasi:", rec_path)
