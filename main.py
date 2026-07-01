from fastapi import FastAPI, HTTPException , Depends
from fastapi.security import APIKeyHeader
from fastapi.middleware.cors import CORSMiddleware

from utils.config import App_Name, version, Secret_Api_Key
from utils.request import CustomerData
from utils.response import Predictionrespone
from utils.inference import predict_customer

app = FastAPI(title= App_Name , version= version)

app.add_middleware(
    CORSMiddleware,
    allow_origins = ["*"],
    allow_methods = ["*"],
    allow_headers = ["*"],
)

api_key_hearder = APIKeyHeader(name= "x_api_key")

async def verify_api_key(api_key : str=Depends(api_key_hearder)) :
    if api_key != Secret_Api_Key :
        raise HTTPException(status_code= 403 , detail= "You are not authorize to this Api")
    return api_key


@app.get("/" , tags=["Health Cheack"]) 
async def home(api_key : str = Depends(verify_api_key)) :
    return {
        "message" : "Welcome , We are Running" }


@app.post("/predict" , tags=["ANN"] , response_model= Predictionrespone) 
async def predict(customer : CustomerData ,api_key : str = Depends(verify_api_key)) :
    try : 
        return predict_customer(customer)
    except Exception as e :
        raise HTTPException(status_code= 500 , detail= f"prediction fails {str(e)}")

 