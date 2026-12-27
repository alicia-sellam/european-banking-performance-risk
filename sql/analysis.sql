-- Charger data/bank_kpis.csv dans une table bank_kpis.
-- SQL standard, compatible PostgreSQL. NULL = valeur non vérifiée ou non publiée.

-- 1. Nombre d'années disponibles par banque et par indicateur
SELECT banque, COUNT(*) AS annees,
       COUNT(pnb_m_eur) AS annees_pnb,
       COUNT(resultat_net_pdg_m_eur) AS annees_resultat,
       COUNT(cet1_pct) AS annees_cet1,
       COUNT(coef_exploitation_pct) AS annees_coef_exploitation,
       COUNT(rote_pct) AS annees_rote
FROM bank_kpis GROUP BY banque ORDER BY banque;

-- 2. Croissance annuelle du PNB pour chaque banque
-- (à lire seulement quand deux années consécutives existent)
WITH x AS (
  SELECT banque, annee, pnb_m_eur,
         LAG(pnb_m_eur) OVER (PARTITION BY banque ORDER BY annee) AS pnb_annee_precedente
  FROM bank_kpis
)
SELECT banque, annee, pnb_m_eur, pnb_annee_precedente,
       CASE WHEN pnb_annee_precedente IS NOT NULL AND pnb_annee_precedente <> 0
            THEN ROUND(100.0 * (pnb_m_eur / pnb_annee_precedente - 1), 2) END AS croissance_pct
FROM x ORDER BY banque, annee;

-- 3. Solidité et rentabilité année par année
SELECT banque, annee, cet1_pct, coef_exploitation_pct, rote_pct
FROM bank_kpis ORDER BY annee, banque;

-- 4. Lignes avec au moins une valeur manquante, avec leur source et leur note
SELECT banque, annee, source, notes
FROM bank_kpis
WHERE pnb_m_eur IS NULL OR resultat_net_pdg_m_eur IS NULL
   OR cet1_pct IS NULL OR coef_exploitation_pct IS NULL OR rote_pct IS NULL
ORDER BY banque, annee;
