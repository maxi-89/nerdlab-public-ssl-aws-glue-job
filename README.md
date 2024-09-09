# AWS Glue ETL Job with Serverless Framework

## Descripción

Este proyecto configura un trabajo de AWS Glue utilizando el Serverless Framework. El trabajo está diseñado para ejecutar un script de Spark que realiza las siguientes tareas:

1. **Extracción de Datos**: Conecta a una base de datos MySQL para extraer datos utilizando una consulta SQL personalizada.
2. **Transformación de Datos**: Procesa los datos extraídos.
3. **Carga de Datos**: Guarda los datos transformados en formato CSV en un bucket de S3.

## Estructura del Proyecto

- **`serverless.yml`**: Archivo de configuración para el despliegue del trabajo de Glue con el Serverless Framework.
- **`src/script.py`**: Script de Python que se ejecuta como parte del trabajo de Glue.

## Configuración del `serverless.yml`

El archivo `serverless.yml` se utiliza para definir la infraestructura y la configuración del trabajo de Glue. A continuación, se detallan las secciones clave:

### `provider`

Configura el proveedor de servicios en la nube, en este caso, AWS. Incluye información como la región y etiquetas para la pila.

### `package`

Especifica qué archivos deben ser excluidos del paquete al desplegar.

### `plugins`

Define los plugins necesarios, en este caso, el plugin `serverless-glue` para gestionar trabajos de Glue.

### `Glue`

Configura el trabajo de Glue, incluyendo:
- **`bucketDeploy`**: Bucket de S3 donde se almacenarán los archivos.
- **`createBucket`**: Opción para crear el bucket si no existe.
- **`createBucketConfig`**: Configuración para el bucket, como permisos de acceso.
- **`jobs`**: Configuración específica para el trabajo de Glue, incluyendo el nombre, tipo, versión de Glue, y opciones adicionales como el rol IAM, el número de trabajadores, y los argumentos por defecto.
- **`triggers`**: Define los triggers que inician el trabajo de Glue, como el cronograma y los argumentos del trabajo.

## Configuración de Variables de Entorno

Asegúrate de definir las siguientes variables de entorno antes de desplegar:

- `s3_bucket`: Nombre del bucket de S3 para almacenar archivos.
- `job_name`: Nombre del trabajo de Glue.
- `glue_script_python_file_name`: Ruta del script Python en S3.
- `glue_iam`: ARN del rol IAM para el trabajo de Glue.
- `DB_HOST`: URL de la base de datos MySQL.
- `DB_USER`: Usuario de la base de datos MySQL.
- `DB_PASS`: Contraseña de la base de datos MySQL.
- `DB_TABLE`: Nombre de la tabla en la base de datos MySQL.
- `S3_PATH`: Ruta de destino en S3.
- `local_path`: Ruta local de archivos de soporte.
- `s3_prefix_glue_script`: Prefijo en S3 para el script de Glue.

## Despliegue

Para desplegar este trabajo de Glue con el Serverless Framework, asegúrate de tener configuradas las variables de entorno y luego ejecuta:

```bash
serverless deploy
