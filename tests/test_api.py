from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

payload = {
    "load": 480,
    "fuels": {
        "gas": 13.4,
        "kerosine": 50.8,
        "co2": 20,
        "wind": 60
    },
    "powerplants": [
        {"name": "wind1", "type": "windturbine", "efficiency": 1, "pmin": 0, "pmax": 288},  # 60% wind = 172.8
        {"name": "gas1", "type": "gasfired", "efficiency": 0.5, "pmin": 100, "pmax": 200},
        {"name": "jet1", "type": "turbojet", "efficiency": 0.3, "pmin": 0, "pmax": 100}
    ]
}


def test_productionplan_status():
    response = client.post("/productionplan", json=payload)
    assert response.status_code == 200


def test_response_is_list():
    response = client.post("/productionplan", json=payload)
    result = response.json()
    assert isinstance(result, list)
    assert all(isinstance(plant, dict) for plant in result)


def test_sum_of_power_equals_load():
    response = client.post("/productionplan", json=payload)
    result = response.json()
    total_produced = sum([plant["p"] for plant in result])
    assert round(total_produced, 1) == payload["load"]
