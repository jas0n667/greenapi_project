from main import IdTokenInstanceQuery, MessageRequest, FileRequest
from fastapi import Depends, UploadFile, HTTPException
import requests
from typing import Optional
        
        
class GreenAPIClientService:
    
    def __init__(self, client):
        self.client = client
    
    
    # async def request_by_params(self, method_name: str, params: dict, payload: Optional[dict] = None):
    #     host = params.get("host")
    #     id = params.get("id_instance")    
    #     token = params.get("api_token_instance")
    #     url = f"https://{host}.api.greenapi.com/waInstance{id}/{method_name}/{token}"
    #     if payload:
    #         response = await self.client.post(url, json=payload)
    #     else:
    #         response =  await self.client.get(url)
    #     return response.json()
    
    
    async def request_by_params_url(self, method_name: str, params: dict, payload: Optional[dict] = None):
        # host = params.get("host")
        id = params.get("id_instance")    
        token = params.get("api_token_instance")
        
        url = f"https://api.greenapi.com/waInstance{id}/{method_name}/{token}"
        if payload:
            response = await self.client.post(url, json=payload)
        else:
            response =  await self.client.get(url)
        return response.json()
    
    
    async def upload_file(self, param: IdTokenInstanceQuery, file: UploadFile):
        params=param.model_dump()
        host = params.get("host")
        id = params.get("id_instance")    
        token = params.get("api_token_instance")
        headers = {'Content-Type': 'image/jpeg'}

        url = f"https://{host}.media.greenapi.com/waInstance{id}/uploadFile/{token}"
        response = await self.client.post(url,files={"file": (file.filename, file.file, file.content_type)}, headers=headers)
        return response.json()
        
        
    async def get_settings(self, params: IdTokenInstanceQuery):        
        params_dict = params.model_dump()
        return await self.request_by_params_url(params=params_dict, method_name="getSettings")
        
    
    async def get_state_instance(self, params: IdTokenInstanceQuery):
        params_dict = params.model_dump()
        return await self.request_by_params_url(params=params_dict, method_name="getStateInstance")
    
    
    async def send_message(self, params:IdTokenInstanceQuery, data: MessageRequest):
        params_dict = params.model_dump()
        data_dict = data.model_dump(by_alias=True, exclude="phone_number")
        return await self.request_by_params_url(params=params_dict, method_name="sendMessage", payload=data_dict)
    
    
    async def send_file_by_url(self, params: IdTokenInstanceQuery, data: FileRequest):
        params_dict = params.model_dump()
        data_dict = data.model_dump(by_alias=True, exclude="phone_number")
        return await self.request_by_params_url(params=params_dict, method_name="sendFileByUrl", payload=data_dict)