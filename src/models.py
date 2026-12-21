from pydantic import BaseModel

class Type(BaseModel):
    type: str


class Prompt(BaseModel):
    prompt: str