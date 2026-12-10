import time
import requests

BASE_URL = "https://jsonplaceholder.typicode.com"

# 1.
reponse = requests.get(f"{BASE_URL}/todos", params={"userId": 3, "completed": "true"})
print(reponse.url)

# 2.
todos = requests.get(f"{BASE_URL}/todos", params={"userId": 5}).json()
terminees = sum(t["completed"] for t in todos)
print(f"Utilisateur 5 : {terminees} terminées, {len(todos) - terminees} non terminées")

# 3a. une requête par utilisateur
debut = time.time()
for user_id in range(1, 11):
    todos = requests.get(f"{BASE_URL}/todos", params={"userId": user_id}).json()
    taux = sum(t["completed"] for t in todos) / len(todos) * 100
    print(f"Utilisateur {user_id} : {taux:.1f} %")
duree_a = time.time() - debut

# 3b. une seule requête puis regroupement
debut = time.time()
groupes = {}
for t in requests.get(f"{BASE_URL}/todos").json():
    groupes.setdefault(t["userId"], []).append(t["completed"])
for user_id, etats in groupes.items():
    print(f"Utilisateur {user_id} : {sum(etats) / len(etats) * 100:.1f} %")
duree_b = time.time() - debut

# 4.
print(f"Méthode a : {duree_a:.2f} s, méthode b : {duree_b:.2f} s")
# La méthode a est plus lente car elle fait 10 allers-retours réseau, chacun avec sa latence.
# La méthode b ne paie la latence qu'une fois et le regroupement en Python est quasi instantané.

# 5.
for post in requests.get(f"{BASE_URL}/posts", params={"_limit": 10, "_page": 2}).json():
    print(post["id"], post["title"])
