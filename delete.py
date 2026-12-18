# import requests

# url = "https://jsonplaceholder.typicode.com/posts/3"

# response = requests.delete(url)

# print("Status code:", response.status_code)
# print("Response:", response.json())

import requests

url = "https://jsonplaceholder.typicode.com/posts/10"

response = requests.delete(url)

if response.status_code in (200,204):
    print("Post deleted successfully")

else:
    print("Failed to delete post")

print("Status code:", response.status_code)