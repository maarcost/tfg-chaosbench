from fastapi import FastAPI             # FastAPI permite crear la aplicación y definir sus rutas HTTP.
from datetime import datetime           # datetime para las fechas y horas, y permite obtener la hora actual.
from uuid import UUID                   # UUID para el identificador del evento y para validar su formato.
from pydantic import BaseModel          # BaseModel permite definir y validar los datos que debe recibir la API.
import json                             # json convierte los registros de Python en texto con formato JSON.
from pathlib import Path                # Path permite construir rutas de archivos.


# __file__ es la ruta de este archivo; resolve() la convierte en absoluta
# y parent obtiene su carpeta. El operador / añade el nombre del log.
# Así, el log queda junto a main.py aunque se arranque desde otra carpeta.
RUTA_LOG = Path(__file__).resolve().parent / "eventos.log"

app = FastAPI()

# Define los campos obligatorios del JSON recibido.
# Pydantic convierte los textos válidos en UUID y datetime.
# Si falta un campo o su formato es incorrecto, FastAPI responde con 422.
class EventoDatos(BaseModel):
    id : UUID
    generado_en : datetime

 # Comprobacion que la API responde
@app.get("/health")
def comprobar_estado():
    return {"estado" : "conectado"}

# Recibos de eventos
@app.post("/eventos", status_code=201)
def recibir_evento(evento: EventoDatos):
    registro = {                                                            # Se construye un diccionario con valores que pueden guardarse en JSON.
        "id" : str(evento.id),                                              # Se construye un diccionario con valores que pueden guardarse en JSON.
        "generado_en" : evento.generado_en.isoformat(),                     # Se construye un diccionario con valores que pueden guardarse en JSON.
        "recibido_en" : datetime.now().astimezone().isoformat(),            # Obtiene la hora actual, añade la zona horaria local y la pasa a texto.
        "resultado" : "recibido",
    }

    # Abre el log en modo añadir para conservar el contenido anterior y crea el archivo si no existe. 
    # El bloque with cierra el archivo automáticamente al terminar.
    with RUTA_LOG.open("a", encoding="utf-8") as archivo:
        archivo.write(json.dumps(registro, ensure_ascii=False) + "\n")        # dumps convierte el diccionario en una cadena JSON.
    return registro                 # Devuelve los datos guardados como respuesta JSON al cliente. y cada recepción añade una línea, aunque el identificador esté repetido.

