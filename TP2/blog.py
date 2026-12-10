import sys
import requests

BASE_URL = "https://jsonplaceholder.typicode.com"
HEADERS = {"Content-Type": "application/json; charset=UTF-8"}

commande, *args = sys.argv[1:]

if commande == "lire":
    reponse = requests.get(f"{BASE_URL}/posts/{args[0]}")
elif commande == "creer":
    reponse = requests.post(f"{BASE_URL}/posts", json={"title": args[0], "body": args[1], "userId": 1}, headers=HEADERS)
elif commande == "modifier":
    reponse = requests.patch(f"{BASE_URL}/posts/{args[0]}", json={"title": args[1]}, headers=HEADERS)
elif commande == "supprimer":
    reponse = requests.delete(f"{BASE_URL}/posts/{args[0]}")
else:
    sys.exit("Commandes : lire, creer, modifier, supprimer")

print(reponse.status_code, reponse.json())
