import time
import requests

BASE_URL = "https://jsonplaceholder.typicode.com"

# | Situation             | Exception ou code                      | Réaction du script                          |
# |-----------------------|----------------------------------------|---------------------------------------------|
# | Ressource introuvable | 404 (HTTPError)                        | message, renvoie None, pas de nouvel essai  |
# | Serveur injoignable   | requests.exceptions.ConnectionError    | message, nouvel essai avec attente          |
# | Réponse trop lente    | requests.exceptions.Timeout            | message, nouvel essai avec attente          |
# | Erreur serveur        | 5xx (HTTPError)                        | message, nouvel essai avec attente          |

# 1. Code 404, reponse.json() renvoie un dictionnaire vide {}
reponse = requests.get(f"{BASE_URL}/users/999", timeout=2)
print(reponse.status_code, reponse.json())


# 2.
def get_user(user_id):
    try:
        reponse = requests.get(f"{BASE_URL}/users/{user_id}", timeout=2)
        reponse.raise_for_status()
        return reponse.json()
    except requests.exceptions.HTTPError:
        print(f"L'utilisateur {user_id} n'existe pas")
        return None


print(get_user(1))
print(get_user(999))

# 3.
try:
    requests.get("https://jsonplaceholder.invalid", timeout=2)
except requests.exceptions.ConnectionError:
    print("Serveur injoignable")

# 4. Délai volontairement trop court pour provoquer le Timeout
try:
    requests.get(f"{BASE_URL}/users", timeout=0.001)
except requests.exceptions.Timeout:
    print("Réponse trop lente")


# 5.
def appel_api(url, tentatives=3):
    for i in range(tentatives):
        try:
            reponse = requests.get(url, timeout=2)
            if reponse.status_code < 500:
                reponse.raise_for_status()
                return reponse.json()
            print(f"Erreur serveur {reponse.status_code}")
        except (requests.exceptions.ConnectionError, requests.exceptions.Timeout) as e:
            print(f"Erreur réseau : {type(e).__name__}")
        if i < tentatives - 1:
            time.sleep(2 ** i)
    return None


print(appel_api(f"{BASE_URL}/users/1"))
try:
    appel_api(f"{BASE_URL}/users/999")
except requests.exceptions.HTTPError as e:
    print(f"404, pas de nouvel essai : {e}")
print(appel_api("https://jsonplaceholder.invalid"))
