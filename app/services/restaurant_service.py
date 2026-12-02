from fastapi import HTTPException
from app.repositories.restaurant_repository import restaurant_repository
from app.domain.schemas import RestaurantCreate, RestaurantUpdate, RestaurantResponse
from app.core.firebase import db

class RestaurantService:
    
    def create_restaurant(self, restaurant: RestaurantCreate) -> RestaurantResponse:
        # Convierte el esquema Pydantic a diccionario
        restaurant_data = restaurant.model_dump()
        new_id = restaurant_repository.create(restaurant_data)
        return RestaurantResponse(id=new_id, **restaurant_data)

    def get_restaurant(self, restaurant_id: str) -> RestaurantResponse:
        data = restaurant_repository.get(restaurant_id)
        if not data:
            raise HTTPException(status_code=404, detail="Restaurante no encontrado")
        return RestaurantResponse(**data)

    def list_restaurants(self, category: str | None = None, city: str | None = None, price: str | None = None):
        # 1. Traer todos los documentos de Firestore
        docs = db.collection("restaurants").stream()
        
        restaurants = []
        for doc in docs:
            r = doc.to_dict()
            r["id"] = doc.id
            restaurants.append(r)
            
        # 2. Filtros independientes (se aplican solo si el usuario escribió algo en ellos)
        if category:
            restaurants = [r for r in restaurants if category.lower() in r.get("category", "").lower()]
            
        if city:
            restaurants = [r for r in restaurants if city.lower() in r.get("city", "").lower()]
            
        if price and price.strip().isdigit():
            # Solo si escribieron un número, lo convertimos y filtramos
            price_int = int(price)
            restaurants = [r for r in restaurants if r.get("price") == price_int]
            
        return restaurants

    def update_restaurant(self, restaurant_id: str, restaurant_update: RestaurantUpdate) -> RestaurantResponse:
        # 1. Validar que exista
        existing_data = restaurant_repository.get(restaurant_id)
        if not existing_data:
            raise HTTPException(status_code=404, detail="Restaurante no encontrado")
        
        # 2. Extraer solo los campos que el usuario envió (exclude_unset=True)
        update_data = restaurant_update.model_dump(exclude_unset=True)
        
        if update_data:
            restaurant_repository.update(restaurant_id, update_data)
            
        # 3. Retornar el restaurante actualizado
        updated_data = restaurant_repository.get(restaurant_id)
        return RestaurantResponse(**updated_data)

    def delete_restaurant(self, restaurant_id: str) -> dict:
        existing_data = restaurant_repository.get(restaurant_id)
        if not existing_data:
            raise HTTPException(status_code=404, detail="Restaurante no encontrado")
        
        restaurant_repository.delete(restaurant_id)
        return {"detail": "Restaurante eliminado exitosamente"}

restaurant_service = RestaurantService()