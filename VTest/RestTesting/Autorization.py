import requests

head = {
    'Content-Type': 'application/json',
    'Authorization': 'Bearer ecla5713623d266455e18b8bf52ed0a58f86bf69ad901737422a6c7acf276f5e'
}

body = {
    "name": "Prasanth 123",
    "email": "test12398y234682364@gmail.com",
    "gender": "male",
    "status": "active"
}

url = 'https://gorest.co.in/public/v2/users'

response = requests.post(
    url,
    headers=head,
    json=body
)

print(response.json())

assert response.status_code == 201