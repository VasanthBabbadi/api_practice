
import requests

url = "https://jsonplaceholder.typicode.com/users/3"

# Send an API request
response = requests.get(url,timeout=10)

# Check the status code
if response.status_code==200:
  data = response.json()

  print("User ID:",data["id"])
  print("Name:",data["name"])
  print("Username:",data["username"]) 
  print("Email:",data["email"])
  print("Website:",data["website"])

else:
  print("REquest Failed:",response.status_code)


  



