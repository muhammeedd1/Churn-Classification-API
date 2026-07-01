from pydantic import BaseModel


class Predictionrespone(BaseModel) :
    prediction : bool
    probability : float