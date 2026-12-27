# European Banking Performance & Risk

How have BNP Paribas, Société Générale and Crédit Agricole Group done since 2021? I compared five indicators taken from their own publications: revenue, net income, CET1 ratio, cost/income ratio and ROTE.

![Net income, Group share](reports/net_income_group_share_eur_m.png)

## What I found

- **BNP Paribas** grew its net income every year, from €9.5bn in 2021 to €12.2bn in 2025. It is the largest of the three, with €51.2bn of revenue in 2025.
- **Société Générale** had a bad 2022: €1.8bn of net income, hit by its exit from Russia. It then rebuilt, reaching a record €6.0bn in 2025. Its cost/income ratio fell from 73.8% in 2023 to 63.6% in 2025, the biggest improvement in the panel.
- **Crédit Agricole Group** has by far the most capital: a CET1 ratio of 17.4% at end-2025, against 12.6% for BNP Paribas and 13.5% for Société Générale.

## Before comparing the banks

The figures are not always measured the same way, so I did not rank the banks. The main traps:

- Société Générale's 2021 figures are on the old accounting basis; 2022 onwards is restated under IFRS 17.
- For BNP Paribas 2023, I kept the reported figures, not the "distributable" ones the bank also publishes.
- Société Générale's 2025 ROTE (10.2%) includes gains on asset sales. Without them it is 9.6%.
- Crédit Agricole **Group** (with the regional banks) is not Crédit Agricole **S.A.** (the listed entity). Their CET1 ratios are very different: 17.4% vs 11.8% in 2025.

## How the data was handled

- Every row keeps its source document and a short note.
- A value I could not verify stays blank. It is never replaced by zero or estimated.
- Sources are listed in `data/sources.csv`, mostly annual reports and results press releases.

## Files

| File | Content |
|---|---|
| `data/bank_kpis.csv` | 13 bank-year rows with sources and notes |
| `data/sources.csv` | Source register with links |
| `src/analysis.py` | Coverage checks and one chart per indicator |
| `sql/analysis.sql` | Coverage, year-on-year growth, audit of missing values |
| `notebooks/analysis.ipynb` | Short guided notebook |
| `banking_analysis.xlsx` | Data, sources, definitions and a dashboard with 5 charts |
| `executive_report.docx` | 4-page analytical note |
| `executive_presentation.pptx` | 9-slide presentation |
| `reports/` | Charts and summary tables |

## Run it

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python src/analysis.py
```

## Limits

- Crédit Agricole Group is only covered from 2023, and some 2023 values are still blank.
- BNP Paribas cost/income for 2021–2022 and ROTE before 2025 are missing.
- Next step: add page references for each figure, then extend the panel to BPCE and Crédit Mutuel.

Educational project based on public information. Not an investment recommendation.
