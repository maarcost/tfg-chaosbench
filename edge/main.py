import json
import time
import os
from datetime import datetime, timezone
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen
from uuid import uuid4
import signal
from threading import Lock, Thread

#direccion de la api, si no existe utiliza su valor, y si no existe, utiliza la que está indicada.
URL_API = os.getenv("URL_API","http://127.0.0.1:8001/eventos")

# Archivo donde se conservaran los eventos pendientes
RUTA_PENDIENTES = Path(__file__).resolve().parent / "pendientes.json"

def cargar_pendientes():
    #Si aun no hay archivo, empezamos con una lista vacía
    if not RUTA_PENDIENTES.exists():
        return []
    
    #Recupera eventos guardados en una ejecución anterior
    with RUTA_PENDIENTES.open("r", encoding="utf-8") as archivo:
        return json.load(archivo)

#Guarda la lista de pendientes
def guardar_pendientes(pendientes):
    #Escribe en un archivo temporal
    ruta_tmp = RUTA_PENDIENTES.with_suffix(".tmp")

    with ruta_tmp.open("w", encoding="utf-8") as archivo:
        json.dump(pendientes, archivo, ensure_ascii = False, indent=2)

    #sustituye el archivo anterior cuando la escritura termina
    ruta_tmp.replace(RUTA_PENDIENTES)

#indica si se ha solicitado detener el programa
detener = False

#Bloqueo para evitar modificacion simultanea de archivo pendientes 
bloqueo = Lock()


def solicitar_parada(numero_senal, marco):
    global detener
    detener = True

def generar_evento():
    evento = {
        "id": str(uuid4()),
        "generado_en": datetime.now(timezone.utc).isoformat(),
    }

    with bloqueo:
        pendientes.append(evento)
        guardar_pendientes(pendientes)
        cantidad = len(pendientes)

    print(
        f"Evento generado: {evento['id']}. "
        f"Pendientes: {cantidad}",
        flush=True,
    )


def enviar_pendientes():
    #Intenta enviar los pendientes por orden de creación
    while not detener:
        with bloqueo:
            if not pendientes:
                break
            evento_pendiente = pendientes[0]

        #Convierte el evento a JSON y después a bytes para enviarlo
        datos = json.dumps(evento_pendiente).encode("utf-8")

        peticion = Request(
            URL_API,
            data = datos,
            headers = {"Content-Type" : "application/json"},
            method = "POST",
        )

        try:
            with urlopen(peticion, timeout = 5) as respuesta:
                if respuesta.status != 201:
                    print(
                        f"Respuesta inesperada: HTTP {respuesta.status}",
                        flush=True,
                    )
                    break

        except HTTPError as error:
            print(f"Error HTTP: {error.code}", flush=True)          #La API ha respondido con un codigo de error
            break

        except (URLError, TimeoutError) as error:
            print(f"Error de conexion: {error}", flush=True)        #No se pudo completar la comunicacion con la API
            break

        #Solo retira evento tras recibir confirmacion HTTP 201
        #Primero guarda la lista actualizada y despues cambia la memoria
        with bloqueo:
            guardar_pendientes(pendientes[1:])
            pendientes.pop(0)
            cantidad = len(pendientes)

        print(
                f"Evento {evento_pendiente['id']} confirmado. "
                f"Pendientes: {cantidad}",
                flush=True,
        )

def proceso_emisor():
    while not detener:
        enviar_pendientes()
        time.sleep(1)

#SIGTERM: Parada solicitada por Docker
#SIGINT: Ctrl+C desde terminal
signal.signal(signal.SIGTERM, solicitar_parada)
signal.signal(signal.SIGINT, solicitar_parada)

#Recupera los pendientes de la ejecucion anterior
pendientes = cargar_pendientes()

hilo_emisor = Thread(target=proceso_emisor)
hilo_emisor.start()

#repite el envío hasta detener el programa
try:
    while not detener:
        
        generar_evento()        
        time.sleep(2)       #Espera dos segundos antes de generar el siguiente evento.

finally:
    #Solicita que el emisor termine y espera que termine
    detener = True
    hilo_emisor.join()
    print("\nEdge Detenido. Los eventos pendientes quedan registrados.", flush=True,)
