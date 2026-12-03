# Ejecución de la Formativa 1 en VS Code

Asignatura: MCDI501 — Estadística computacional para la toma de decisiones.  
Integrante: Carlos Vergara Andraes. Grupo: 7.

## 1. Alcance y ubicación

Este documento describe la ejecución del notebook de la Formativa 1 en el proyecto `MCDI501-Grupo7`. El notebook conserva 15 celdas de código ejecutadas en orden, con contadores del 1 al 15 y sin errores en las salidas guardadas.

| Elemento | Ubicación |
|---|---|
| Carpeta local del proyecto | `C:\Users\devco\Documents\Magister\MCDI501-Grupo7` |
| Notebook | `03-evaluaciones/formativa-1-eda-inferencia/01-exploracion-inicial.ipynb` |
| Intérprete | `C:\Users\devco\Documents\Magister\MCDI501-Grupo7\.venv\Scripts\python.exe` |
| Dataset | `data/raw/cs-training.csv` |
| Dependencias directas | `requirements.txt` |
| Inventario de versiones del entorno | `requirements.lock.txt` |

El notebook se encuentra dentro de la carpeta de la evaluación. Su segunda celda busca la raíz del proyecto desde el directorio de trabajo y sus directorios superiores, identificando la carpeta que contiene tanto `data/raw/cs-training.csv` como `requirements.txt`. Las rutas de entrada y salida se construyen a partir de esa raíz.

## 2. Entorno registrado

La primera celda registra Python 3.13.17 y el intérprete del entorno virtual de `MCDI501-Grupo7`. Las versiones obtenidas desde el kernel son:

| Paquete | Versión |
|---|---|
| ipykernel | 7.4.0 |
| JupyterLab | 4.6.6 |
| NumPy | 2.5.5 |
| pandas | 3.1.2 |
| SciPy | 1.18.1 |
| Matplotlib | 3.11.2 |
| seaborn | 0.13.2 |

Las importaciones y los procedimientos estadísticos del notebook se completaron sin errores. La comprobación de dependencias realizada en PowerShell con el intérprete de este proyecto produjo `No broken requirements found.`. Este resultado y las salidas del notebook verifican aspectos distintos: compatibilidad de dependencias instaladas y funcionamiento del análisis, respectivamente.

La instalación del entorno se documenta en [instalacion_entorno.md](instalacion_entorno.md).

## 3. Procedimiento de ejecución

1. Abrir la carpeta completa `MCDI501-Grupo7` en VS Code.
2. Abrir `03-evaluaciones/formativa-1-eda-inferencia/01-exploracion-inicial.ipynb`.
3. En **Select Kernel > Python Environments**, seleccionar `.venv\Scripts\python.exe` de `MCDI501-Grupo7`.
4. Reiniciar el kernel y ejecutar **Run All**.
5. Comprobar en la salida de la primera celda que el intérprete corresponde al proyecto y guardar el notebook con sus salidas.

La activación de una terminal no determina el kernel seleccionado en el notebook. La ruta impresa por `sys.executable` en la primera celda identifica el intérprete efectivo.

La comprobación de dependencias puede repetirse desde PowerShell en la raíz del proyecto:

```powershell
Set-Location "C:\Users\devco\Documents\Magister\MCDI501-Grupo7"
& .\.venv\Scripts\python.exe -m pip check
```

## 4. Secuencia de las celdas de código

La numeración corresponde a los contadores de ejecución de las celdas de código; las celdas Markdown contienen las explicaciones e interpretaciones.

| Celda de código | Contenido |
|---|---|
| 1 | Intérprete y versiones de las bibliotecas |
| 2 | Localización de la raíz, carga y estructura del dataset |
| 3 | Cantidad y porcentaje de faltantes originales |
| 4 | Duplicados, edades no positivas y valores 96/98 en atrasos |
| 5 | Inspección de la edad cero y coincidencia de valores señalados |
| 6 | Clasificación estadística y rol de las variables |
| 7 | Distribución y gráfico del objetivo binario |
| 8 | Estadísticas descriptivas de los datos originales |
| 9 | Creación de la copia analítica y comparación de faltantes |
| 10 | Histogramas de edad, ingreso mensual y créditos abiertos |
| 11 | Estadísticas descriptivas de la copia analítica |
| 12 | Asimetría y curtosis de exceso |
| 13 | Correlaciones de Pearson y Spearman, tamaños por pareja y gráficos |
| 14 | Estimaciones puntuales e intervalos de confianza del 95 % |
| 15 | Tabla de contingencia, chi-cuadrado y V de Cramér |

## 5. Datos y tratamiento registrado

El CSV contiene 150.000 filas y 11 variables, utilizando la primera columna como índice. Los resultados iniciales son:

| Comprobación | Resultado |
|---|---|
| Faltantes en `MonthlyIncome` | 29.731 (19,82 %) |
| Faltantes en `NumberOfDependents` | 3.924 (2,62 %) |
| Casos con morosidad grave | 10.026 (6,684 %) |
| Casos sin morosidad grave | 139.974 (93,316 %) |
| Perfiles duplicados según las 11 variables | 609 |
| Edad no positiva | 1 registro |
| Valores 96/98 en los tres recuentos de atraso | 269 perfiles coincidentes |

El objeto `df` conserva los datos originales. En `df_analisis` se recodifican como faltantes una edad no positiva y los valores 96/98 de las tres variables de atraso. Se mantienen las 150.000 filas y los perfiles repetidos; no se imputan valores ni se modifica el CSV. La recodificación de 96/98 se documenta como una decisión analítica provisional.

El histograma de ingreso muestra valores hasta el percentil 99, correspondiente a 25.000. Se omiten 1.168 ingresos superiores únicamente de ese gráfico; los valores permanecen completos para los cálculos estadísticos.

La fuente del dataset se describe en [fuente_dataset.md](../datos/fuente_dataset.md). Como comprobación complementaria de integridad, la huella SHA-256 del CSV incluido en la copia revisada del proyecto es:

```text
3a487359db1e751bee0a7a163768e62af189a5d5c978166ad3598dbf18e25c0c
```

Puede contrastarse desde la raíz con:

```powershell
Get-FileHash -LiteralPath .\data\raw\cs-training.csv -Algorithm SHA256
```

El cálculo de esta huella es complementario: no forma parte de las 15 celdas del notebook.

## 6. Archivos generados

Las exportaciones se realizan con rutas relativas a la raíz del proyecto.

En `docs/figuras/formativa-1/`:

- `distribuciones-predictoras.png`.
- `correlaciones-continuas.png`.

En `docs/evidencias/formativa-1/`:

- `correlaciones-pearson.csv`.
- `correlaciones-spearman.csv`.
- `correlaciones-n-pares.csv`.
- `intervalos-confianza.csv`.
- `asociacion-atrasos-morosidad.csv`.
- `prueba-chi-cuadrado.csv`.
- `frecuencias-esperadas.csv`.

El gráfico del objetivo binario se conserva en la salida de la celda 7; el código actual no lo exporta como un PNG separado.

## 7. Estado de la ejecución y reproducibilidad

El notebook ejecutado, los siete CSV y las dos figuras exportadas están presentes en el proyecto revisado. Los resultados numéricos exportados coinciden con los cálculos sobre el CSV incluido. Los archivos `requirements.txt` y `requirements.lock.txt` están generados y sus siete dependencias directas tienen versiones coincidentes.

La ejecución local del análisis está comprobada mediante las salidas guardadas. Una reproducción independiente desde un clon limpio no está documentada.
