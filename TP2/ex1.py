import requests

BASE_URL = "https://jsonplaceholder.typicode.com"

reponse = requests.get(f"{BASE_URL}/users/1")
print(reponse.status_code)
print(reponse.json())

# 1. reponse.json() renvoie un dict
print(type(reponse.json()))

# 2.
user = reponse.json()
print(user["name"], user["email"], user["address"]["city"])


# 3.
def get_user(user_id):
    return requests.get(f"{BASE_URL}/users/{user_id}").json()


print(get_user(2))

# 4.
for u in requests.get(f"{BASE_URL}/users").json():
    print(f"[{u['id']}] {u['name']} - {u['company']['name']}")
