# MCDI501 — Estadística computacional para la toma de decisiones

Universidad Andrés Bello.  
Integrante: Carlos Vergara Andraes. Grupo: 7.

Proyecto de análisis de **Online Shoppers Purchasing Intention**, dataset 5 del listado autorizado del curso. Se estudian 12.330 sesiones de comercio electrónico, con 17 predictoras y el objetivo binario `Revenue`, que indica si una sesión terminó en compra.

## Pregunta y alcance

¿Cómo se relacionan el comportamiento de navegación y el tipo de visitante con que una sesión termine en compra?

F1 caracteriza los datos y aplica inferencia básica. S1 amplía el análisis con relaciones bivariadas, comparación de medias, tamaños del efecto y sensibilidad. El estudio es observacional y retrospectivo: describe asociaciones entre sesiones, sin atribuir causalidad ni acreditar rendimiento predictivo.

## Datos compartidos por F1 y S1

| Recurso | Ubicación y función |
|---|---|
| Dataset original | [online_shoppers_intention.csv](data/raw/online_shoppers_intention.csv), conservado intacto |
| Copia analítica | [online_shoppers_intention_mcar.csv](data/processed/online_shoppers_intention_mcar.csv), utilizada en ambas evaluaciones |
| Valores ocultados | [valores-originales-mcar.csv](docs/evidencias/datos/valores-originales-mcar.csv), posiciones y valores para evaluar la imputación posterior |
| Fuente y preparación | [fuente_dataset.md](docs/datos/fuente_dataset.md) |
| Rutina de preparación | [preparar_dataset_mcar.py](docs/datos/preparar_dataset_mcar.py) |

El original no contiene datos perdidos. Según el apunte del curso, se generó una única copia MCAR con semilla 42 y 10 % de valores ocultados en `ProductRelated_Duration` y `BounceRates`: 1.233 por variable. Se conserva la misma copia durante el proyecto. Los notebooks verifican los insumos y leen esta versión; no vuelven a generar los datos perdidos ni imputan valores.

Se conservan los ceros, extremos y 125 perfiles coincidentes adicionales. Cada análisis informa su tamaño efectivo. S1 evalúa por separado la exclusión de coincidencias como escenario de sensibilidad.

## Entregas

| Evaluación | Notebook | Informe PDF | Informe Word |
|---|---|---|---|
| Formativa 1 | [01-exploracion-inicial.ipynb](03-evaluaciones/formativa-1-eda-inferencia/01-exploracion-inicial.ipynb) | [MCDI501_Formativa1_Grupo7.pdf](03-evaluaciones/formativa-1-eda-inferencia/informe/MCDI501_Formativa1_Grupo7.pdf) | [MCDI501_Formativa1_Grupo7.docx](03-evaluaciones/formativa-1-eda-inferencia/informe/MCDI501_Formativa1_Grupo7.docx) |
| Sumativa 1 | [01-analisis-exploratorio-inferencial.ipynb](03-evaluaciones/sumativa-1-analisis-exploratorio-inferencial/01-analisis-exploratorio-inferencial.ipynb) | [MCDI501_Sumativa_S1_Grupo7.pdf](03-evaluaciones/sumativa-1-analisis-exploratorio-inferencial/informe/MCDI501_Sumativa_S1_Grupo7.pdf) | [MCDI501_Sumativa_S1_Grupo7.docx](03-evaluaciones/sumativa-1-analisis-exploratorio-inferencial/informe/MCDI501_Sumativa_S1_Grupo7.docx) |

| Ejecución validada | Celdas de código | CSV exportados | Figuras PNG | Evidencias | Figuras |
|---|---|---|---|---|---|
| F1 | 13 consecutivas, sin errores | 17 | 4 | [formativa-1](docs/evidencias/formativa-1/) | [formativa-1](docs/figuras/formativa-1/) |
| S1 | 20 consecutivas, sin errores | 25 | 7 | [sumativa-1](docs/evidencias/sumativa-1/) | [sumativa-1](docs/figuras/sumativa-1/) |

Cada ejecución exporta además su registro JSON. F1 incluye diccionario, calidad, frecuencias, descriptivos, correlaciones, tres medias con intervalos del 95 %, proporción de compra y chi-cuadrado con V de Cramér. S1 agrega boxplots, dispersión, diagnóstico Q-Q, Welch para la duración, d de Cohen, ajuste de Holm, sensibilidad a coincidencias y diagnóstico descriptivo de colas.

## Resultados principales

| Resultado | Estimación |
|---|---|
| Sesiones con compra | 1.908 de 12.330 (15,47 %) |
| Conversión de visitantes nuevos / recurrentes | 24,91 % / 13,93 % |
| Tipo de visitante y compra | χ²(2) = 135,252; p ≈ 4,270 × 10⁻³⁰; V de Cramér = 0,105 |
| Duración media con / sin compra | 1.859,47 s / 1.071,50 s, con n = 1.710 / 9.387 |
| Diferencia de duración, con menos sin compra | 787,97 s; IC del 95 % [674,60; 901,34] s; d = 0,414 |
| Ajuste de Holm | Ambos contrastes conservan p ajustado < 0,001 |

La asociación entre tipo de visitante y compra es pequeña. Las sesiones con compra tienen mayor duración media, sin que esto demuestre un efecto causal de prolongar una visita. Las colas, el origen de los datos y la disponibilidad temporal de las métricas limitan la interpretación y el modelamiento posterior.

## Entorno y ejecución

Las ejecuciones revisadas utilizan Windows 11, Python 3.13.17 y el kernel `.venv` del proyecto. Las versiones de análisis verificadas son NumPy 2.5.5, pandas 3.1.2, SciPy 1.18.1 y Matplotlib 3.11.2.

1. Abrir la carpeta completa `MCDI501-Grupo7` en VS Code.
2. Preparar las dependencias según la [guía de instalación](docs/entorno/instalacion_entorno.md).
3. Mantener los tres insumos de datos en las rutas indicadas arriba.
4. Abrir el notebook de la evaluación y seleccionar `.venv\Scripts\python.exe`.
5. Reiniciar el kernel, ejecutar **Run All** y guardar las salidas.

| Documentación | Archivo |
|---|---|
| Entorno y evidencias | [docs/entorno/README.md](docs/entorno/README.md) |
| Ejecución de F1 | [ejecucion_f1.md](docs/entorno/ejecucion_f1.md) |
| Ejecución de S1 | [ejecucion_s1.md](docs/entorno/ejecucion_s1.md) |
| Registro del entorno | [entorno_desarrollo.json](docs/evidencias/entorno_desarrollo.json) |
| Dependencias directas | [requirements.txt](requirements.txt) |
| Inventario de versiones | [requirements.lock.txt](requirements.lock.txt) |

## Fuente del dataset

Sakar, C., & Kastro, Y. (2018). *Online Shoppers Purchasing Intention Dataset* [Conjunto de datos]. UCI Machine Learning Repository. https://doi.org/10.24432/C5F88Q
