import httpx
from greenapi_services import GreenAPIClientService
from fastapi import Depends


async def get_http_client():
    async with httpx.AsyncClient(verify=False) as client:
        yield client
    
    
def get_greenapi_service(client: httpx.AsyncClient = Depends(get_http_client)):
    return GreenAPIClientService(client)