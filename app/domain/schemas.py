from pydantic import BaseModel, Field

class RestaurantBase(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    category: str = Field(min_length=1, max_length=50)
    city: str = Field(min_length=1, max_length=50)
    price: int = Field(ge=1, le=5)
    photoUrl: str | None = None
    # Agrega esta nueva línea:
    rating: float = Field(default=0.0, ge=0.0, le=5.0)

class RestaurantCreate(RestaurantBase):
    pass

class RestaurantUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=1, max_length=100)
    category: str | None = Field(default=None, min_length=1, max_length=50)
    city: str | None = Field(default=None, min_length=1, max_length=50)
    price: int | None = Field(default=None, ge=1, le=5)
    photoUrl: str | None = None
    rating: float | None = Field(default=None, ge=0.0, le=5.0)

# Esta es la clase que te falta y está causando el error
class RestaurantResponse(RestaurantBase):
    id: str
    avgRating: float = 0
    numRatings: int = 0