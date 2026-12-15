import requests

url = "https://jsonplaceholder.typicode.com/posts"

data = {
    "title":input("Enter title:"),
    "body":input("Enter body"),
    "userid":int(input("Enter id:"))
}

response = requests.post(url,json=data,timeout=10)

if response.status_code==201:
    result=response.json()
    print("Post created successfully!")
    print("id:",result["userid"],)
    print("title:",result["title"])
    print("body:",result["body"])

else:
    print("Request failed:",response.status_code)