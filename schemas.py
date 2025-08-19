from pydantic import BaseModel

class RestaurantCreate(BaseModel):
    name: str
    location: str
    cuisine: str
    rating: float
    map_link: str