from pydantic import BaseModel, EmailStr, AnyUrl, Field
from typing import Optional, List, Dict


class Patient(BaseModel):
    name: str = Field(max_length=50)
    email: EmailStr
    linkedin_url: AnyUrl
    age: int = Field(gt=0, lt=120)
    weight: float = Field(gt=0)
    married: Optional[bool] = None
    allergies: Optional[List[str]] = Field(default=None, max_length=5)
    contact_details: Dict[str, str]


patient_info = {
    "name": "Alisha Khatri",
    "email": "abc@gmail.com",
    "linkedin_url": "http://linkedin.com/1322",
    "age": "30",
    "weight": 54.2,
    "contact_details": {
        "phone": "2353462"
    }
}

patient1 = Patient(**patient_info)

print(patient1)