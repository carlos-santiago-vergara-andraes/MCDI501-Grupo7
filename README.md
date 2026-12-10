# MCDI501 — Estadística computacional para la toma de decisiones

Universidad Andrés Bello.  
Integrante: Carlos Vergara Andraes. Grupo: 7.

Proyecto de análisis de **Online Shoppers Purchasing Intention**, dataset 5 del listado autorizado del curso. Se estudian 12.330 sesiones de comercio electrónico, con 17 predictoras y el objetivo binario `Revenue`, que indica si una sesión terminó en compra.

## Pregunta y alcance

¿Cómo se relacionan el comportamiento de navegación y el tipo de visitante con que una sesión termine en compra?

F1 caracteriza los datos y aplica inferencia básica. S1 amplía el análisis con relaciones bivariadas, comparación de medias, tamaños del efecto y sensibilidad. S2 valida los resultados de S1 mediante bootstrap y permutación, simula escenarios de compra con Monte Carlo, genera datos sintéticos parciales y evalúa robustez y sensibilidad. El estudio es observacional y retrospectivo: describe asociaciones entre sesiones, sin atribuir causalidad ni acreditar rendimiento predictivo.

## Datos compartidos por F1, S1 y S2

| Recurso | Ubicación y función |
|---|---|
| Dataset original | [online_shoppers_intention.csv](data/raw/online_shoppers_intention.csv), conservado intacto |
| Copia analítica | [online_shoppers_intention_mcar.csv](data/processed/online_shoppers_intention_mcar.csv), utilizada en las tres evaluaciones |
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
| Sumativa 2 | [01-validacion-simulacion-remuestreo.ipynb](03-evaluaciones/sumativa-2-validacion-simulacion-remuestreo/01-validacion-simulacion-remuestreo.ipynb) | [MCDI501_Sumativa_S2_Grupo7.pdf](03-evaluaciones/sumativa-2-validacion-simulacion-remuestreo/informe/MCDI501_Sumativa_S2_Grupo7.pdf) | [MCDI501_Sumativa_S2_Grupo7.docx](03-evaluaciones/sumativa-2-validacion-simulacion-remuestreo/informe/MCDI501_Sumativa_S2_Grupo7.docx) |

| Ejecución validada | Celdas de código | CSV exportados | Figuras PNG | Evidencias | Figuras |
|---|---|---|---|---|---|
| F1 | 13 consecutivas, sin errores | 17 | 4 | [formativa-1](docs/evidencias/formativa-1/) | [formativa-1](docs/figuras/formativa-1/) |
| S1 | 20 consecutivas, sin errores | 25 | 7 | [sumativa-1](docs/evidencias/sumativa-1/) | [sumativa-1](docs/figuras/sumativa-1/) |
| S2 | 16 consecutivas, sin errores | 14 | 7 | [sumativa-2](docs/evidencias/sumativa-2/) | [sumativa-2](docs/figuras/sumativa-2/) |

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

## Validación y simulación de S2

Se aplican 10.000 remuestras bootstrap a tres parámetros de S1: proporción de compra, duración media de productos y diferencia de duración entre sesiones con y sin compra. Se comparan los intervalos percentil y BCa con los intervalos clásicos. También se evalúa la estabilidad de tres correlaciones mediante 10.000 remuestras pareadas por relación.

La prueba bilateral de permutación contrasta la **diferencia de duraciones**, utilizando el estadístico de Welch y recalculando su error estándar en cada reasignación. Se conservan los tamaños de los grupos observados. Con distribuciones y varianzas diferentes, su justificación para igualdad de medias es asintótica; la exactitud finita requiere intercambiabilidad.

