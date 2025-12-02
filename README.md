# Powerplant Production API

Este proyecto implementa un **sistema de planificación de producción de plantas de energía**, siguiendo el **challenge SPaaS de ENGIE**.  
Ahora soporta **cargas multi-hora**, costes de combustible, emisiones de CO2, viento y restricciones de Pmin/Pmax.  

La API está desarrollada en **Python 3.12**, con **FastAPI** y se puede ejecutar localmente o en **Docker**.

---

## 🚀 Características

- Algoritmo **Merit Order** con consideración de costos y emisiones.
- Respeta las restricciones de **Pmin y Pmax** de cada planta.
- Soporte para **producción eólica** proporcional al porcentaje de viento.
- **Multi-hour payloads**: plan de producción por cada hora.
- **Tests unitarios** completos con `pytest`.
- **Dockerfile** listo para despliegue.


## Requisitos
- Python 3.8 o superior

## Instalación
```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```
## Ejecutar api local
```bash
uvicorn main:app --reload --port 8888
```

## Ejecutar api
```bash
uvicorn main:app --reload --port 8888
```

## Doc fastapi
```bash
http://127.0.0.1:8888/docs
```

## Ejecutar test
```bash
pytest
```

## Ejecutar con docker
```bash
docker build -t powerplant-api .
docker run -p 8888:8888 powerplant-api
```






