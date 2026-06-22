import requests

url = "https://fakerestapi.azurewebsites.net/api/v1/Activities/12"

# GET Request
response = requests.get(url)

print("Before Update")
print(response.json())

# PUT Request Payload
payload = {
    "id": 15,
    "title": "Test Title 15",
    "dueDate": "2023-03-02T17:31:54.164Z",
    "completed": True
}

headers = {
    "Accept": "text/plain",
    "Content-Type": "application/json"
}

response_put = requests.put(url, headers=headers, json=payload)

print("After Update")
print(response_put.json())