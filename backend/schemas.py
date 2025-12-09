from pydantic import BaseModel, Field, model_validator
from typing import Optional
from urllib.parse import urlparse
import os


class IdTokenInstanceQuery(BaseModel):
    id_instance: str = Field(title="Unique number of instance")
    api_token_instance: str = Field(title="Access key of instance")
    host: Optional[str] = None  # старый синтаксис для Python 3.9
    
    @model_validator(mode='after')
    def set_host(cls, values):
        # values — это уже объект модели
        if not values.host:
            values.host = values.id_instance[:4]
        return values

class ChatIDRequest(BaseModel):
    phone_number: Optional[str] = None
    chat_id: Optional[str] = Field(alias="chatId", default=None)
    
    @model_validator(mode='after')
    def create_chat_id(cls, values):
        if not values.phone_number:
            raise ValueError("Phone number is required")
        values.chat_id = f"{values.phone_number}@c.us"
        return values
    
    
    
class MessageRequest(ChatIDRequest):
    message: str

    @model_validator(mode='after')
    def check_message(cls, values):
        if not values.message or not values.message.strip():
            raise ValueError("Message cannot be empty")
        return values



class FileRequest(ChatIDRequest):
    url_file: str = Field(alias="urlFile")
    file_name: Optional[str] = Field(alias="fileName", default=None)
    
    @model_validator(mode='after')
    def extract_filename(cls, values):
        path = urlparse(values.url_file).path
        values.file_name = os.path.basename(path)
        return values
    
    @model_validator(mode='after')
    def check_message(cls, values):
        if not values.url_file or not values.url_file.strip():
            raise ValueError("Url file cannot be empty")
        return values