import requests

BASE_URL = "https://jsonplaceholder.typicode.com"

# 4. Chaque route est appelée une seule fois : 3 requêtes HTTP au total.
posts = requests.get(f"{BASE_URL}/posts").json()
users = {u["id"]: u for u in requests.get(f"{BASE_URL}/users").json()}
comments = requests.get(f"{BASE_URL}/comments").json()


# 1.
def afficher_article(post_id):
    post = next(p for p in posts if p["id"] == post_id)
    nb = sum(1 for c in comments if c["postId"] == post_id)
    print(f"Titre   : {post['title']}")
    print(f"Auteur  : {users[post['userId']]['name']}")
    print(f"Comment.: {nb}")


afficher_article(1)

# 2.
auteur_du_post = {p["id"]: p["userId"] for p in posts}
totaux = {}
for c in comments:
    user_id = auteur_du_post[c["postId"]]
    totaux[user_id] = totaux.get(user_id, 0) + 1
meilleur = max(totaux, key=totaux.get)
print(f"{users[meilleur]['name']} : {totaux[meilleur]} commentaires")

# 3.
domaines = sorted({c["email"].split("@")[1] for c in comments if auteur_du_post[c["postId"]] == 1})
print(domaines)
