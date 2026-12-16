import requests

response = requests.get("https://api.github.com/repos/kubernetes/kubernetes/pulls")

detail = response.json()
for y in range(len(detail)):
    print(detail[y]["user"]["login"])

