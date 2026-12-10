import time
import requests

BASE_URL = "https://jsonplaceholder.typicode.com"
nb_requetes = 0


def appel_api(route, tentatives=3):
    global nb_requetes
    for i in range(tentatives):
        nb_requetes += 1
        try:
            reponse = requests.get(f"{BASE_URL}{route}", timeout=2)
            if reponse.status_code < 500 or i == tentatives - 1:
                reponse.raise_for_status()
                return reponse.json()
        except (requests.exceptions.ConnectionError, requests.exceptions.Timeout):
            if i == tentatives - 1:
                raise
        time.sleep(2 ** i)
