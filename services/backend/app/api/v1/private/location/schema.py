from pydantic import BaseModel


class CreateLocationRequest(BaseModel):
    name: str
    street: str
    number: str
    country: str
