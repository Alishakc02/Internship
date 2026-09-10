from pydantic import BaseModel

class Address(BaseModel):

    city: str
    state: str
    pin: str

class Patient(BaseModel):

    name: str
    gender: str
    age: int
    address: Address

address_dict = {'city': 'Bhaktapur', 'state': 'Balkot', 'pin': '44600'}

address1 = Address(**address_dict)

patient_dict = {'name': 'Alisha', 'gender': 'female', 'age': 30, 'address': address1}
#address = address1 is the nested model, we can also pass the dictionary of address instead of address1 object

patient1 = Patient(**patient_dict)

temp = patient1.model_dump(include={'name', 'address'}, exclude={'address': {'pin'}})

print(type(temp))























# Better organization of related data (e.g., vitals, address, insurance)

# Reusability: Use Vitals in multiple models (e.g., Patient, MedicalRecord)

# Readability: Easier for developers and API consumers to understand

# Validation: Nested models are validated automatically—no extra work needed