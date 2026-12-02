#Biblioteca que usa Edge
FROM python:3.12-slim

# iproute2 incluye ip y tc, necesarios para las pruebas de red con netem.
RUN apt-get update \
    && apt-get install -y --no-install-recommends iproute2 \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

COPY edge/main.py ./main.py

CMD ["python", "-u", "main.py"]

