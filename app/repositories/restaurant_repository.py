from app.core.firebase import db

class RestaurantRepository:
    def __init__(self):
        self.collection = db.collection("restaurants")

    def create(self, data: dict) -> str:
        # Genera un nuevo documento y guarda los datos
        doc_ref = self.collection.document()
        doc_ref.set(data)
        return doc_ref.id

    def get(self, restaurant_id: str) -> dict | None:
        doc = self.collection.document(restaurant_id).get()
        if doc.exists:
            data = doc.to_dict()
            data["id"] = doc.id
            return data
        return None

    def list(self) -> list[dict]:
        docs = self.collection.stream()
        restaurants = []
        for doc in docs:
            data = doc.to_dict()
            data["id"] = doc.id
            restaurants.append(data)
        return restaurants

    def update(self, restaurant_id: str, data: dict) -> bool:
        doc_ref = self.collection.document(restaurant_id)
        # update() de Firestore fallará si el documento no existe
        doc_ref.update(data)
        return True

    def delete(self, restaurant_id: str) -> bool:
        self.collection.document(restaurant_id).delete()
        return True

restaurant_repository = RestaurantRepository()