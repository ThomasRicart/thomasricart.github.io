# Eval 04 – Listes – Corrigé (Première NSI)

## Exercice 1 (4 points)

**1. Valeurs des expressions** (`notes = [12, 15, 9, 18, 14, 15]`)

| Expression | Valeur |
|---|---|
| `notes[0]` | `12` |
| `notes[3]` | `18` |
| `notes[-1]` | `15` |
| `notes[6]` | **Erreur** (`IndexError: list index out of range`) : les indices valides vont de 0 à 5 |
| `len(notes)` | `6` |
| `notes[1:4]` | `[15, 9, 18]` (indices 1, 2 et 3 ; l'indice 4 est exclu) |

**2.** La valeur 9 se trouve à l'indice **2**.

**3.** La valeur 15 apparaît aux indices **1** et **5**.

**4. Modifications**

```python
notes[2] = 11
notes[-1] = notes[0] + notes[-1]   # 12 + 15 = 27
# notes vaut alors [12, 15, 11, 18, 14, 27]
```

*Barème proposé : Q1 1,5 pt (0,25 par expression) ; Q2 0,5 pt ; Q3 1 pt ; Q4 1pt.*

---

## Exercice 2 (1 point)

| `i` | `ma_liste[i]` |
|---|---|
| 0 | 4 |
| 1 | 8 |
| 2 | 7 |
| 3 | 9 |
| 4 | 4 |

`range(0, len(ma_liste))` vaut `range(0, 5)` : `i` prend les valeurs 0 à 4 (5 exclu).
Le programme affiche les éléments un par ligne : 4, 8, 7, 9, 4.

*Barème proposé : 0,2 pt par ligne.*

---

## Exercice 3 (5 points)

### Question 1 (1,5 pt)

```python
def somme_notes(L):
    """Renvoie la somme des notes de la liste L."""
    somme = 0
    for i in range(len(L)):
        somme = somme + L[i]
    return somme

assert somme_notes([12, 15, 10, 18, 14, 15]) == 84
```

Variante (parcours par éléments) : `for note in L: somme = somme + note`.

### Question 2 (1 pt)

```python
L = [12, 15, 10, 18, 14, 15]
moyenne = somme_notes(L) / len(L)
print(moyenne)   # 14.0
```

Il faut utiliser `/` (division flottante) : avec `//` on obtiendrait `14` et non `14.0`.

### Question 3 (1 pt)

```python
def compte_notes(L):
    """Renvoie le nombre de notes supérieures ou égales à 15 dans la liste L."""
    compteur = 0
    for note in L:
        if note >= 15:
            compteur = compteur + 1
    return compteur

assert compte_notes([12, 15, 10, 18, 14, 15]) == 3
```

Erreur fréquente : écrire `> 15` (le test renvoie alors 1 au lieu de 3).

### Question 4 (1,5 pt)

```python
def max_note(L):
    """Renvoie la note maximale de la liste L."""
    maximum = L[0]
    for i in range(1, len(L)):
        if L[i] > maximum:
            maximum = L[i]
    return maximum

assert max_note([12, 15, 10, 18, 14, 15]) == 18
```

On initialise avec `L[0]` (et non avec 0), ce qui reste correct quelle que soit la liste non vide.

### Question 5 (0 pt)

```python
def est_triee(L):
    """Renvoie True si la liste L est triée par ordre croissant, False sinon."""
    for i in range(len(L) - 1):
        if L[i] > L[i + 1]:
            return False
    return True

assert est_triee([10, 12, 14, 15, 18]) == True
assert est_triee([12, 15, 10, 18, 14, 15]) == False
```

Erreurs fréquentes :
- `range(len(L))` : `L[i + 1]` provoque un `IndexError` à la dernière itération ;
- `return True` placé dans la boucle (dans un `else`) : on conclut après la première paire ;
- comparaison stricte `>=` à la place de `>` : une liste avec doublons serait jugée non triée ;
- oublier que le `return True` doit être **après** la boucle.