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



