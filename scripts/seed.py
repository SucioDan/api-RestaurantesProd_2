from app.core.firebase import db

restaurants = [
    {
        "name": "Cemitas El Carmen",
        "category": "Comida Rápida",
        "city": "Puebla",
        "price": 1,
        "photoUrl": "https://images.unsplash.com/photo-1619740455993-9e612b1af08a",
        "rating": 4.8,
        "numRatings": 150
    },
    {
        "name": "Tacos La Resurrección",
        "category": "Mexicana",
        "city": "Puebla",
        "price": 1,
        "photoUrl": "https://images.unsplash.com/photo-1551504734-5ee1c4a1479b",
        "rating": 4.5,
        "numRatings": 42
    },
    {
        "name": "Rock & Roast Café",
        "category": "Cafetería",
        "city": "Cholula",
        "price": 2,
        "photoUrl": "https://images.unsplash.com/photo-1501339847302-ac426a4a7cbb",
        "rating": 4.9,
        "numRatings": 88
    },
    {
        "name": "Vegan Power Bistro",
        "category": "Vegana",
        "city": "Cholula",
        "price": 2,
        "photoUrl": "https://images.unsplash.com/photo-1512621776951-a57141f2eefd",
        "rating": 4.7,
        "numRatings": 35
    },
    {
        "name": "Pizzería La Cuadrada",
        "category": "Pizza",
        "city": "Puebla",
        "price": 2,
        "photoUrl": "https://images.unsplash.com/photo-1513104890138-7c749659a591",
        "rating": 4.2,
        "numRatings": 60
    },
    {
        "name": "Gamer's Grill Burger",
        "category": "Hamburguesas",
        "city": "CDMX",
        "price": 2,
        "photoUrl": "https://images.unsplash.com/photo-1568901346375-23c9450c58cd",
        "rating": 4.6,
        "numRatings": 112
    },
    {
        "name": "El Rey del Asador",
        "category": "Cortes",
        "city": "Monterrey",
        "price": 3,
        "photoUrl": "https://images.unsplash.com/photo-1544025162-d76694265947",
        "rating": 4.8,
        "numRatings": 55
    },
    {
        "name": "Nippon Bite",
        "category": "Japonesa",
        "city": "CDMX",
        "price": 3,
        "photoUrl": "https://images.unsplash.com/photo-1579871494447-9811cf80d66c",
        "rating": 4.4,
        "numRatings": 89
    },
    {
        "name": "Pasta Nostra",
        "category": "Italiana",
        "city": "Monterrey",
        "price": 3,
        "photoUrl": "https://images.unsplash.com/photo-1555396273-367ea4eb4db5",
        "rating": 4.5,
        "numRatings": 74
    },
    {
        "name": "Mariscos del Pacífico",
        "category": "Mariscos",
        "city": "Guadalajara",
        "price": 2,
        "photoUrl": "https://images.unsplash.com/photo-1534422298391-e4f8c172dddb",
        "rating": 4.3,
        "numRatings": 41
    }
]

def seed_data():
    collection = db.collection("restaurants")
    
    # 1. Limpiar la colección existente en la nube
    docs = collection.stream()
    for doc in docs:
        doc.reference.delete()
    print("Datos anteriores eliminados.")
    
    # 2. Insertar los nuevos datos
    for restaurant in restaurants:
        ref = collection.document()
        restaurant["id"] = ref.id
        ref.set(restaurant)
    print("Datos semilla creados: 10 restaurantes insertados en Firebase Cloud Firestore")

if __name__ == "__main__":
    seed_data()