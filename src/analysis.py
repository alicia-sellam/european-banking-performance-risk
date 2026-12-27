from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter, MaxNLocator
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "bank_kpis.csv"
OUT = ROOT / "reports"
OUT.mkdir(exist_ok=True)

df = pd.read_csv(DATA)

# One fixed colour per bank, so a bank keeps the same colour on every chart
COLORS = {
    "BNP Paribas": "#00915A",
    "Société Générale": "#E9041E",
    "Crédit Agricole Group": "#1F4E79",
}

METRICS = {
    "revenue_eur_m": ("Revenue (net banking income)", "EUR bn", 1 / 1000),
    "net_income_group_share_eur_m": ("Net income, Group share", "EUR bn", 1 / 1000),
    "cet1_pct": ("CET1 ratio", "%", 1),
    "cost_income_pct": ("Cost/income ratio", "%", 1),
    "rote_pct": ("Return on tangible equity (ROTE)", "%", 1),
}

# Coverage check: missing values stay missing, nothing is filled in
quality = df.groupby("bank")[list(METRICS)].agg(["count", "min", "max"])
quality.to_csv(OUT / "data_quality.csv")

# One chart per metric, each bank plotted only where the value exists
for metric, (title, unit, scale) in METRICS.items():
    fig, ax = plt.subplots(figsize=(9, 5))
    for bank, g in df.sort_values("year").groupby("bank"):
        g = g.dropna(subset=[metric])
        if len(g):
            ax.plot(g["year"], g[metric] * scale, marker="o", linewidth=2,
                    color=COLORS[bank], label=bank)
    ax.set_title(title, fontsize=13, loc="left")
    ax.set_ylabel(unit)
    ax.xaxis.set_major_locator(MaxNLocator(integer=True))
    ax.xaxis.set_major_formatter(FuncFormatter(lambda x, _: f"{int(x)}"))
    ax.set_xlim(2020.6, 2025.4)
    ax.grid(alpha=0.25)
    ax.spines[["top", "right"]].set_visible(False)
    ax.legend(frameon=False)
    fig.text(0.01, 0.01, "Source: issuer publications (see data/sources.csv). "
             "Missing points = not verified, not zero.", fontsize=8, color="#666")
    fig.tight_layout(rect=(0, 0.03, 1, 1))
    fig.savefig(OUT / f"{metric}.png", dpi=170)
    plt.close(fig)

df.groupby("bank")[list(METRICS)].agg(["count", "mean", "min", "max"]).to_csv(
    OUT / "descriptive_summary.csv")
print("Done. Charts and summaries are in reports/.")
