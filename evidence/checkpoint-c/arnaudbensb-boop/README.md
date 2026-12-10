# Checkpoint C · Arnaud Bensimhon

La reprise individuelle rétablit la commande CSV et ajoute deux tests sur les données et le tableau de bord. Le fournisseur Bloomberg et la vue Dash proviennent du travail commun.

- **TD09.** Le fichier de référence associe AAPL à `AAPL US Equity` et SP500 à `SPX Index`. La date et les cours viennent de chaque observation. Le ticker vient de sa série parente.
- **TD10.** Le test compare les 42 lignes normalisées avec le JSON attendu, y compris les volumes nuls de l’indice. Le mode utilisé est `APPROVED_SAMPLE`.
- **TD11.** Le test lit les deux traces de Dash et compare chaque date et chaque niveau aux séries en base 100 du fichier CSV fourni.
- **TD12.** Le mode par défaut fonctionne avec l’échantillon local. Le nouvel argument `--provider csv` permet aussi de rejouer les premiers TD avec le même calcul.

[Résultat du terminal](01_final_market_data.png) · [Tableau de bord](02_dash_dashboard.png) · [Journal du clone de contrôle](04_reproducible_run.png).

Du 1er au 30 septembre 2026, les 21 séances communes donnent +6,48 % pour Apple et +2,15 % pour le S&P 500. L’écart est de +4,33 points. Les courbes finissent à 106,48 et 102,15.

Le contrôle a été effectué sur un clone propre avec Python 3.12 et des dépendances installées dans un environnement neuf. Les 11 tests passent. Le terminal, la page Dash et son contenu répondent correctement.

[Pull request individuelle nº 28](03_final_pull_request.png) · Branche ArnaudBensimhon vers main, revue demandée à Iliana.
