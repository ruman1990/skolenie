import requests

resp = requests.get("https://jsonplaceholder.typicode.com/users")

print(resp.headers['Content-Type'])

data = resp.json()

print([x["email"] for x in data if ".biz" in x['email'][-4:]])