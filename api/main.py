from fastapi import FastAPI, UploadFile, File, HTTPException
from PIL import Image
import io
from prometheus_fastapi_instrumentator import Instrumentator
from app.services.prediction_service import predict
from utils.logger import logger
from app.config import API_TITLE,API_VERSION,API_DESC
from app.exceptions import (
    InvalidImageException,PredictionException,ModelLoadException,
    invalid_image_exception,
    model_load_exception_handler,
    prediction_exception_handler,
    generic_exception_handler
)
from app.schemas.response import HomeResponse,HealthResponse,PredictionResponse
from app.middleware import log_requests
from fastapi.middleware.cors import CORSMiddleware
app = FastAPI(
    title=API_TITLE,
    description=API_DESC,
    version=API_VERSION
)

Instrumentator().instrument(app).expose(app) 

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)
app.add_exception_handler(InvalidImageException,invalid_image_exception)
app.add_exception_handler(PredictionException,prediction_exception_handler)
app.add_exception_handler(ModelLoadException,model_load_exception_handler)
app.add_exception_handler(Exception,generic_exception_handler)

@app.get('/',response_model=HomeResponse)
def home():
    logger.info("Home endpoint accessed")
    return{
        "message":"Skin disease detection api is running"
    }

@app.get("/health",response_model=HealthResponse)
def health():
    logger.info("Health endpoint checked")
    return{
        "status":"healthy"
    }

@app.post("/predict",response_model=PredictionResponse)
async def predict_image(file:UploadFile = File(...)):
    logger.info(f"Recieved file:{file.filename}")
    try:
        if not file.content_type.startswith('image/'):
            raise HTTPException(
                status_code=400,
                detail="Please upload an image"
            )
        image_bytes = await file.read()
        image  = Image.open(io.BytesIO(image_bytes))
        result = predict(image)
        logger.info(f"Prediction:{result['prediction']} | Confidence : {result['confidence']}")
        return result
    except HTTPException:
        raise
    except Exception as e:
        logger.exception(e)
        raise PredictionException(str(e))

   

