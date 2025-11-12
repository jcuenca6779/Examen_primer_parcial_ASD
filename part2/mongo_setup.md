# Configuración del Entorno Distribuido

La infraestructura de la Parte 2 se define y gestiona usando Docker y Docker Compose.

## Archivo `docker-compose.yml`

El `docker-compose.yml` define tres servicios:

1.  `mongo1`: Instancia MongoDB 1, expuesta en el puerto `27017`.
2.  `mongo2`: Instancia MongoDB 2, expuesta en el puerto `27018`.
3.  `app`: Contenedor Python que se construye desde el `Dockerfile` local. Se conecta a `mongo1` y `mongo2` usando sus nombres de servicio como hosts (DNS de Docker).

## Pasos de Ejecución

1.  **Construir y Levantar:**
    El siguiente comando construye la imagen de Python (si no existe) y levanta los 3 contenedores.
    bash
    docker-compose up --build

2.  **Verificar Logs:**
    El servicio `app` se ejecutará automáticamente. Se pueden ver los logs de la distribución e inserción de los 100 documentos en la terminal.

3.  **Detener y Limpiar:**
    Para detener los contenedores y eliminar los volúmenes de datos (limpieza completa):
    bash
    docker-compose down -v