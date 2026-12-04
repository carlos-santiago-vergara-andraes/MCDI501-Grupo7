# Ejecución de la Sumativa 1 en VS Code

MCDI501, Grupo 7. Integrante: Carlos Vergara Andraes. Dataset: Online Shoppers Purchasing Intention.

## Notebook e insumos

Notebook: `03-evaluaciones/sumativa-1-analisis-exploratorio-inferencial/01-analisis-exploratorio-inferencial.ipynb`. La versión revisada conserva **20 celdas de código consecutivas, sin errores**, ejecutadas con Python 3.13.17 y el intérprete `.venv` de `MCDI501-Grupo7`.

| Insumo | Ruta desde la raíz |
|---|---|
| CSV original | `data/raw/online_shoppers_intention.csv` |
| Copia MCAR | `data/processed/online_shoppers_intention_mcar.csv` |
| Valores ocultados | `docs/evidencias/datos/valores-originales-mcar.csv` |

La segunda celda busca la raíz desde el directorio actual y sus superiores, mediante la existencia del CSV original. Comprueba su SHA-256, las dimensiones, las columnas no modificadas, los faltantes y el respaldo. Las rutas de salida se construyen desde esa raíz.

## Procedimiento

1. Abrir la carpeta completa del proyecto en VS Code.
2. Abrir el notebook indicado arriba.
3. Seleccionar `.venv\Scripts\python.exe` del proyecto en **Select Kernel**.
4. Reiniciar el kernel, ejecutar **Run All** y guardar el notebook con las salidas.
5. Comprobar que los contadores van de 1 a 20 y que la última celda informa 25 CSV y 7 figuras.

La primera celda muestra el intérprete efectivo, Python y las versiones NumPy 2.5.5, pandas 3.1.2, SciPy 1.18.1 y Matplotlib 3.11.2. La instalación se documenta en [instalacion_entorno.md](instalacion_entorno.md).

## Secuencia de celdas de código

| Celda | Contenido |
|---|---|
| 1 | Intérprete, sistema y versiones de análisis |
| 2 | Carga e integridad del original, copia MCAR y respaldo |
| 3 | Diccionario y clasificación estadística de las 18 variables |
| 4 | Calidad de datos y documentación del mecanismo MCAR |
| 5 | Frecuencias y figura del objetivo Revenue |
| 6 | Descriptivos y comparación antes/después de MCAR |
| 7 | Frecuencias de las variables categóricas |
| 8 | Histogramas de páginas de productos, duración y rebote |
| 9 | Boxplots por resultado de compra y resúmenes en escala original |
| 10 | Correlaciones de Pearson y Spearman, con n por pareja |
| 11 | Dispersión, selección visual reproducible y exportación de puntos |
| 12 | Tres medias y proporción de compra con intervalos del 95 % |
| 13 | Diagnóstico de duración por compra y gráficos Q-Q |
| 14 | Chi-cuadrado entre VisitorType y Revenue, esperadas y V de Cramér |
| 15 | Tasas de compra e intervalos de Wilson |
| 16 | Welch para duración, intervalo de diferencia y d de Cohen |
| 17 | Ajuste de Holm para los dos contrastes principales |
| 18 | Sensibilidad a perfiles coincidentes identificados antes de MCAR |
| 19 | Diagnóstico descriptivo de colas y medias recortadas |
| 20 | Síntesis, huellas e inventario JSON de ejecución |

## Datos y tratamiento

Se conservan 12.330 filas y 18 columnas, sin utilizar la primera columna como índice. `Revenue` contiene 1.908 compras y 10.422 no compras. La copia MCAR tiene 1.233 datos perdidos en `ProductRelated_Duration` y otros 1.233 en `BounceRates`, preparados una sola vez con semilla 42. Se utilizan casos disponibles y no se imputan valores.

Los códigos nominales se excluyen de las correlaciones cuantitativas. Se conservan ceros y extremos. La [fuente del dataset](../datos/fuente_dataset.md) documenta procedencia, controles y rutina de preparación.

## Exportaciones

En `docs/evidencias/sumativa-1/`, se generan 25 CSV:

- `asociacion-visitante-compra.csv`.
- `boxplots-resumen.csv`.
- `calidad-controles.csv`.
- `calidad-faltantes.csv`.
- `comparacion-descriptiva-mcar.csv`.
- `correlaciones-n-pares.csv`.
- `correlaciones-pearson.csv`.
- `correlaciones-spearman.csv`.
- `descriptivos-analiticos.csv`.
- `descriptivos-originales.csv`.
- `diagnostico-colas-duracion.csv`.
- `diagnostico-duracion-por-compra.csv`.
- `diccionario-variables.csv`.
- `dispersion-muestreo.csv`.
- `dispersion-puntos.csv`.
- `frecuencias-categoricas.csv`.
- `frecuencias-esperadas.csv`.
- `frecuencias-objetivo.csv`.
- `intervalos-confianza.csv`.
- `prueba-chi-cuadrado.csv`.
- `prueba-welch-duracion.csv`.
- `resumen-contrastes.csv`.
- `sensibilidad-perfiles-coincidentes.csv`.
- `tabla-contingencia-visitante-compra.csv`.
- `tasas-visitante-intervalos.csv`.

Además, `ejecucion-s1.json` registra los insumos, versiones, huellas y resultados de la ejecución.

En `docs/figuras/sumativa-1/`, se generan 7 PNG:

- `boxplots-por-compra.png`.
- `compra-por-tipo-visitante.png`.
- `correlaciones-navegacion.png`.
- `dispersion-navegacion.png`.
- `distribucion-compra.png`.
- `distribuciones-predictoras.png`.
- `probabilidad-normal-duracion-por-grupo.png`.

Los resultados y gráficos del informe corresponden al notebook ejecutado. Los cambios de escala y submuestreos utilizados para visualizar no modifican las observaciones empleadas en los contrastes.
