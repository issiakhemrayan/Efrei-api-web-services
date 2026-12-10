import requests

BASE_URL = "https://jsonplaceholder.typicode.com"

# 1. Code 201 (Created) : une ressource a été créée, ce n'est pas une simple lecture (200).
reponse = requests.post(f"{BASE_URL}/posts", json={"title": "Mon titre", "body": "Mon contenu", "userId": 1})
print(reponse.status_code, reponse.json()["id"])

# 2. Avec PUT, seuls les champs envoyés restent : body et userId disparaissent.
# PATCH ne modifie que le titre et garde les autres champs.
put = requests.put(f"{BASE_URL}/posts/1", json={"title": "Nouveau titre"})
patch = requests.patch(f"{BASE_URL}/posts/1", json={"title": "Nouveau titre"})
print("PUT  :", put.json())
print("PATCH:", patch.json())

# 3.
reponse = requests.delete(f"{BASE_URL}/posts/1")
print(reponse.status_code, reponse.json())

# 5.
reponse = requests.post(
    f"{BASE_URL}/posts",
    json={"title": "Mon titre", "body": "Mon contenu", "userId": 1},
    headers={"Content-Type": "application/json; charset=UTF-8"},
)
print(reponse.request.headers["Content-Type"])
