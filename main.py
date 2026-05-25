from fastapi import FastAPI, Query, HTTPException
import random
import math

app = FastAPI()

@app.get("/about")
async def get_about():
    return {
        "full_name": "Мусатов Тимофей Артемович",
        "group": "ИСТ-333901",
        "course": 3,
        "university": "НТИ УрФУ",
        "github_url": "https://github.com/xam196"
    }

@app.get("/rnd")
async def get_random_number(min: int = 1, max: int = 100):
    if min >= max:
        raise HTTPException(400, "min должен быть меньше max")
    return {"value": random.randint(min, max)}

@app.post("/t_square")
async def calculate_triangle(a: float, b: float, c: float):
    if a <= 0 or b <= 0 or c <= 0:
        raise HTTPException(400, "Стороны должны быть больше 0")
    if a + b <= c or a + c <= b or b + c <= a:
        raise HTTPException(400, "Треугольник не существует")
    
    perimeter = a + b + c
    s = perimeter / 2
    area = math.sqrt(s * (s - a) * (s - b) * (s - c))
    
    return {"perimeter": perimeter, "area": area}

@app.get("/convert/{from_unit}/{to_unit}/{value}")
async def convert(from_unit: str, to_unit: str, value: float):
    if from_unit == "celsius" and to_unit == "fahrenheit":
        result = value * 9/5 + 32
    elif from_unit == "fahrenheit" and to_unit == "celsius":
        result = (value - 32) * 5/9
    else:
        raise HTTPException(400, "Поддерживаются только celsius и fahrenheit")
    
    return {"result": result, "original": value, "from": from_unit, "to": to_unit}