import requests
import json

# GET Request
def get_pet_by_id(pet_id):
    response = requests.get('https://petstore.swagger.io/v2/pet/findByStatus?status=pending')

    print(f"Status Code: {response.status_code}")
    print(f"Response--->: {response.json()}")
    print("----------------get response ended--------------------------")

# POST Request
def create_pet():
    payload = {  
        "id": 1000,
        "category": {
            "id": 1000,
            "name": "Dingu"
        },
        "name": "doggie",
        "photoUrls": [
            "string"
        ],
        "tags": [
            {
                "id": 1000,
                "name": "Dingu"
            }
        ],
        "status": "available"
    }
    headers = {"Content-Type": "application/json"}
    response = requests.post('https://petstore.swagger.io/v2/pet', 
                            data=json.dumps(payload), 
                            headers=headers)
    assert response.headers["Content-Type"] == "application/json";
    print(f"Status Code: {response.status_code}")
    print(f"Response--->: {response.json()}")
    data = response.json()
    assert "id" in data 
    assert data["name"] == "doggie"
    assert data["status"] == "available"
    print("----------------post response ended--------------------------")


# ...existing code...

if __name__ == "__main__":
    create_pet()
    get_pet_by_id(100)   