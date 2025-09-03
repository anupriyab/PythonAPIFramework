import jsonschema
import json

createPetSchema = {
    "type": "object",
    "properties": {
        "id": {"type": "integer"},
        "petId": {"type": "integer"},
        "quantity": {"type": "integer"},
        "shipDate": {"type": "string", "format": "date-time"},
        "status": {"type": "string", "enum": ["placed", "approved", "delivered"]},
        "complete": {"type": "boolean"}
    },
    "required": ["id", "petId", "quantity", "shipDate", "status", "complete"]
}
# validate
def validate_create_pet_schema():
    try:
        # Load JSON data from file
        with open("/workspaces/PythonAPIFramework/PythonAPIFramework/data/createPet.json", 'r') as f:
            json_data = json.load(f)
        
        # Validate JSON against schema
        jsonschema.validate(instance=json_data, schema=createPetSchema)
        print("JSON schema validation passed")
        print(f"Validated data: {json_data}")
    except json.JSONDecodeError as je:
        print(f"Invalid JSON format in file: {je}")
    except jsonschema.exceptions.ValidationError as ve:
        print(f"JSON schema validation failed: {ve.message}")
    except Exception as e:
        print(f"An error occurred: {e}")



if __name__ == "__main__":
  validate_create_pet_schema()
  