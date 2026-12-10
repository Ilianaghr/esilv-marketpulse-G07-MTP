# MarketPulse — Antoine Mai

Python, Git, Linux · ESILV A4 · Groupe G07-MTP · [`sendyourcode`](https://github.com/sendyourcode)

Ce dépôt présente les étapes du projet MarketPulse à partir de la comparaison AAPL–S&P 500. Chaque ligne ouvre la version du TD et, quand elle existe, la contribution ou la revue d’origine. Les versions issues du travail d’équipe conservent leurs commits d’origine.

## Versions TD01 à TD13

| TD | Version | Travail et preuve |
|---|---|---|
| 01 | [Ouvrir TD01](https://github.com/Ilianaghr/esilv-marketpulse-G07-MTP/tree/reprise/sendyourcode-td01) | Prise en main, exécution du starter et [rapport collectif](TD01_Rendu_MarketPulse_G07_MTP.pdf). |
| 02 | [Ouvrir TD02](https://github.com/Ilianaghr/esilv-marketpulse-G07-MTP/tree/reprise/sendyourcode-td02) | Chargement JSON et CSV. Premier et dernier cours numériques pour AAPL et SP500. |
| 03 | [Ouvrir TD03](https://github.com/Ilianaghr/esilv-marketpulse-G07-MTP/tree/reprise/sendyourcode-td03) | Diff, indexation, commit et inspection. [Journal TD03](docs/reprise/TD03.txt). |
| 04 | [Ouvrir TD04](https://github.com/Ilianaghr/esilv-marketpulse-G07-MTP/tree/reprise/sendyourcode-td04) | Affichage des dates, branche de fonctionnalité et fusion locale. [Journal TD04](docs/reprise/TD04.txt). |
| 05 | [Ouvrir TD05](https://github.com/Ilianaghr/esilv-marketpulse-G07-MTP/tree/reprise/sendyourcode-td05) | Affichage du marché des deux séries. [PR 3](https://github.com/Ilianaghr/esilv-marketpulse-G07-MTP/pull/3). |
| 06 | [Ouvrir TD06](https://github.com/Ilianaghr/esilv-marketpulse-G07-MTP/tree/reprise/sendyourcode-td06) | État après fusion de la PR 3 approuvée et [revue de la PR 5](https://github.com/Ilianaghr/esilv-marketpulse-G07-MTP/pull/5#pullrequestreview-5895127069). |
| 07 | [Ouvrir TD07](https://github.com/Ilianaghr/esilv-marketpulse-G07-MTP/tree/reprise/sendyourcode-td07) | Alignement des séries, rendements, performance relative et base 100. |
| 08 | [Ouvrir TD08](https://github.com/Ilianaghr/esilv-marketpulse-G07-MTP/tree/reprise/sendyourcode-td08) | Fournisseur Yahoo Finance. [PR 10](https://github.com/Ilianaghr/esilv-marketpulse-G07-MTP/pull/10). |
| 09 | [Ouvrir TD09](https://github.com/Ilianaghr/esilv-marketpulse-G07-MTP/tree/reprise/sendyourcode-td09) | Mapping Bloomberg en mode APPROVED_SAMPLE. [PR 11](https://github.com/Ilianaghr/esilv-marketpulse-G07-MTP/pull/11). |
| 10 | [Ouvrir TD10](https://github.com/Ilianaghr/esilv-marketpulse-G07-MTP/tree/reprise/sendyourcode-td10) | Fournisseur Bloomberg, 42 lignes vérifiées et résultat partagé. |
| 11 | [Ouvrir TD11](https://github.com/Ilianaghr/esilv-marketpulse-G07-MTP/tree/reprise/sendyourcode-td11) | Tableau de bord qui affiche les indicateurs et les courbes du résultat partagé. |
| 12 | [Ouvrir TD12](https://github.com/Ilianaghr/esilv-marketpulse-G07-MTP/tree/reprise/sendyourcode-td12) | Installation reproductible et [Checkpoint C](evidence/checkpoint-c/sendyourcode/). |
| 13 | [Ouvrir TD13](https://github.com/Ilianaghr/esilv-marketpulse-G07-MTP/tree/reprise/sendyourcode-td13) | Lint, tests et calcul SemVer. [CI du groupe](https://github.com/Ilianaghr/esilv-marketpulse-G07-MTP/actions) · [Tags publiés](https://github.com/Ilianaghr/esilv-marketpulse-G07-MTP/tags). |

[Checkpoint A](evidence/checkpoint-a/sendyourcode/) · [Checkpoint B](evidence/checkpoint-b/sendyourcode/) · [Checkpoint C](evidence/checkpoint-c/sendyourcode/) · [PR de revue de la reprise](https://github.com/Ilianaghr/esilv-marketpulse-G07-MTP/pull/27)

## Install and run MarketPulse (TD12)

Depuis la racine d’un clone, avec Python 3.12.

```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m pip check
python src/main.py
python src/dashboard.py
```

Ouvrir l’adresse indiquée par Dash. Le mode **Bloomberg stage — APPROVED_SAMPLE** utilise l’échantillon local du cours. Les deux séries couvrent 21 séances quotidiennes communes. Le terminal et le tableau de bord affichent **+6,48 %** pour AAPL, **+2,15 %** pour SP500 et **+4,33 points** d’écart. À partir du TD10, le terminal accepte aussi `--provider yahoo`, qui utilise des données distantes.

## Vérifications TD13

```bash
ruff check .
ruff format --check .
pytest -q
./scripts/next_version.sh
```

[Guide de la CI et du versionnage](docs/TD13_CI.md). Les tags publiés correspondent aux exécutions du workflow Release sur le `main` du groupe. Les nouveaux tags suivent le format `MAJOR.MINOR.PATCH`.
