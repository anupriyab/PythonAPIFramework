import requests
import json


def put_pet(json_file_path):
    # Load JSON data from external file
    with open(json_file_path, 'r') as f:
        payload = json.load(f)
    headers = {"Content-Type": "application/json"}
    response = requests.put('https://petstore.swagger.io/v2/pet',
                           data=json.dumps(payload),
                           headers=headers)
    print(f"Status Code: {response.status_code}")
   # print(f"Response--->: {response.json()}")
    response_json = response.json()
    print(f"assertions--->:{response_json["category"]["id"]==1}")
    print(f" Id of the pet is:{response_json["category"]["id"]}")


def create_pet(payload):
    # load json data from external json
    
        response=requests.post('https://petstore3.swagger.io/api/v3/store/order',data=json.dumps(payload),headers={"Content-Type":"application/json"})
        print(f"status code:{response.status_code}")
        responseJson=response.json()
        print(f"Response--->{responseJson}")
        print(f"assertionsof id value of pet stores--->{responseJson['id']==44}")
        return responseJson

   

