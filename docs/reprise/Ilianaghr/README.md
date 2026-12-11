# Reprise individuelle — Ilianaghr

MarketPulse, équipe G07-MTP. Les TD02, TD03, TD07, TD08 et TD09 ont été repris le 10 décembre 2026 dans des branches d’exercice. Le tableau distingue ces nouvelles exécutions des contributions déjà publiées lors des étapes précédentes.

| TD | Travail et preuve |
|---|---|
| 01 | Prise en main, exécution sous Linux dans le Codespace et rapport d’équipe. [Dépôt du rapport sous Ilianaghr](https://github.com/Ilianaghr/esilv-marketpulse-G07-MTP/commit/2b63277). |
| 02 | Réimplémentation du résumé CSV/JSON depuis le starter `5207db8`. Une fonction commune affiche les premiers et derniers cours numériques des 21 lignes de chaque ticker. [Commit 7311581](https://github.com/Ilianaghr/esilv-marketpulse-G07-MTP/commit/7311581). |
| 03 | Inspection du diff TD02, sélection du fichier, vérification de l’index, commit et inspection de l’historique. [Sorties de la session Git](TD03.txt). |
| 04 | Affichage des dates et fusion locale de la branche. [Compte rendu](../../TD04_Compte_rendu.md) et [Checkpoint A](../../../evidence/checkpoint-a/Ilianaghr/README.md). |
| 05 | Amélioration du README sur une branche et ouverture d’une PR attribuée à Ilianaghr. [PR nº 5](https://github.com/Ilianaghr/esilv-marketpulse-G07-MTP/pull/5). |
| 06 | Revue technique de la contribution d’Arnaud. Antoine a relu la PR nº 5 avant sa fusion. [Revue publiée](https://github.com/Ilianaghr/esilv-marketpulse-G07-MTP/pull/4#pullrequestreview-5895167194). |
| 07 | Réimplémentation de la normalisation CSV, de l’alignement et des calculs. [PR nº 29](https://github.com/Ilianaghr/esilv-marketpulse-G07-MTP/pull/29) et [sortie CSV](TD07.txt). |
| 08 | Réimplémentation du fournisseur Yahoo et vérification sur de nouvelles données des deux symboles. [PR nº 30](https://github.com/Ilianaghr/esilv-marketpulse-G07-MTP/pull/30), [sortie terminal](TD08.txt) et [exemples normalisés](TD08_lignes_canoniques.txt). |
| 09 | Reprise du mapping en mode `APPROVED_SAMPLE`. Les 42 lignes reconstruites correspondent exactement au JSON attendu. [PR nº 31](https://github.com/Ilianaghr/esilv-marketpulse-G07-MTP/pull/31) et [contrôle](TD09.txt). |
| 10 | Fournisseur Bloomberg sur échantillon et résultat partagé `build_market_snapshot()`. [PR nº 13](https://github.com/Ilianaghr/esilv-marketpulse-G07-MTP/pull/13). |
| 11 | Tableau de bord Dash fondé sur le résultat partagé. [PR nº 14](https://github.com/Ilianaghr/esilv-marketpulse-G07-MTP/pull/14). |
| 12 | Documentation d’installation, test sur un clone neuf et preuves. [PR nº 15](https://github.com/Ilianaghr/esilv-marketpulse-G07-MTP/pull/15) et [Checkpoint C](../../../evidence/checkpoint-c/Ilianaghr/README.md). |
| 13 | Correction du lint, tests obligatoires, versionnement automatique et validation du scénario de publication. [PR nº 17](https://github.com/Ilianaghr/esilv-marketpulse-G07-MTP/pull/17), [PR nº 18](https://github.com/Ilianaghr/esilv-marketpulse-G07-MTP/pull/18), [PR nº 19](https://github.com/Ilianaghr/esilv-marketpulse-G07-MTP/pull/19) et [tags générés](https://github.com/Ilianaghr/esilv-marketpulse-G07-MTP/tags). |

## Reproduire les exercices repris

Exécuter les commandes depuis la racine d’une copie du dépôt. Les branches de reprise conservent les versions successives des exercices. Les PR 29 à 31 ont été fusionnées dans l’ordre sur la [branche d’intégration individuelle](https://github.com/Ilianaghr/esilv-marketpulse-G07-MTP/tree/reprise/ilianaghr-integration). Les commandes ci-dessous s’appliquent à chaque version.

| Version de l’exercice | Commande |
|---|---|
| [TD02–TD03](https://github.com/Ilianaghr/esilv-marketpulse-G07-MTP/tree/practice/ilianaghr-td02-03) | `python3 src/main.py` |
| [TD07](https://github.com/Ilianaghr/esilv-marketpulse-G07-MTP/tree/reprise/ilianaghr-td07) | `python3 src/main.py` |
| [TD08](https://github.com/Ilianaghr/esilv-marketpulse-G07-MTP/tree/reprise/ilianaghr-td08) | `python3 -m pip install -r requirements.txt` dans un environnement virtuel, puis `python3 src/main.py` avec accès à Yahoo Finance |
| [TD09](https://github.com/Ilianaghr/esilv-marketpulse-G07-MTP/tree/reprise/ilianaghr-td09) | Lire `docs/BLOOMBERG_FIELD_MAPPING.md` et les deux fichiers Bloomberg dans `data/sample/` |

Le TD07 sur CSV donne +6,48 % pour AAPL, +2,15 % pour SP500 et +4,33 points d’écart. La récupération Yahoo du TD08 a donné 21 séances communes du 11 novembre au 10 décembre 2026. La fenêtre et les chiffres dépendent de la date de récupération. Le TD09 utilise l’échantillon local approuvé.

Les journaux contiennent les sorties réelles de cette reprise. Les preuves plus anciennes restent dans les checkpoints [A](../../../evidence/checkpoint-a/Ilianaghr/README.md), [B](../../../evidence/checkpoint-b/Ilianaghr/README.md) et [C](../../../evidence/checkpoint-c/Ilianaghr/README.md).
