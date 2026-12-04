# MCDI501 — Estadística computacional para la toma de decisiones

Universidad Andrés Bello.  
Integrante: Carlos Vergara Andraes.  
Grupo: 7.

Proyecto de análisis del dataset **Give Me Some Credit**, con 150.000 perfiles crediticios y 11 variables. Se estudian la calidad de los datos, sus distribuciones y las asociaciones con la morosidad grave a dos años.

## Formativa 1

Exploración inicial, clasificación de variables, revisión de calidad, estadística descriptiva, correlaciones, estimación de parámetros y contraste de asociación entre atrasos y morosidad.

| Recurso | Ubicación |
|---|---|
| Notebook ejecutado | [01-exploracion-inicial.ipynb](03-evaluaciones/formativa-1-eda-inferencia/01-exploracion-inicial.ipynb) |
| Informe | [Carpeta del informe](03-evaluaciones/formativa-1-eda-inferencia/informe/) |
| Resultados numéricos | [Evidencias de F1](docs/evidencias/formativa-1/) |
| Gráficos exportados | [Figuras de F1](docs/figuras/formativa-1/) |
| Procedimiento de ejecución | [ejecucion_f1.md](docs/entorno/ejecucion_f1.md) |

La versión ejecutada contiene 15 celdas de código consecutivas, sin errores guardados. Exporta siete CSV y dos figuras PNG; el gráfico del objetivo también permanece en las salidas del notebook.

## Sumativa 1

Análisis exploratorio e inferencial que amplía el trabajo de F1:

- Estadística descriptiva: media, mediana, moda, varianza, desviación estándar, percentiles, rango, asimetría y curtosis de exceso.
- Frecuencias absolutas y relativas del objetivo.
- Histogramas, boxplots por morosidad y diagramas de dispersión.
- Correlaciones de Pearson y Spearman, con tamaños efectivos por pareja.
- Estimación de tres medias y de la proporción de morosidad con intervalos de confianza del 95 %.
- Prueba chi-cuadrado entre atrasos de 30–59 días y morosidad, con V de Cramér.
- Prueba t de Welch para comparar edades medias según morosidad, con intervalo de la diferencia y d de Cohen.
- Ajuste de Holm para los dos contrastes.
- Análisis de sensibilidad ante la exclusión de perfiles coincidentes.

| Recurso | Ubicación |
|---|---|
| Notebook ejecutado | [01-analisis-exploratorio-inferencial.ipynb](03-evaluaciones/sumativa-1-analisis-exploratorio-inferencial/01-analisis-exploratorio-inferencial.ipynb) |
| Informe | [Carpeta del informe](03-evaluaciones/sumativa-1-analisis-exploratorio-inferencial/informe/) |
| Resultados y registro de ejecución | [Evidencias de S1](docs/evidencias/sumativa-1/) |
| Gráficos exportados | [Figuras de S1](docs/figuras/sumativa-1/) |

La versión ejecutada contiene 17 celdas de código consecutivas, sin errores guardados. Exporta 21 CSV, seis figuras PNG y el registro `ejecucion-s1.json`.

## Datos y decisiones de preparación

El archivo `data/raw/cs-training.csv` se conserva sin modificaciones. Su columna inicial se utiliza como índice.

Se mantiene una copia analítica, `df_analisis`, con las 150.000 filas:

- Se conservan los faltantes originales de ingreso y dependientes.
- Una edad no positiva se recodifica como faltante.
- Los valores 96/98 de tres recuentos de atraso se recodifican provisionalmente como faltantes; su significado no está confirmado.
- Los 609 perfiles coincidentes se conservan en el análisis principal. S1 evalúa su exclusión como escenario de sensibilidad.
- No se imputan valores ni se eliminan automáticamente los extremos.

Cada procedimiento utiliza las observaciones disponibles e informa su tamaño efectivo. Los recortes de visualización no modifican los datos utilizados en los cálculos.

## Resultados principales

La morosidad grave corresponde al **6,684 %** de los perfiles.

Entre los casos con recuento analítico válido de atrasos de 30–59 días, la morosidad es aproximadamente **4,0 % sin atrasos** y **20,4 % con atrasos**. El contraste obtiene p < 0,001 y V de Cramér = 0,241223.

Los perfiles con morosidad presentan una edad media **6,825 años menor** que aquellos sin morosidad. La diferencia tiene un IC del 95 % de [−7,090; −6,561] años y d de Cohen = −0,465162.

Ambos contrastes mantienen p ajustado de Holm < 0,001. Sus magnitudes son similares al excluir los perfiles coincidentes.

Estos resultados describen asociaciones observadas. No establecen causalidad ni acreditan por sí solos utilidad predictiva. La selección de los datos, su representatividad, los faltantes y la posible dependencia entre perfiles limitan la generalización.

## Entorno y documentación

| Recurso | Ubicación |
|---|---|
| Documentación del entorno | [docs/entorno/README.md](docs/entorno/README.md) |
| Instalación y versiones | [instalacion_entorno.md](docs/entorno/instalacion_entorno.md) |
| Fuente e integridad del dataset | [fuente_dataset.md](docs/datos/fuente_dataset.md) |
| Dataset original | [cs-training.csv](data/raw/cs-training.csv) |
| Registro del entorno | [entorno_desarrollo.json](docs/evidencias/entorno_desarrollo.json) |
| Dependencias directas | [requirements.txt](requirements.txt) |
| Inventario de versiones | [requirements.lock.txt](requirements.lock.txt) |

## Ejecución

El entorno registrado utiliza Windows, Python 3.13.17 y VS Code con las extensiones Python y Jupyter.

1. Preparar el entorno virtual y las dependencias según la guía de instalación.
2. Abrir la carpeta completa `MCDI501-Grupo7` en VS Code.
3. Abrir el notebook de la evaluación correspondiente.
4. Seleccionar el kernel `.venv\Scripts\python.exe` de este proyecto.
5. Reiniciar el kernel, ejecutar **Run All** y guardar las salidas.

Cada notebook conserva las exportaciones en las carpetas de su evaluación. La carpeta `.venv` y los archivos temporales se excluyen mediante `.gitignore`.

## Integración de las evaluaciones

La Formativa 1 (F1) y la Sumativa 1 (S1) quedaron consolidadas en `main` mediante un Pull Request desde `entrega-s1`, incluyendo notebooks, informes, evidencias estadísticas, figuras y documentación.