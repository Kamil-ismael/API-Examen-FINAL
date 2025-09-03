from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional
import uuid

app = FastAPI()

class Characteristic(BaseModel):
    max_speed: int
    max_fuel_capacity: int

class Car(BaseModel):
    identifier: str
    brand: str
    model: str
    characteristics: Characteristic

class CarCreate(BaseModel):
    brand: str
    model: str
    characteristics: Characteristic

class CarUpdate(BaseModel):
    characteristics: Characteristic

cars_db: List[Car] = []

@app.get("/ping")
def ping():
    return Response(content="pong", media_type="text/plain", status_code=200)

@app.post("/cars", status_code=201)
def create_car(car_data: CarCreate):
    car_id = str(uuid.uuid4())
    new_car = Car(
        identifier=car_id,
        brand=car_data.brand,
        model=car_data.model,
        characteristics=car_data.characteristics
    )
    cars_db.append(new_car)
    return new_car
@app.get("/cars", response_model=List[Car])
def get_cars():
    return cars_db

@app.get("/cars/{car_id}")
def get_car(car_id: str):
    for car in cars_db:
        if car.identifier == car_id:
            return car
    raise HTTPException(
        status_code=404,
        detail=f"Le phone comportant l'id fourni n'existe pas ou n'a pas été trouvé"
    )

@app.put("/cars/{car_id}/characteristics")
def update_car_characteristics(car_id: str, characteristics_update: CarUpdate):
    for i, car in enumerate(cars_db):
        if car.identifier == car_id:
            cars_db[i].characteristics = characteristics_update.characteristics
            return cars_db[i]
    raise HTTPException(
        status_code=404,
        detail="Voiture non trouvée"
    )
