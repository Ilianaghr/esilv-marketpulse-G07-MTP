# Reprise individuelle — sendyourcode

Exercices repris le 10 décembre 2026 à partir du starter MarketPulse. Les branches suivantes identifient les étapes de cette reprise.

| TD | Version | Vérification |
|---|---|---|
| 02 | [`reprise/sendyourcode-td02`](https://github.com/Ilianaghr/esilv-marketpulse-G07-MTP/tree/reprise/sendyourcode-td02) | Chargement JSON et CSV. Premier et dernier cours numériques sur 21 observations par série. |
| 03 | [`reprise/sendyourcode-td03`](https://github.com/Ilianaghr/esilv-marketpulse-G07-MTP/tree/reprise/sendyourcode-td03) | Diff, indexation, commit et inspection. [Journal](TD03.txt). |
| 04 | [`reprise/sendyourcode-td04`](https://github.com/Ilianaghr/esilv-marketpulse-G07-MTP/tree/reprise/sendyourcode-td04) | Branche de fonctionnalité, comparaison, fusion locale et affichage des dates. [Journal](TD04.txt). |
| 07 | [`reprise/sendyourcode-td07`](https://github.com/Ilianaghr/esilv-marketpulse-G07-MTP/tree/reprise/sendyourcode-td07) | Dates communes, rendements, écart et deux séries en base 100. |
| 10 | [`reprise/sendyourcode-td10`](https://github.com/Ilianaghr/esilv-marketpulse-G07-MTP/tree/reprise/sendyourcode-td10) | Les 42 lignes normalisées correspondent à la référence. Le terminal lit le snapshot partagé. |
| 11 | [`reprise/sendyourcode-td11`](https://github.com/Ilianaghr/esilv-marketpulse-G07-MTP/tree/reprise/sendyourcode-td11) | Dash affiche les mêmes indicateurs que le terminal et les 21 points de chaque courbe. |

Les branches TD02 à TD07 se lancent depuis leur racine avec `python src/main.py`. Le TD02 guide l’exercice Git du TD03. Le commit qui intègre le code TD02 est donc le commit inspecté au TD03.

Depuis la version TD11, installer les dépendances dans un venv puis exécuter les deux commandes.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python src/main.py
python src/dashboard.py
```

Le mode par défaut est **Bloomberg stage — APPROVED_SAMPLE**. L’échantillon local comporte 21 observations communes du 1ᵉʳ au 30 septembre 2026. Les rendements sont de +6,48 % pour AAPL et +2,15 % pour SP500. L’écart est de +4,33 points.

L’affichage du marché, le fournisseur Yahoo et le mapping Bloomberg reprennent les contributions des [PR 3](https://github.com/Ilianaghr/esilv-marketpulse-G07-MTP/pull/3), [PR 10](https://github.com/Ilianaghr/esilv-marketpulse-G07-MTP/pull/10) et [PR 11](https://github.com/Ilianaghr/esilv-marketpulse-G07-MTP/pull/11).
