# app/schemas.py

from pydantic import BaseModel
from typing import Optional

class HeartDiseaseInput(BaseModel):
    age: int
    sex: int 
    cp: int 
    trestbps: int 
    chol: int 
    fbs: int 
    restecg: int 
    thalach: int 
    exang: int 
    oldpeak: float 
    slope: int 
    ca: int 
    thal: int
    
    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "age": 63,
                    "sex": 1,
                    "cp": 3,
                    "trestbps": 145,
                    "chol": 233,
                    "fbs": 1,
                    "restecg": 0,
                    "thalach": 150,
                    "exang": 0,
                    "oldpeak": 2.3,
                    "slope": 0,
                    "ca": 0,
                    "thal": 1
                }
            ]
        }
    }