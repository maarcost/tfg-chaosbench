# Preparación del entorno

Fecha: 26 de noviembre de 2026.

El entorno de desarrollo del TFG es un equipo con Ubuntu 24.04 LTS. Antes de empezar con los servicios, se han comprobado las herramientas necesarias y se ha preparado un entorno virtual de Python.

## Herramientas detectadas

| Componente | Versión detectada | Resultado |
| --- | --- | --- |
| Sistema operativo | Ubuntu 24.04.5 LTS | Detectado |
| Python | 3.12.3 | Disponible |
| pip | 24.0 | Disponible en el sistema y en `.venv` |
| venv | Incluido en Python | Creación de `.venv` verificada |
| Git | 2.43.0 | Repositorio inicializado y primer commit realizado |
| Docker CLI | 29.1.3 | Cliente disponible |
| Docker Engine | 29.1.3 | Acceso al servidor verificado con `docker info` |
| Docker Compose | 2.40.3 | Complemento disponible |
| tc / iproute2 | iproute2-6.1.0 | Disponible en el anfitrión |
| Visual Studio Code | No comprobada | Comando `code` localizado |


## Comprobación de las herramientas

Desde la terminal, en la carpeta del proyecto:

```bash
python3 --version
python3 -m pip --version
git --version
docker --version
docker compose version
tc -V
docker info
```

La salida de `docker info` muestra tanto el cliente como el servidor, con Docker Engine 29.1.3. El acceso a Docker funciona desde la terminal sin necesidad de cambiar permisos ni la configuración del servicio.

La construcción de imágenes y la comunicación entre contenedores se comprobarán al preparar el primer prototipo.

## Entorno virtual de Python

El entorno virtual permite mantener las dependencias de Python del proyecto separadas de las del sistema. Para crearlo y activarlo:

```bash
python3 -m venv .venv
source .venv/bin/activate
python --version
python -m pip --version
```

La carpeta `.venv` ya está creada. En las siguientes sesiones solo es necesario activarla. Para salir del entorno virtual se utiliza `deactivate`.

Por ahora no se han instalado bibliotecas externas de Python. Se añadirán y documentarán cuando sean necesarias para implementar los servicios y la herramienta.

## Control de versiones

Se ha inicializado el repositorio con Git y se ha realizado un primer commit con el README y `.gitignore`. Este último excluye `.venv`, las cachés y los resultados generados para evitar incluirlos en el historial del proyecto.

## Dependencias futuras del contenedor

La presencia de `tc` en el anfitrión no implica que esté disponible en los contenedores. Cuando se prepare el inyector, su imagen declarará `iproute2` y Compose declarará el permiso `NET_ADMIN`. Se verificará `netem` dentro del laboratorio antes de automatizar los fallos.
