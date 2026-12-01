# Herramienta de inyección de fallos de red y benchmarking de resiliencia
TFG para automatizar fallos de red entre un servicio Edge y una API central en contenedores, medir su recuperación y generar informes de resultados.

## Estado inicial

- Herramientas comprobadas.
- Entorno virtual de Python creado y comprobado.
- Acceso al servicio de Docker verificado.
- Servicios Edge/API, Docker Compose, inyector, CLI e informes pendientes de desarrollar.

## Requisitos del equipo

El entorno previsto es Linux, preferentemente Ubuntu LTS, con Python 3.11 o superior, soporte para `venv`, Git, Docker Engine y el complemento Docker Compose.

Comprobar las herramientas:

```bash
python3 --version
git --version
docker --version
docker compose version
docker info
```

`docker --version` comprueba que existe la herramienta. `docker info` comprueba además que se puede acceder al servicio; debe funcionar antes de intentar levantar los contenedores.

## Entorno virtual de desarrollo

Desde la carpeta del proyecto:

```bash
python3 -m venv .venv
source .venv/bin/activate
python --version
python -m pip --version
```

La creación de `.venv` solo es necesaria la primera vez. Para sesiones posteriores basta con activarlo. Para salir:

```bash
deactivate
```

## Estado actual
Primer prototipo permite ejecutar dos servicios con Docker Compose:
-Edge: genera eventos con un identificador UUID y una fecha de creación. Envía cada evento a la API y espera dos segundos entre intentos
-API: recibe y valida los eventos y los registra en `api/eventos.log`.

Aun no se implementaron la conservación y el reenvío de eventos pendientes ni inyección de fallos.

## Arquitectura
Edge --> POST /eventos --> API central --> eventos.log

Los dos servicios se comunican mediante Docker Compose. Dentro de esa red, el Edge utiliza la dirección `http://api:8000/eventos`.

## Requisitos 
-Docker Engine
-Docker Compose

## Arranque
Desde la carpeta del proyecto
```bash docker compose up --build ```
Se construyen las imágenes y arranca ambos servicios. El edge empieza a enviar eventos automáticamente. 


## Comprobación de funcionamiento
Documentación de la API disponible de en la dirección:
http://127.0.0.1:8001/docs

Endpoints disponibles:
-GET /health: comprueba que la API está disponible
-POST /eventos: recibe y registra un evento, y devuelve HTTP 201 si se guarda correctamente.

Observar eventos registrados en tiempo real, ejecutar en otra terminal:
```bash tail -f api/eventos.log```

Cada registro contiene:
-`id`: identificador del evento
-`generado_en`: fecha de creacion en el Edge
-`recibido_en`: fecha recepcion en la API
-`resultado`: resultado del registro


## Parada
Pulsar Ctrl+C en la terminal de Docker Compose y después ejecutar:
```bash docker compose down```
Eliminando asi los contenedores y la red de Compose, pero se conserva `api/eventos.log`

## Proximas tareas
-Conservar y reenviar eventos pendientes del Edge
-Introducir fallos de red controlados
-Automatizar escenarios de prueba
-Calcular métricas y generar informes