# TD13 — Intégration continue et versions

Chaque pull request passe par `lint`, puis par `test` si Ruff réussit. Après une fusion dans `main`, le workflow Release réutilise cette CI avant de calculer et de publier un éventuel tag annoté.

## Vérification en local

```bash
python -m pip install -r requirements.txt
ruff check .
ruff format --check .
pytest -q
./scripts/next_version.sh
```

Le script affiche la version proposée. Le job `tag` effectue la publication avec le jeton GitHub du workflow.

## Réponses aux questions

1. `ruff format --check` signale un écart sans réécrire les fichiers. Le correctif fait ainsi partie du commit que la CI vérifie.
2. Par défaut, pytest collecte les fonctions dont le nom commence par `test_`. Une fonction `check_result()` peut donc être ignorée alors que les autres tests passent.
3. Le calcul de version a besoin des tags atteignables et des commits entre le dernier tag et `HEAD`. Le lint et les tests se contentent des fichiers de la révision vérifiée.
4. Release appelle la même CI pour vérifier le commit exact qu’il va taguer. Exclure les pushes sur `main` du déclenchement direct évite deux CI indépendantes sur ce commit.

## Intégration et scénario GitHub

Intégrer dans l’ordre le correctif de lint, les tests et le workflow Release. Dès que les deux jobs sont disponibles sur `main`, protéger cette branche en exigeant une pull request et les vérifications `lint` et `test`. Pour les PR du scénario, utiliser **Squash and merge** et garder le titre Conventional Commits comme titre du commit.

| Titre de PR | Résultat attendu |
|---|---|
| `feat: ...` | Incrément mineur |
| `fix: ...` | Incrément correctif |
| `docs: ...` | Aucun nouveau tag |
| `fix: ...` avec un test volontairement cassé | Test rouge, fusion bloquée, aucun tag |
| `feat!: ...` | Incrément majeur |

Si un premier tag est créé au déploiement du workflow à partir des `feat:` déjà présents, partir de cette version pour vérifier les incréments suivants. Vérifier les tags créés par le workflow dans **Code → Tags** et les exécutions dans **Actions**.
