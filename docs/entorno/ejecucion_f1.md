# Ejecución de la Formativa 1 en VS Code

MCDI501, Grupo 7. Integrante: Carlos Vergara Andraes. Dataset: Online Shoppers Purchasing Intention.

## Notebook e insumos

Notebook: `03-evaluaciones/formativa-1-eda-inferencia/01-exploracion-inicial.ipynb`. La versión revisada conserva **13 celdas de código consecutivas, sin errores**, ejecutadas con Python 3.13.17 y el intérprete `.venv` de `MCDI501-Grupo7`.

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
5. Comprobar que los contadores van de 1 a 13 y que la última celda informa 17 CSV y 4 figuras.

La primera celda muestra el intérprete efectivo, Python y las versiones NumPy 2.5.5, pandas 3.1.2, SciPy 1.18.1 y Matplotlib 3.11.2. La instalación se documenta en [instalacion_entorno.md](instalacion_entorno.md).

## Secuencia de celdas de código

| Celda | Contenido |
|---|---|
| 1 | Intérprete, sistema y versiones de análisis |
| 2 | Localización de raíz, carga de los tres insumos y validación de integridad |
| 3 | Diccionario, clasificación estadística y rol de las variables |
| 4 | Calidad, coincidencias y datos perdidos originales/MCAR |
| 5 | Frecuencias y figura del objetivo Revenue |
| 6 | Descriptivos originales, analíticos y comparación por MCAR |
| 7 | Frecuencias de las ocho variables categóricas |
| 8 | Histogramas de páginas de productos, duración y rebote |
| 9 | Pearson, Spearman, tamaños por pareja y gráfico de navegación |
| 10 | Tres medias y proporción de compra con intervalos del 95 % |
| 11 | Chi-cuadrado de tipo de visitante y compra, esperadas y V de Cramér |
| 12 | Tasas de compra e intervalos de Wilson por tipo de visitante |
| 13 | Síntesis y registro JSON de ejecución |

## Datos y tratamiento

Se conservan 12.330 filas y 18 columnas, sin utilizar la primera columna como índice. `Revenue` contiene 1.908 compras y 10.422 no compras. La copia MCAR tiene 1.233 datos perdidos en `ProductRelated_Duration` y otros 1.233 en `BounceRates`, preparados una sola vez con semilla 42. Se utilizan casos disponibles y no se imputan valores.

Los códigos nominales se excluyen de las correlaciones cuantitativas. Se conservan ceros y extremos. La [fuente del dataset](../datos/fuente_dataset.md) documenta procedencia, controles y rutina de preparación.

## Exportaciones

En `docs/evidencias/formativa-1/`, se generan 17 CSV:

- `asociacion-visitante-compra.csv`.
- `calidad-controles.csv`.
- `calidad-faltantes.csv`.
- `comparacion-descriptiva-mcar.csv`.
- `correlaciones-n-pares.csv`.
- `correlaciones-pearson.csv`.
- `correlaciones-spearman.csv`.
- `descriptivos-analiticos.csv`.
- `descriptivos-originales.csv`.
- `diccionario-variables.csv`.
- `frecuencias-categoricas.csv`.
- `frecuencias-esperadas.csv`.
- `frecuencias-objetivo.csv`.
- `intervalos-confianza.csv`.
- `prueba-chi-cuadrado.csv`.
- `tabla-contingencia-visitante-compra.csv`.
- `tasas-visitante-intervalos.csv`.

Además, `ejecucion-f1.json` registra los insumos, versiones, huellas y resultados de la ejecución.

En `docs/figuras/formativa-1/`, se generan 4 PNG:

- `compra-por-tipo-visitante.png`.
- `correlaciones-navegacion.png`.
- `distribucion-compra.png`.
- `distribuciones-predictoras.png`.

Los resultados y gráficos del informe corresponden al notebook ejecutado. Los cambios de escala y submuestreos utilizados para visualizar no modifican las observaciones empleadas en los contrastes.
