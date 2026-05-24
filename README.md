# EDA - Bloqueos de IPs por LaLiga en España (2026)

## Objetivo

El objetivo de este proyecto es analizar si los bloqueos de IPs ordenados 
por **Javier Tebas** (presidente de LaLiga) a los principales operadores 
de internet en España son realmente efectivos o no.

Para ello hemos realizado un análisis exploratorio de datos (EDA) con datos 
reales obtenidos de la página **hayahora.futbol**.

## Dataset

Los datos se han obtenido a través de la API pública de hayahora.futbol, 
una web creada por ingenieros voluntarios que monitorizan los bloqueos 
mediante sondas instaladas en conexiones domésticas reales de cada operador 
(Movistar, Vodafone, Orange, DIGI y Masmovil).

No son datos oficiales, son datos recogidos de forma independiente.

- **Fuente:** https://hayahora.futbol/estado/data.json
- **Periodo:** 15 de marzo de 2026 - 14 de mayo de 2026
- **Registros:** 179.929 eventos de bloqueo/desbloqueo
- **IPs únicas:** 9.756

## Preguntas

- ¿En qué días y horas se concentran más los bloqueos?
- ¿A partir de qué momento los bloqueos se vuelven masivos?
- ¿Qué proveedores son los más afectados?
- ¿Es efectivo el sistema de bloqueos?

## Pipeline

1. Carga del JSON y aplanado en un DataFrame (`src/io.py`)
2. Validación de columnas (`src/utils.py`)
3. Limpieza y normalización de proveedores (`src/cleaning.py`)
4. Creación de features de fecha (`src/features.py`)
5. Exportación del dataset limpio a `data/processed/`
6. Visualizaciones (`src/viz.py`)

Para ejecutar el pipeline completo:
```bash
python main.py
```

## Hallazgos

- Los bloqueos se concentran entre las **16h y las 22h**, coincidiendo 
con los horarios de los partidos de LaLiga.
- A partir del **24 de abril de 2026** los bloqueos se disparan de forma notable.
- El día más intenso fue el **2 de mayo de 2026** con 17.624 bloqueos.
- El proveedor más afectado fue **Amazon AWS S3** y no Cloudflare 
como mucha gente piensa.
- El **91% de las IPs se bloquean más de una vez**, lo que demuestra 
que el sistema no es efectivo.