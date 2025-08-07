from pydantic import BaseModel, Field
from typing import Optional

# cum trimite utilizatorul datele pentru operatiile matematice
class MathRequestModel(BaseModel):
    operation: str = Field(..., example="pow")
    number: int = Field(..., ge=0, example=2)       # baza
    exponent: Optional[int] = Field(None, ge=0, example=4)  # doar pentru pow
