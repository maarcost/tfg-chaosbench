import json
import time
from datetime import datetime, timezone
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen
from uuid import uuid4
import os

#direccion de la api, si no existe utiliza su valor, y si no existe, utiliza la que está indicada.
URL_API = os.getenv("URL_API","http://127.0.0.1:8001/eventos")

#repite el envío hasta detener el programa
try:
    while True:
        evento = {          #cada evento tiene identificador y fecha
            "id" : str(uuid4()),
            "generado_en" : datetime.now(timezone.utc).isoformat(),
        }

        #Convierte el evento a JSON y después a bytes para enviarlo
        datos = json.dumps(evento).encode("utf-8")

        peticion = Request(
            URL_API,
            data = datos,
            headers = {"Content-Type" : "application/json"},
            method = "POST",
        )

        try:
            with urlopen(peticion, timeout = 5) as respuesta:
                print(
                    f"Evento {evento['id']} enviado: HTTP {respuesta.status}",
                    flush=True,
                )

        except HTTPError as error:
            print(f"Error HTTP: {error.code}", flush=True)          #La API ha respondido con un codigo de error

        except (URLError, TimeoutError) as error:
            print(f"Error de conexion: {error}", flush=True)        #No se pudo completar la comunicacion con la API
        
        time.sleep(2)           #Espera de dos segundas después de cada intento de envío

except KeyboardInterrupt:
    print("\nEdge Detenido.")
