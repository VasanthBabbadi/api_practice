
import requests

url = "https://jsonplaceholder.typicode.com/users"

response = requests.get(url, timeout=10)

if response.status_code == 200:
    data = response.json()
    count = 0

    for i in data:
        if i["id"] > 5:
            print("Name:", i["name"])
            print("ID:", i["id"])
            print("Email:", i["email"])
            print("-" * 30)

            count += 1

    print("Total users:", len(data))
    print("Filtered users:", count)

else:
    print("Request failed:", response.status_code)
