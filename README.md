# Performance et solidité de 3 banques françaises

Comment s'en sortent BNP Paribas, Société Générale et le Groupe Crédit Agricole depuis 2021 ? J'ai comparé cinq indicateurs tirés de leurs propres publications : le produit net bancaire, le résultat net, le ratio CET1, le coefficient d'exploitation et le ROTE.

![Résultat net part du Groupe](reports/resultat_net_pdg_m_eur.png)

## Ce que j'ai trouvé

- **BNP Paribas** a augmenté son résultat net chaque année, de 9,5 Md€ en 2021 à 12,2 Md€ en 2025. C'est la plus grosse des trois, avec 51,2 Md€ de produit net bancaire en 2025.
- **Société Générale** a eu une mauvaise année 2022 : 1,8 Md€ de résultat net, plombé par sa sortie de Russie. Elle est ensuite remontée jusqu'à un record de 6,0 Md€ en 2025. Son coefficient d'exploitation est passé de 73,8 % en 2023 à 63,6 % en 2025 : c'est la plus forte amélioration des trois.
- **Le Groupe Crédit Agricole** est de loin le plus solide : un ratio CET1 de 17,4 % fin 2025, contre 12,6 % pour BNP Paribas et 13,5 % pour Société Générale.

## Avant de comparer les banques

Les chiffres ne sont pas toujours calculés de la même façon, donc je n'ai pas fait de classement. Les principaux pièges :

- Les chiffres 2021 de Société Générale sont dans l'ancienne norme comptable ; à partir de 2022, ils sont retraités en IFRS 17.
- Pour BNP Paribas en 2023, j'ai gardé les chiffres publiés, pas les chiffres « distribuables » que la banque publie aussi.
- Le ROTE 2025 de Société Générale (10,2 %) inclut des plus-values de cession. Sans elles, il est de 9,6 %.
- Le **Groupe** Crédit Agricole (avec les caisses régionales) n'est pas Crédit Agricole **S.A.** (l'entité cotée en bourse). Leurs CET1 sont très différents : 17,4 % contre 11,8 % en 2025.

## Comment les données sont traitées

- Chaque ligne garde sa source et une courte note.
- Une valeur que je n'ai pas pu vérifier reste vide. Elle n'est jamais remplacée par zéro ni estimée.
- Les sources sont listées dans `data/sources.csv` : surtout des rapports annuels et des communiqués de résultats.

## Fichiers

| Fichier | Contenu |
|---|---|
| `data/bank_kpis.csv` | 13 lignes banque-année, avec source et note |
| `data/sources.csv` | Registre des sources, avec les liens |
| `src/analysis.py` | Contrôle de couverture et un graphique par indicateur |
| `sql/analysis.sql` | Couverture, croissance annuelle, contrôle des valeurs manquantes |
| `notebooks/analysis.ipynb` | Notebook guidé |
| `analyse_banques.xlsx` | Données, sources, définitions et tableau de bord avec 5 graphiques |
| `rapport_analyse.docx` | Note d'analyse de 4 pages |
| `presentation.pptx` | Présentation de 9 slides |
| `reports/` | Graphiques et tableaux de synthèse |

## Lancer le projet

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python src/analysis.py
```

## Limites

- Le Groupe Crédit Agricole n'est couvert qu'à partir de 2023, et certaines valeurs 2023 sont encore vides.
- Il manque le coefficient d'exploitation de BNP Paribas en 2021–2022 et son ROTE avant 2025.
- Suite : ajouter la page source de chaque chiffre, puis élargir à BPCE et au Crédit Mutuel.

Projet personnel à partir d'informations publiques. Ce n'est pas une recommandation d'investissement.
