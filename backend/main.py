from fastapi import FastAPI, Depends, UploadFile, HTTPException
from schemas import IdTokenInstanceQuery, MessageRequest, FileRequest
from typing import Optional
import httpx
import requests
from greenapi_services import  GreenAPIClientService
from dependenies import get_greenapi_service
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="FastAPI endpoints that can call GreenApi methods")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,  # Allow cookies and authorization headers
    allow_methods=["*"],     # Allow all HTTP methods
    allow_headers=["*"],     # Allow all headers
)

    
@app.get("/get_settings")
async def get_settings(
    params: IdTokenInstanceQuery = Depends(),
    service: GreenAPIClientService = Depends(get_greenapi_service)
):    
    return await service.get_settings(params=params)
    
            
@app.get("/get_state_instance")
async def get_state_instance(
    params: IdTokenInstanceQuery = Depends(),
    service: GreenAPIClientService = Depends(get_greenapi_service)
):    
    return await service.get_state_instance(params=params)


@app.post("/send_message")
async def send_msg(
    msg: MessageRequest,
    params: IdTokenInstanceQuery=Depends(),
    service: GreenAPIClientService = Depends(get_greenapi_service)
):
    try:
        return await service.send_message(params=params, data=msg)
    except ValueError as e: 
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as exc: 
        raise HTTPException(status_code=502, detail=f"External API error: {exc}")


@app.post("/send_file_by_url")
async def send_file(
    file: FileRequest,
    params: IdTokenInstanceQuery=Depends(),
    service: GreenAPIClientService = Depends(get_greenapi_service)
):
    return await service.send_file_by_url(params=params, data=file)

@app.post("/upload_file")
async def upload_file(
    file: UploadFile,
    params: IdTokenInstanceQuery=Depends(),
    service: GreenAPIClientService = Depends(get_greenapi_service)
):
    return await service.upload_file(param=params, file=file)
    