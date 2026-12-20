from pydantic import BaseModel, PositiveFloat


class AthleteSchema(BaseModel):
    name: str
    cpf: str
    age: int
    weight: PositiveFloat
    height: PositiveFloat
    gender: str
