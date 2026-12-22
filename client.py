import requests

#DUMMY API 
#TO add website with data fro, db to read 
baseURL = "https://jsonplaceholder.typicode.com"

def getUser(userID):
    response = requests.get(f"{baseURL}/users/{userID}")
    response.raise_for_status()
    return response.json()

def getUserName(userID):
    return getUser(userID)["name"]


def getUserEmail(userID):
    return getUser(userID)["email"]