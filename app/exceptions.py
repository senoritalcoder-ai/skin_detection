from fastapi import Request
from fastapi.responses import JSONResponse
from utils.logger import logger

#Custom Exception
class InvalidImageException(Exception):
    def __init__(self,message:str):
        self.message = message

class ModelLoadException(Exception):
    def __init__(self, message:str):
        self.message = message

class PredictionException(Exception):
    def __init__(self, message:str):
        self.message = message

#Exception Handlers

async def invalid_image_exception(
        request:Request,
        exc:InvalidImageException
):
    logger.info(f"Invalid image:{exc.message}")   
    return JSONResponse(
        status_code=400,
        content={
            "success":False,
            "error":"Invalid image",
            "message":exc.message
        }
    )     

async def model_load_exception_handler(request:Request,exc:ModelLoadException):
    logger.error(f"Model Loading error:{exc.message}")
    return JSONResponse(
        status_code=500,
        content={
            "success":False,
            "error":"Model Load error",
            "message":exc.message
        }
    )

async def prediction_exception_handler(requet:Request,exc:PredictionException):
    logger.info(f"Prediction Error:{exc.message}")
    return JSONResponse(
        status_code=500,
        content={
            "success":500,
            "error":"Prediction Error",
            "message":exc.message
        }
    )

async def generic_exception_handler(request:Request,exc:Exception):
    logger.exception(exc)
    return JSONResponse(
        status_code=500,
        content={
            "success":False,
            "error":"Internal Server Error",
            "message":str(exc)
        }
    )
