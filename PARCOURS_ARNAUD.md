# MarketPulse · Arnaud Bensimhon

MarketPulse compare Apple (AAPL) au S&P 500 (SP500) sur les dates de cotation communes. Cette version individuelle reprend le projet G07-MTP et conserve son historique.

## Lancer le projet

Depuis la racine du dépôt, avec Python 3.12, créer un environnement avec `python -m venv .venv`. Sous PowerShell, l’activer avec `.\.venv\Scripts\Activate.ps1`. Sous Linux ou macOS, utiliser `source .venv/bin/activate`.

```sh
python -m pip install -r requirements.txt
python src/main.py
python src/dashboard.py
```

Ouvrir l’adresse locale affichée par le tableau de bord. Ctrl+C arrête le serveur. Le mode par défaut lit l’échantillon Bloomberg pédagogique `APPROVED_SAMPLE`. Après installation, ce mode fonctionne hors connexion.

Pour le TD02 et le TD07, utiliser `python src/main.py --provider csv`. Pour le TD08, utiliser `python src/main.py --provider yahoo` avec une connexion réseau. Cette dernière commande demande un mois de cours quotidiens et conserve le ticker interne SP500 pour l’indice.

## Résultat de référence

L’échantillon du 1er au 30 septembre 2026 contient 21 séances communes. AAPL passe de 250,00 à 266,20 USD (+6,48 %). Le S&P 500 passe de 6 600 à 6 742 (+2,15 %). AAPL surperforme donc l’indice de 4,33 points. Les deux courbes partent de 100 pour permettre la comparaison sur une même échelle.

## Parcours des TD

| TD | Travail et fichiers à consulter |
|---|---|
| 01 · Environnement | [Rendu du groupe](TD01_Rendu_MarketPulse_G07_MTP.pdf), [membres](TEAM.md) et fichiers de départ dans `data/sample/`. |
| 02 · Python | [Compte rendu](CR_TD02_MarketPulse.pdf). La lecture CSV convertit les prix en nombres et sépare les lignes par ticker. |
| 03 · Git local | [Compte rendu](docs/TD03_Compte_rendu.md) et [journal des commandes](docs/TD03_Journal_commandes.txt). |
| 04 · Branches et fusion | [Checkpoint A individuel](evidence/checkpoint-a/arnaudbensb-boop/README.md). |
| 05 · Pull request | Ajout du libellé CSV, PR nº 4. |
| 06 · Revue | Revue de la PR nº 3 sur l’affichage du marché. |
| 07 · Comparaison | [Calculs](src/analytics.py), PR nº 9. L’alignement précède les rendements et la base 100. |
| 08 · Acquisition distante | [Fournisseur](src/providers/yahoo_provider.py) et [checkpoint B individuel](evidence/checkpoint-b/arnaudbensb-boop/README.md). |
| 09 · Correspondance Bloomberg | [Table des champs](docs/BLOOMBERG_FIELD_MAPPING.md). |
| 10 · Normalisation | [Fournisseur](src/providers/bloomberg_provider.py). Le test individuel compare chaque ligne avec le résultat attendu. |
| 11 · Tableau de bord | [Vue Dash](src/dashboard.py). Le test individuel vérifie les dates et les valeurs des deux courbes. |
| 12 · Intégration | [Checkpoint C individuel](evidence/checkpoint-c/arnaudbensb-boop/README.md) et [tests d’intégration](tests/test_market_snapshot.py). |
| 13 · Intégration continue | [Validation individuelle](docs/TD13_ARNAUD.md) du lint, des tests et des tags automatiques du projet. |

Les rendus et revues antérieurs gardent l’attribution de l’historique commun. Les énoncés se trouvent dans [labs](labs/).

## Vérifier

```sh
python -m pip check
python -m pytest -q
python -m ruff check .
```

Le terminal et Dash lisent le même résultat de `build_market_snapshot()`. Les données de référence contiennent 42 observations, dont 21 volumes nuls pour l’indice.
