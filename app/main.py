from fastapi import FastAPI, Request, Form
from fastapi.responses import RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from app.domain.schemas import RestaurantCreate, RestaurantUpdate
from app.core.config import settings
from app.api.v1 import restaurants
from app.services.restaurant_service import restaurant_service

app = FastAPI(title=settings.APP_NAME)

# Montar archivos estáticos
app.mount("/static", StaticFiles(directory="static"), name="static")

# Configurar motor de plantillas
templates = Jinja2Templates(directory="templates")

# Registrar las rutas de la API
app.include_router(restaurants.router)

@app.get("/health")
def health_check():
    return {"status": "ok"}

# ==========================================
# RUTAS DEL FRONTEND (LECTURA)
# ==========================================
# Modifica tu ruta read_root para que quede así:
@app.get("/")
def read_root(request: Request, category: str | None = None, city: str | None = None, price: str | None = None):
    # Ahora price se recibe como texto (str) para que no falle si viene vacío
    restaurants_list = restaurant_service.list_restaurants(category, city, price)
    
    return templates.TemplateResponse(
        request=request,
        name="index.html", 
        context={"request": request, "restaurants": restaurants_list}
    )

@app.get("/form")
def show_form(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="restaurant_form.html",
        context={"request": request}
    )

@app.get("/restaurants/{restaurant_id}")
def show_restaurant_detail(request: Request, restaurant_id: str):
    restaurant = restaurant_service.get_restaurant(restaurant_id)
    return templates.TemplateResponse(
        request=request,
        name="restaurant_detail.html",
        context={"request": request, "restaurant": restaurant}
    )

@app.get("/restaurants/{restaurant_id}/edit")
def show_edit_form(request: Request, restaurant_id: str):
    restaurant = restaurant_service.get_restaurant(restaurant_id)
    return templates.TemplateResponse(
        request=request,
        name="restaurant_edit.html",
        context={"request": request, "restaurant": restaurant}
    )


# ==========================================
# RUTAS DE ACCIÓN (CREAR, EDITAR, ELIMINAR)
# ==========================================

# RUTA PARA AGREGAR
@app.post("/restaurants/add")
def add_restaurant(
    name: str = Form(...),
    category: str = Form(...),
    city: str = Form(...),
    price: int = Form(...),
    photoUrl: str = Form(""),
    rating: float = Form(0.0) # <-- Nuevo campo de calificación
):
    new_restaurant = RestaurantCreate(
        name=name,
        category=category,
        city=city,
        price=price,
        photoUrl=photoUrl,
        rating=rating # <-- Pasa al esquema
    )
    restaurant_service.create_restaurant(new_restaurant)
    return RedirectResponse(url="/", status_code=303)

# RUTA PARA GUARDAR LA EDICIÓN (Ruta única y corregida)
@app.post("/restaurants/{restaurant_id}/edit")
def process_edit_form(
    restaurant_id: str,
    name: str = Form(...),
    category: str = Form(...),
    city: str = Form(...),
    price: int = Form(...),
    photoUrl: str = Form(""),
    rating: float = Form(...) # <-- Nuevo campo de calificación
):
    update_data = RestaurantUpdate(
        name=name,
        category=category,
        city=city,
        price=price,
        photoUrl=photoUrl,
        rating=rating # <-- Pasa al esquema
    )
    restaurant_service.update_restaurant(restaurant_id, update_data)
    return RedirectResponse(url=f"/restaurants/{restaurant_id}", status_code=303)

# RUTA PARA ELIMINAR
@app.post("/restaurants/{restaurant_id}/delete")
def delete_restaurant_action(restaurant_id: str):
    restaurant_service.delete_restaurant(restaurant_id)
    return RedirectResponse(url="/", status_code=303)