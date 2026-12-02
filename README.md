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
Prototipo ejecuta la API y el servicio Edge mediante Docker Compose

-API valida y registra eventos recibidos en `api/eventos.log`, en formato JSONL.
-El Edge genera eventos cada dos segundos y los guarda antes de enviarlos
-Los eventos pendientes se conservan en `edge/pendientes.json` y se recuperan al reiniciar o recrear el contenedor
-La generación y el envío se ejecutan en hilos separados
-Cada evento retira los eventos pendientes unicamente al recibir HTTP 201
-Se han probado el retardo, la pérdida parcial y el corte total del tráfico de salida del Edge, así como la recuperación posterior.

Los reintentos conservan el UUID original. La API registra cada recepción, por lo que pueden existir duplicados si se pierde información.

Todavía no se han implementado CLI, ni cálculo de métricas ni informes.

## Pruebas manuales de fallos de red
El contenedor Edge incluye `tc` para aplicar los fallos, por la interfaz de red `eht0`

Arrancamos los servicios:
```bash docker compose up --build```

Desde otra terminal, aplicar uno de los siguientes fallos:

## Retardo 150 ms
```bash compose exec edge tq qdisc replace dev eth0 root netem delay 150ms```

## Retardo 30 ms
```bash compose exec edge tq qdisc replace dev eth0 root netem delay 30s```

Con el timeout de envío es de 5 segundos, este retardo provoca errores de espera y acumulación de pendientes

## Pérdida parcial de paquetes
```bash compose exec edge tq qdisc replace dev eth0 root netem loss 90%```

El porcentaje afecta a los paquetes, no a los eventos. Algunos envíos pueden ccompletarse gracias a las retransmisiones de TCP

## Corte total del tráfico de salida
```bash compose exec edge tq qdisc replace dev eth0 root netem loss 100%```


## Restaurar la red
```bash compose exec edge tq qdisc rdel dev eth0 root```

Los fallos permanecen activos hasta retirarlos o eliminar el contenedor. Tras restaurar la red, el Edge reintenta los eventos pendientes

Para consultar la cola:
```cat edge/pendientes.json```


## Próximas tareas
-Automatizar las pruebas mediante CLI y escenarios YAML
-Registrar las fases de cada ejecución con marcas temporales
-Calcular disponibilidad, acumulación, recuperación y consistencia
-Generar informes y comparar ejecuciones



