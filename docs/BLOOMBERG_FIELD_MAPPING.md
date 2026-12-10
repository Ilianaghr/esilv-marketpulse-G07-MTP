# TD09 — Mapping individuel Bloomberg

Mode utilisé **APPROVED_SAMPLE**. Le [JSON pédagogique](../data/sample/bloomberg_reference_sample.json) fournit les observations. Le fichier indique `is_live_bloomberg_output: false`. Les clés ci-dessous appartiennent à sa structure pédagogique. L’accès LIVE et ses noms de champs restent non vérifiés.

| Rôle | Ticker de MarketPulse | Identifiant Bloomberg dans le fichier | Observations inspectées |
|---|---|---|---:|
| Instrument | `AAPL` | `AAPL US Equity` | 21 |
| Benchmark | `SP500` | `SPX Index` | 21 |

Pour chaque élément de `series`, récupérer le ticker de la série, puis parcourir ses `observations`. L’identifiant Bloomberg sert à sélectionner la série en amont.

| Champ canonique | Source réelle dans le JSON | Valeur canonique |
|---|---|---|
| `date` | `observations[].observation_date` | Chaîne ISO `AAAA-MM-JJ` |
| `ticker` | `series[].canonical_ticker` de la série parente | `AAPL` ou `SP500` |
| `open` | `observations[].open_value` | `float` |
| `high` | `observations[].high_value` | `float` |
| `low` | `observations[].low_value` | `float` |
| `close` | `observations[].close_value` | `float` |
| `volume` | `observations[].volume_value` | `int` |

## Contrôle des deux séries

Les deux séries couvrent les mêmes 21 séances du 1ᵉʳ au 30 septembre 2026. La première observation AAPL a un cours de clôture de 250 et un volume de 38 000 000. La première observation SP500 clôture à 6600 avec un volume de 0. Tous les champs requis sont présents. Les 21 volumes nuls de SP500 sont des valeurs renseignées à conserver.

## Passage au TD10

Le fournisseur doit retourner une ligne canonique pour chaque observation, en conservant le ticker de la série parente. L’alignement et les calculs consomment ensuite ces lignes indépendamment du fournisseur. Pour la validation, comparer les 42 lignes par paire `(ticker, date)` au [JSON canonique attendu](../data/sample/bloomberg_reference_expected.json).
