from fastapi import FastAPI
from pydantic import BaseModel
from typing import List

app = FastAPI(
    title="Sample API with Swagger",
    description="API showing a JSON Object and a JSON Object with an Array",
    version="1.0.0"
)

# 1. Single JSON Object Schema
class Employee(BaseModel):
    id: int
    name: str
    role: str

# 2. JSON Object with an Array Schema
class DepartmentResponse(BaseModel):
    department: str
    headCount: int
    employees: List[Employee]

# Endpoint 1: Returns a Single JSON Object
@app.get("/employee", response_model=Employee, summary="Returns a single JSON object")
def get_single_employee():
    return {
        "id": 101,
        "name": "Alice Smith",
        "role": "Admin"
    }

# Endpoint 2: Returns a JSON Object with an Array
@app.get("/department", response_model=DepartmentResponse, summary="Returns a JSON object with an array")
def get_department():
    return {
        "department": "Engineering",
        "headCount": 2,
        "employees": [
            {"id": 101, "name": "Alice Smith", "role": "Admin"},
            {"id": 102, "name": "Bob Jones", "role": "Developer"}
        ]
    }
