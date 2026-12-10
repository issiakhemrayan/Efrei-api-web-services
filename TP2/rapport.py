import csv
import json
import sys
import requests
import api

try:
    users = api.appel_api("/users")
    posts = api.appel_api("/posts")
    comments = api.appel_api("/comments")
    todos = api.appel_api("/todos")
    albums = api.appel_api("/albums")
except requests.exceptions.RequestException as e:
    sys.exit(f"API injoignable : {e}")

auteur_du_post = {p["id"]: p["userId"] for p in posts}

rapport = []
for u in users:
    taches = [t for t in todos if t["userId"] == u["id"]]
    terminees = sum(t["completed"] for t in taches)
    rapport.append({
        "id": u["id"],
        "nom": u["name"],
        "ville": u["address"]["city"],
        "articles": sum(1 for p in posts if p["userId"] == u["id"]),
        "commentaires_recus": sum(1 for c in comments if auteur_du_post[c["postId"]] == u["id"]),
        "taches": len(taches),
        "taux_termine": round(terminees / len(taches) * 100, 1) if taches else 0.0,
        "albums": sum(1 for a in albums if a["userId"] == u["id"]),
    })

rapport.sort(key=lambda r: r["commentaires_recus"], reverse=True)

with open("rapport.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=rapport[0].keys())
    writer.writeheader()
    writer.writerows(rapport)

with open("rapport.json", "w", encoding="utf-8") as f:
    json.dump(rapport, f, indent=2, ensure_ascii=False)

def activite(r):
    return r["articles"] + r["commentaires_recus"] + r["taches"] * r["taux_termine"] / 100 + r["albums"]


plus_actif = max(rapport, key=activite)
moyenne = sum(r["taux_termine"] for r in rapport) / len(rapport)

print(f"Utilisateur le plus actif : {plus_actif['nom']}")
print(f"Moyenne du taux de tâches terminées : {moyenne:.1f} %")
print(f"Requêtes HTTP envoyées : {api.nb_requetes}")
