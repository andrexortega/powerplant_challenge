from fastapi import FastAPI
from pydantic import BaseModel
from typing import List

app = FastAPI()


# ----------- MODELOS -----------

class Fuel(BaseModel):
    gas: float
    kerosine: float
    co2: float = 0
    wind: float

class PowerPlant(BaseModel):
    name: str
    type: str
    efficiency: float
    pmin: float
    pmax: float

class Payload(BaseModel):
    load: float
    fuels: Fuel
    powerplants: List[PowerPlant]


# ----------- ALGORITMO MERIT ORDER AJUSTADO -----------

def compute_cost(pp: PowerPlant, fuels: Fuel):
    if pp.type == "windturbine":
        return 0
    elif pp.type == "gasfired":
        return fuels.gas / pp.efficiency
    elif pp.type == "turbojet":
        return fuels.kerosine / pp.efficiency
    return 999999


def allocate_power(payload: Payload):
    plants = payload.powerplants
    fuels = payload.fuels
    load = payload.load

    # calcular generación máxima por tipo
    plants_with_max = []
    for p in plants:
        if p.type == "windturbine":
            max_output = round(p.pmax * fuels.wind / 100, 1)
        else:
            max_output = p.pmax
        plants_with_max.append({"plant": p, "max": max_output, "cost": compute_cost(p, fuels)})

    # ordenar por mérito (más barato primero)
    plants_sorted = sorted(plants_with_max, key=lambda x: x["cost"])

    result = []
    remaining = load

    for i, item in enumerate(plants_sorted):
        p = item["plant"]
        max_output = item["max"]

        # producir lo que se pueda hasta cubrir remaining
        production = min(max_output, remaining)

        # respetar pmin
        if production < p.pmin:
            production = p.pmin

        # si es la última planta, ajustar para cubrir exactamente la carga
        if i == len(plants_sorted) - 1:
            production = max(min(production, remaining), 0)

        production = round(production, 1)
        remaining -= production

        result.append({"name": p.name, "p": production})

    # corregir pequeños errores de redondeo
    total_produced = sum([r["p"] for r in result])
    if round(total_produced, 1) != load:
        diff = round(load - total_produced, 1)
        # añadir la diferencia a la última planta
        result[-1]["p"] += diff

    return result


# ----------- ENDPOINT -----------

@app.post("/productionplan")
def production_plan(payload: Payload):
    try:
        return allocate_power(payload)
    except Exception as e:
        return {"error": str(e)}
