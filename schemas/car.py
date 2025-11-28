from pydantic import BaseModel


class CarFeatures(BaseModel):
    year: int
    body: str
    condition: str
    engine_capacity: float
    fuel_type: str
    gearbox: str
    mileage: float | None = None