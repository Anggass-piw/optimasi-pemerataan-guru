"""Peta panas defisit guru per sekolah."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from assignment_solver import load_data

ROOT = Path(__file__).resolve().parents[1]


def plot_deficit(out=ROOT / "deficit_guru.png"):
    df = load_data()
    fig, ax = plt.subplots(figsize=(9, 7))
    sc = ax.scatter(df["lon"], df["lat"], s=df["students"] / 45, c=df["deficit"], cmap="Reds", vmin=0,
                    edgecolor="black", linewidth=0.5, alpha=0.9)
    plt.colorbar(sc, ax=ax, label="defisit guru (orang)")
    for _, r in df.iterrows():
        if r["deficit"] > 0 or r["surplus"] > 0:
            ax.annotate(f"{r['name']}\n{'+' if r['surplus'] else '-'}{r['surplus'] or r['deficit']}", (r["lon"], r["lat"]),
                        textcoords="offset points", xytext=(5, 5), fontsize=7)
    ax.set_title("Peta Defisit dan Surplus Guru per Sekolah (ukuran = jumlah siswa)")
    ax.set_xlabel("Longitude"); ax.set_ylabel("Latitude"); ax.grid(alpha=0.3)
    fig.tight_layout(); fig.savefig(out, dpi=120); plt.close(fig)
    return out


if __name__ == "__main__":
    print("peta:", plot_deficit())
