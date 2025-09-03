import pytest
import json
import sys
import os

# Add the project root directory to Python path
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(__file__))))
from PythonAPIFramework.EndpointServices.PetStoreServiceEndpoint import create_pet

def load_test_data():
    with open("/workspaces/PythonAPIFramework/PythonAPIFramework/data/createPet.json", 'r') as f:
     payload = json.load(f)

    return [payload]
   
@pytest.mark.parametrize("payload", load_test_data())
def test_create_pet(payload):
    response=create_pet(payload)]
    assert response['id'] == payload['id']    "f Id mismatch"

