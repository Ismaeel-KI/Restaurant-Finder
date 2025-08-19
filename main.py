from fastapi import FastAPI, Request, Depends
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session

import models
import database 
import schemas

app = FastAPI()
templates = Jinja2Templates(directory="templates")

models.Base.metadata.create_all(bind=database.engine)

def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()  

@app.get("/", response_class=HTMLResponse)
def home(request: Request, db: Session = Depends(get_db)):
    restaurants = db.query(models.Restaurant).all()
    return templates.TemplateResponse("index.html", {"request": request, "restaurants": restaurants})

@app.get("/add", response_class=HTMLResponse)
def add_page(request: Request):
    return templates.TemplateResponse("add.html", {"request": request})

@app.post("/restaurants")
def add_restaurant(
    restaurant: schemas.RestaurantCreate,  
    db: Session = Depends(get_db)
):
    new_restaurant = models.Restaurant(**restaurant.model_dump())
    db.add(new_restaurant)
    db.commit()
    db.refresh(new_restaurant)
    return {"message": "Restaurant added successfully", "restaurant": new_restaurant.id}

@app.get("/restaurants/search")
def search_restaurants(location: str, db: Session = Depends(get_db)):
    results = db.query(models.Restaurant).filter(
        models.Restaurant.location.ilike(f"%{location}%")
    ).all()
    return results
