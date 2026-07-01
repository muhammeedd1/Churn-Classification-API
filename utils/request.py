from pydantic import BaseModel
from typing import Literal
from pydantic import Field


class CustomerData(BaseModel):
    creditscore: int = Field(ge=300, le=850)
    geography: Literal["France", "Spain", "Germany"]
    gender: Literal["Male", "Female"]
    age: int = Field(ge=18, le=100)
    tenure: int = Field(ge=0, le=10)
    balance: float = Field(ge=0)
    numofproducts: int = Field(ge=1, le=4)
    hascrcard: Literal[0, 1]
    isactivemember: Literal[0, 1]
    estimatedsalary: float = Field(ge=0)