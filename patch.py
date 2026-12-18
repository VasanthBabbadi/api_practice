# import requests

# url = "https://jsonplaceholder.typicode.com/posts/1"

# data = {
#     "title": "Learning Backend Development"
# }

# response = requests.patch(url, json=data)

# print("Status code:", response.status_code)
# print("Updated data:", response.json())

import requests

url = "https://jsonplaceholder.typicode.com/posts/7"

data = {
    "body": "Practising Python REST APIs"
    }

response = requests.patch(url,json=data)

print("Status_code:",response.status_code)
print("UPdated json:",response.json())