| Resultado de S2 | Estimación e interpretación |
|---|---|
| Proporción de compra | 15,47 %; IC BCa del 95 % [14,84 %; 16,14 %] |
| Duración media de productos | 1.192,92 s; IC BCa del 95 % [1.159,26; 1.230,33] s |
| Diferencia de duración | 787,97 s; IC BCa del 95 % [679,73; 907,06] s, positivo y cercano al IC clásico |
| Permutación de la diferencia | 10.000 repeticiones; T observado = 13,630; cero excedencias absolutas; p bilateral corregido ≈ 0,000100 |
| Monte Carlo binomial | 10.000 iteraciones; media de 1.907,23 compras e intervalo central de simulación del 95 % [1.829; 1.985], en grupos de 12.330 sesiones |
| Robustez frente a extremos | Al limitar los tiempos al percentil 99 de cada grupo, la diferencia es 802,22 s; mantiene su dirección, pero cambia el estimando |
| Sensibilidad de la tasa | Escenarios de ±10 % relativo en la tasa de compra, manteniendo fijo el número de sesiones |
| Datos sintéticos | 12.330 registros artificiales con tipo de visitante, compra y duración; reproducción parcial de las distribuciones |

Cero excedencias no significa p = 0: la resolución de la prueba es 1/10.001. El modelo Monte Carlo mantiene fija la tasa de compra de S1; su intervalo describe conteos simulados y no es un intervalo de confianza de esa tasa. Los datos sintéticos no completan los faltantes MCAR ni aportan evidencia empírica independiente.

| Recurso de S2 | Ubicación |
|---|---|
| Resultados validados para S3 | [resultados-validados-s2.json](docs/evidencias/sumativa-2/resultados-validados-s2.json) |
| Síntesis de hallazgos y límites | [resultados-validados-s2.md](docs/evidencias/sumativa-2/resultados-validados-s2.md) |
| Prueba de permutación | [prueba-permutacion.csv](docs/evidencias/sumativa-2/prueba-permutacion.csv) |
| Figura de permutación | [permutacion-duracion.png](docs/figuras/sumativa-2/permutacion-duracion.png) |
| Dataset sintético parcial | [online-shoppers-parcial-lognormal.csv](data/synthetic/sumativa-2/online-shoppers-parcial-lognormal.csv) |
| Registro de ejecución | [ejecucion-s2.json](docs/evidencias/sumativa-2/ejecucion-s2.json) |

Para S3 se propone un modelo base sin `PageValues` hasta verificar su disponibilidad antes del resultado de compra. Las imputaciones se ajustarán después de separar entrenamiento y evaluación; el respaldo MCAR se utilizará como referencia para comparar valores imputados con los originales.

## Entorno y ejecución

Las ejecuciones revisadas utilizan Windows 11, Python 3.13.17 y el kernel `.venv` del proyecto. Las versiones de análisis verificadas son NumPy 2.5.5, pandas 3.1.2, SciPy 1.18.1 y Matplotlib 3.11.2.

1. Abrir la carpeta completa `MCDI501-Grupo7` en VS Code.
2. Preparar las dependencias según la [guía de instalación](docs/entorno/instalacion_entorno.md).
3. Mantener los tres insumos de datos en las rutas indicadas arriba.
4. Abrir el notebook de la evaluación y seleccionar `.venv\Scripts\python.exe`.
5. Reiniciar el kernel, ejecutar **Run All** y guardar las salidas.
6. En S2, comprobar que la última celda informe controles completados, 14 CSV, siete figuras y un dataset sintético. Cada ejecución actualiza los resultados y su registro JSON; el informe Word y su exportación PDF se mantienen por separado.

| Documentación | Archivo |
|---|---|
| Entorno y evidencias | [docs/entorno/README.md](docs/entorno/README.md) |
| Ejecución de F1 | [ejecucion_f1.md](docs/entorno/ejecucion_f1.md) |
| Ejecución de S1 | [ejecucion_s1.md](docs/entorno/ejecucion_s1.md) |
| Ejecución de S2 | [ejecucion_s2.md](docs/entorno/ejecucion_s2.md) |
| Registro del entorno | [entorno_desarrollo.json](docs/evidencias/entorno_desarrollo.json) |
| Dependencias directas | [requirements.txt](requirements.txt) |
| Inventario de versiones | [requirements.lock.txt](requirements.lock.txt) |

## Fuente del dataset

Sakar, C., & Kastro, Y. (2018). *Online Shoppers Purchasing Intention Dataset* [Conjunto de datos]. UCI Machine Learning Repository. https://doi.org/10.24432/C5F88Q
