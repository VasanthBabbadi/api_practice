
# import requests

# url = "https://jsonplaceholder.typicode.com/users"

# response = requests.get(url, timeout=10)

# if response.status_code == 200:
#     data = response.json()
#     count = 0

#     for i in data:
#         if i["id"] > 5:
#             print("Name:", i["name"])
#             print("ID:", i["id"])
#             print("City:", i["address"]["city"])
#             print("Zipcode:", i["address"]["zipcode"])
#             print("-" * 30)

#             count += 1

#     print("Total users:", len(data))
#     print("Filtered users:", count)

# else:
#     print("Request failed:", response.status_code)




# import requests

# url = "https://jsonplaceholder.typicode.com/users"

# response = requests.get(url,timeout=10)

# r=int(input("Enter ID: "))

# if response.status_code==200:
#     data=response.json()
#     count=0

#     for i in data:
#         if i["id"]==r:
#             print("Name:", i["name"])
#             print("ID:", i["id"])
#             print("City:", i["address"]["city"])
#             print("Zipcode:", i["address"]["zipcode"])
#             print("-" * 30)

#             count+=1
#             break
    
#     if count == 0:
#         print("User not found")

#     print(len(data))
#     print("Filtered:",count)

# else:
#     print("NOt recognized",response.status_code)



import requests

url = "https://jsonplaceholder.typicode.com/users"

try:
    r = int(input("Enter ID: "))
    response = requests.get(url, timeout=10)

    if response.status_code == 200:
        data = response.json()
        count=0

        for i in data:
            if i["id"] == r:
                print("Name:", i["name"])
                print("ID:", i["id"])
                print("City:", i["address"]["city"])
                print("Zipcode:", i["address"]["zipcode"])
                print("-" * 30)

                count += 1
                break

        if count == 0:
            print("User not found")

        print("Total users:", len(data))
        print("Filtered:", count)

    else:
        print("Request failed:", response.status_code)

except ValueError:
    print("Please enter a valid integer")

except requests.exceptions.ConnectionError:
    print("COnnestion error is occured")

except requests.exceptions.Timeout:
    print("Executing program may longer time ")
