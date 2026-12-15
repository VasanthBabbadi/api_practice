import requests

url = "https://jsonplaceholder.typicode.com/users/3"

response = requests.get(url, timeout=10)

print(response.status_code)
print(response.json())