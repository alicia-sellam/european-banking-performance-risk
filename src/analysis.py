from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter, MaxNLocator
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "bank_kpis.csv"
OUT = ROOT / "reports"
OUT.mkdir(exist_ok=True)

df = pd.read_csv(DATA)

# Une couleur fixe par banque, pour la retrouver d'un graphique à l'autre
COULEURS = {
    "BNP Paribas": "#00915A",
    "Société Générale": "#E9041E",
    "Groupe Crédit Agricole": "#1F4E79",
}

INDICATEURS = {
    "pnb_m_eur": ("Produit net bancaire", "Md€", 1 / 1000),
    "resultat_net_pdg_m_eur": ("Résultat net part du Groupe", "Md€", 1 / 1000),
    "cet1_pct": ("Ratio CET1", "%", 1),
    "coef_exploitation_pct": ("Coefficient d'exploitation", "%", 1),
    "rote_pct": ("Rentabilité des fonds propres tangibles (ROTE)", "%", 1),
}

# Contrôle de couverture : une valeur manquante reste manquante, rien n'est inventé
couverture = df.groupby("banque")[list(INDICATEURS)].agg(["count", "min", "max"])
couverture.to_csv(OUT / "couverture_donnees.csv")

virgule = lambda v, _: f"{v:g}".replace(".", ",")

# Un graphique par indicateur, chaque banque tracée seulement là où la valeur existe
for col, (titre, unite, echelle) in INDICATEURS.items():
    fig, ax = plt.subplots(figsize=(9, 5))
    for banque, g in df.sort_values("annee").groupby("banque"):
        g = g.dropna(subset=[col])
        if len(g):
            ax.plot(g["annee"], g[col] * echelle, marker="o", linewidth=2,
                    color=COULEURS[banque], label=banque)
    ax.set_title(titre, fontsize=13, loc="left")
    ax.set_ylabel(unite)
    ax.xaxis.set_major_locator(MaxNLocator(integer=True))
    ax.xaxis.set_major_formatter(FuncFormatter(lambda x, _: f"{int(x)}"))
    ax.yaxis.set_major_formatter(FuncFormatter(virgule))
    ax.set_xlim(2020.6, 2025.4)
    ax.grid(alpha=0.25)
    ax.spines[["top", "right"]].set_visible(False)
    ax.legend(frameon=False)
    fig.text(0.01, 0.01, "Source : publications des banques (voir data/sources.csv). "
             "Point absent = non vérifié, pas zéro.", fontsize=8, color="#666")
    fig.tight_layout(rect=(0, 0.03, 1, 1))
    fig.savefig(OUT / f"{col}.png", dpi=170)
    plt.close(fig)

df.groupby("banque")[list(INDICATEURS)].agg(["count", "mean", "min", "max"]).to_csv(
    OUT / "statistiques_descriptives.csv")
print("Terminé. Graphiques et tableaux dans reports/.")
