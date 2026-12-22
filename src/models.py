from pydantic import BaseModel


class Type(BaseModel):
    type: str


class Prompt(BaseModel):
    prompt: str


class Function(BaseModel):
    name: str
    description: str
    parameters: dict[str, Type]
    returns: Type
