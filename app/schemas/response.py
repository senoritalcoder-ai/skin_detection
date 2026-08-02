from pydantic import BaseModel

class HomeResponse(BaseModel):
    message:str

class HealthResponse(BaseModel):
    status:str

class PredictionResponse(BaseModel):
    prediction:str
    confidence:float
    message:str        