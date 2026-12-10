# API et Web Services - TP

## TP1 - Utilisation d'une API (TMDB avec Postman)

- Collection Postman : [TP1/TP1 - TMDB.postman_collection.json](TP1/TP1%20-%20TMDB.postman_collection.json)
- Documentation publiée : https://documenter.getpostman.com/view/34259346/2sBYPy1Wcu

Pour l'utiliser : dans Postman, Import du fichier de la collection, puis mettre une clé API TMDB dans la variable `api_key` de la collection.

**Exercice 6** : Leonardo DiCaprio a l'ID TMDB 6193. Parmi les films étudiés, les trois mieux notés sont Inception (8.37), Shutter Island (8.19) et Django Unchained (8.19).

**Exercice 7** : oui, l'URL est publiée et accessible depuis le web : https://documenter.getpostman.com/view/34259346/2sBYPy1Wcu

## TP2 - Scripter avec une API REST (JSONPlaceholder)

Prérequis : Python 3.10+ et `pip install requests`.

| Exercice | Fichier |
|---|---|
| 1 | `ex1.py` |
| 2 | `ex2.py` |
| 3 | `ex3.py` |
| 4 | `ex4.py`, `blog.py` |
| 5 | `ex5.py` |
| 6 | `api.py`, `rapport.py` (génère `rapport.csv` et `rapport.json`) |

Exécution, depuis le dossier `TP2` :

```
python ex1.py
python blog.py lire 5
python rapport.py
```
