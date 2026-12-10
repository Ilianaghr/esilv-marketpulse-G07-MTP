# Checkpoint C — sendyourcode

MarketPulse G07-MTP · Antoine Mai · 10 décembre 2026

Exécution sur un clone neuf de [`main` à `8ec6e14`](https://github.com/Ilianaghr/esilv-marketpulse-G07-MTP/commit/8ec6e1402094dc264d20b6bccf297ce274c27bc7).

## Contribution individuelle

- [TD09 · PR 11](https://github.com/Ilianaghr/esilv-marketpulse-G07-MTP/pull/11) — documentation du [mapping Bloomberg](../../../docs/BLOOMBERG_FIELD_MAPPING.md) pour AAPL et SP500. Les 42 lignes normalisées correspondent au JSON de référence, dont les 21 volumes nuls du S&P 500.
- [TD10 · revue de la PR 13](https://github.com/Ilianaghr/esilv-marketpulse-G07-MTP/pull/13#pullrequestreview-6089693737) — vérification du fournisseur et du résultat partagé.
- [TD11 · revue de la PR 14](https://github.com/Ilianaghr/esilv-marketpulse-G07-MTP/pull/14#pullrequestreview-6089755196) — vérification des indicateurs de Dash et des deux séries en base 100.
- [TD12 · revue de la PR 15](https://github.com/Ilianaghr/esilv-marketpulse-G07-MTP/pull/15#pullrequestreview-6090070944) — vérification de l’installation et des deux commandes d’exécution.

## Résultat de la vérification

Le mode **Bloomberg stage — APPROVED_SAMPLE** utilise un [jeu pédagogique local](../../../data/sample/bloomberg_reference_sample.json). L’alignement donne 21 séances quotidiennes communes, du 1ᵉʳ au 30 septembre 2026.

| Indicateur | AAPL | SP500 |
|---|---:|---:|
| Rendement sur la période | +6,48 % | +2,15 % |
| Base 100 au début | 100,00 | 100,00 |
| Base 100 à la fin | 106,48 | 102,15 |

Le terminal et Dash affichent un écart de **+4,33 points de pourcentage**. Les deux consultent le résultat de `build_market_snapshot()`. Les courbes de Dash contiennent chacune 21 points.

## Reproduction

Depuis la racine d’un clone neuf, avec Python 3.12.

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m pip check
python src/main.py
python src/dashboard.py
```

L’installation a réussi avec Python 3.12.13 et `pip check` n’a signalé aucune dépendance cassée. La page Dash et son endpoint de disposition ont répondu avec le statut HTTP 200.

## Preuves

| Fichier | Contenu |
|---|---|
| [01_final_market_data.png](01_final_market_data.png) | Sortie enregistrée de `python src/main.py` sur `main`. |
| [02_dash_dashboard.png](02_dash_dashboard.png) | Tableau de bord en cours d’exécution, avec les indicateurs et les courbes. |
| [03_final_pull_request.png](03_final_pull_request.png) | PR 11 de `sendyourcode`, approuvée par Iliana et fusionnée. |
| [04_reproducible_run.png](04_reproducible_run.png) | Journal enregistré du clone, de l’installation et des vérifications HTTP. |
