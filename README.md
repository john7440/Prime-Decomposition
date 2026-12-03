# Décomposition en facteurs premiers

Exercice Python qui décompose des entiers positifs en facteurs premiers, en conservant les répétitions. Par exemple, `926 = 2 × 463`.

## Lancer les exemples

Python 3 suffit. Depuis la racine du dépôt :

```bash
python prime_decomp.py
```

Le script affiche les décompositions d’une liste de nombres prédéfinis. Il ne demande pas de saisie.

## Algorithme

- `eratosthenes(n)` génère les nombres premiers jusqu’à `n` avec le crible d’Ératosthène.
- `is_prime(n)` écarte les multiples de 2 et de 3, puis vérifie les diviseurs candidats de la forme `6k ± 1`.
- `decomposition_by_prime_number(num)` divise successivement par les nombres premiers et s’arrête plus tôt si le reste est premier.

Le tout se trouve dans [`prime_decomp.py`](prime_decomp.py). La fonction `tests()` affiche les exemples, sans assertion ni suite de tests automatisés.
