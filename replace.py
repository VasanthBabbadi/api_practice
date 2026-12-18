# import requests

# url = "https://jsonplaceholder.typicode.com/posts/1"

# data = {
#     "title": "Learning FastAPI",
#     "body": "Backend development",
#     "userId": 1
# }

# response = requests.put(url, json=data)

# print("Status code:", response.status_code)
# print("Updated data:", response.json())


import requests

url = "https://jsonplaceholder.typicode.com/posts/5"

data = {
    "title": "Python Developer",
    "Body": "Learning Reat api's",
    "User id": 2
}

response = requests.put(url,json=data)

print("Status_code:",response.status_code)
print("Updated_data:",response.json())