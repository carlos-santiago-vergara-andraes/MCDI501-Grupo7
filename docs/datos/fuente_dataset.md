# Fuente y preparación del dataset

## Identificación

F1 y S1 utilizan **Online Shoppers Purchasing Intention**, opción 5 del apunte *Bases de datos disponibles para el proyecto del curso* de Maidana (2026), sección 3.5, página 6.

| Propiedad | Valor |
|---|---|
| Fuente original | [UCI Machine Learning Repository](https://archive.ics.uci.edu/dataset/468/online+shoppers+purchasing+intention+dataset) |
| Autores y año | C. Sakar y Y. Kastro, 2018 |
| DOI | [10.24432/C5F88Q](https://doi.org/10.24432/C5F88Q) |
| Licencia | Creative Commons Attribution 4.0 |
| Unidad de observación | Sesión de navegación; UCI describe usuarios distintos por sesión durante un período anual |
| Dimensiones | 12.330 filas y 18 columnas: 17 predictoras y un objetivo |
| Objetivo | `Revenue`: `True` si la sesión terminó en compra; `False` en caso contrario |
| Clases | 1.908 compras y 10.422 sesiones sin compra |
| Original | `data/raw/online_shoppers_intention.csv` |
| Tamaño del original | 1.072.063 bytes |
| SHA-256 del original | `b3055ee355f59134d851d32641183cb4a8b45def7124d2f50442a042f358e0d9` |

El CSV se carga con `pd.read_csv(...)`, sin `index_col=0`: la primera columna es `Administrative`, una variable del análisis. Los códigos de sistema operativo, navegador, región y tráfico se tratan como nominales. La documentación y los diccionarios completos se incluyen en ambos notebooks y sus evidencias.

## Descarga e integridad

Desde PowerShell, en la raíz del repositorio:

```powershell
$datasetZip = Join-Path $env:TEMP "online-shoppers.zip"
Invoke-WebRequest -Uri "https://archive.ics.uci.edu/static/public/468/online+shoppers+purchasing+intention+dataset.zip" -OutFile $datasetZip
Expand-Archive -LiteralPath $datasetZip -DestinationPath ".\data\raw" -Force
Get-FileHash -LiteralPath .\data\raw\online_shoppers_intention.csv -Algorithm SHA256
```

La segunda celda de ambos notebooks comprueba la huella del original, las dimensiones, el objetivo, las columnas no modificadas, las posiciones ocultadas y el respaldo de sus valores.

## Copia compartida con datos perdidos

El original está completo. La sección 2 del apunte exige generar entre 10 % y 15 % de datos perdidos MCAR en una o dos variables numéricas, usando una semilla fija y conservando los valores originales.

Se seleccionaron `ProductRelated_Duration` y `BounceRates`. La preparación utiliza `numpy.random.default_rng(42)` y, sucesivamente para cada variable, selecciona 1.233 posiciones mediante `choice(..., replace=False)` y las ordena antes de registrar el respaldo. La selección es uniforme e independiente de los valores; MCAR es una propiedad del diseño de ocultamiento.

| Archivo | Función |
|---|---|
| `data/raw/online_shoppers_intention.csv` | Original completo, conservado intacto |
| `data/processed/online_shoppers_intention_mcar.csv` | Copia analítica compartida por F1 y S1 |
| `docs/evidencias/datos/valores-originales-mcar.csv` | Respaldo de las 2.466 celdas ocultadas |

El respaldo contiene `fila_csv_base_0`, `variable` y `valor_original`. La posición se cuenta desde cero, excluyendo el encabezado; no representa una identidad personal ni el número de línea del archivo.

Hay 1.233 datos perdidos por variable, 110 filas compartidas por las selecciones y 2.356 sesiones con al menos una ausencia. Las 12.330 filas y `Revenue` se conservan completas. No se imputan valores en F1 o S1; el respaldo se reserva para evaluar la imputación posterior.

## Rutina de preparación

La preparación original se realizó desde PowerShell. Su procedimiento queda conservado en [preparar_dataset_mcar.py](preparar_dataset_mcar.py):

```powershell
& .\.venv\Scripts\python.exe .\docs\datos\preparar_dataset_mcar.py
```

Si ambos archivos preparados ya existen, la rutina verifica sus posiciones y valores y los conserva. Si ninguno existe, crea la copia y su respaldo. F1 y S1 leen esos archivos sin volver a generar ausencias. Las huellas de los insumos se registran en los JSON de ejecución de cada evaluación, calculadas en el entorno donde se ejecutan.

## Decisiones de análisis

Se conservan ceros, extremos y 125 perfiles coincidentes adicionales. Las coincidencias se identifican sobre el original completo y no demuestran que correspondan a la misma sesión. S1 compara su exclusión en un escenario separado. Los procedimientos utilizan los casos disponibles e informan n efectivos; los logaritmos y submuestreos de los gráficos solo afectan su visualización.

Las métricas resumen la sesión. Antes del modelamiento se deberá definir el momento de predicción y comprobar la disponibilidad de las variables, especialmente `PageValues` por su vínculo con transacciones.

## Referencias

Maidana, J. P. (2026). *Bases de datos disponibles para el proyecto del curso* [Apunte, secciones 2 y 3.5]. Universidad Andrés Bello.

Sakar, C., & Kastro, Y. (2018). *Online Shoppers Purchasing Intention Dataset* [Conjunto de datos]. UCI Machine Learning Repository. https://doi.org/10.24432/C5F88Q
