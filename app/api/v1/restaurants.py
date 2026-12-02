from fastapi import APIRouter
from app.services.restaurant_service import restaurant_service
from app.domain.schemas import RestaurantCreate, RestaurantUpdate, RestaurantResponse

router = APIRouter(prefix="/api/v1/restaurants", tags=["restaurants"])

@router.post("/", response_model=RestaurantResponse)
def create_restaurant(restaurant: RestaurantCreate):
    return restaurant_service.create_restaurant(restaurant)

@router.get("/", response_model=list[RestaurantResponse])
def list_restaurants():
    return restaurant_service.list_restaurants()

@router.get("/{restaurant_id}", response_model=RestaurantResponse)
def get_restaurant(restaurant_id: str):
    return restaurant_service.get_restaurant(restaurant_id)

@router.patch("/{restaurant_id}", response_model=RestaurantResponse)
def update_restaurant(restaurant_id: str, restaurant: RestaurantUpdate):
    return restaurant_service.update_restaurant(restaurant_id, restaurant)

@router.delete("/{restaurant_id}")
def delete_restaurant(restaurant_id: str):
    return restaurant_service.delete_restaurant(restaurant_id)