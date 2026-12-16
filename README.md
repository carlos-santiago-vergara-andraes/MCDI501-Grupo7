# MCDI501 — Estadística computacional para la toma de decisiones

Universidad Andrés Bello.  
Integrante: Carlos Vergara Andraes. Grupo: 7.

Proyecto de análisis de **Online Shoppers Purchasing Intention**, dataset 5 del listado autorizado del curso. Se estudian 12.330 sesiones de comercio electrónico, con 17 predictoras y el objetivo binario `Revenue`, que indica si una sesión terminó en compra.

## Pregunta y alcance

¿Cómo se relacionan el comportamiento de navegación y el tipo de visitante con que una sesión termine en compra?

F1 caracteriza los datos y aplica inferencia básica. S1 amplía el análisis con relaciones bivariadas, comparación de medias, tamaños del efecto y sensibilidad. S2 valida los resultados de S1 mediante bootstrap y permutación, simula escenarios de compra con Monte Carlo y evalúa datos sintéticos parciales, robustez y sensibilidad. F2 desarrolla una primera aproximación al modelamiento predictivo. S3 integra esos antecedentes, compara estrategias de imputación, ajusta tres regresiones logísticas y evalúa su desempeño y estabilidad.

El estudio es observacional y retrospectivo. La progresión **S1 → S2 → S3** conecta asociación, validación y predicción, sin atribuir causalidad ni acreditar desempeño operativo en otros comercios.

## Datos compartidos por el proyecto

| Recurso | Ubicación y función |
|---|---|
| Dataset original | [online_shoppers_intention.csv](data/raw/online_shoppers_intention.csv), conservado intacto |
| Copia analítica | [online_shoppers_intention_mcar.csv](data/processed/online_shoppers_intention_mcar.csv), utilizada como insumo común durante el proyecto |
| Valores ocultados | [valores-originales-mcar.csv](docs/evidencias/datos/valores-originales-mcar.csv), posiciones y valores originales para evaluar las estrategias de imputación |
| Fuente y preparación | [fuente_dataset.md](docs/datos/fuente_dataset.md) |
| Rutina de preparación | [preparar_dataset_mcar.py](docs/datos/preparar_dataset_mcar.py) |

El original no contiene datos perdidos. Según el apunte del curso, se generó una única copia MCAR con semilla 42 y 10 % de valores ocultados en `ProductRelated_Duration` y `BounceRates`: 1.233 por variable. Se conserva la misma copia durante el proyecto. Los notebooks verifican los insumos y leen esta versión sin volver a generar las máscaras. F1, S1 y S2 trabajan con valores disponibles. F2 aplica imputación simple y S3 compara eliminación, mediana y regresión. Las imputaciones se mantienen en conjuntos de análisis separados; la copia MCAR y los valores originales guardados permanecen intactos.

Se conservan los ceros, extremos y 125 perfiles coincidentes adicionales. Cada análisis informa su tamaño efectivo. S1 evalúa por separado la exclusión de coincidencias como escenario de sensibilidad.

## Entregas

| Evaluación | Notebook | Informe Word |
|---|---|---|
| Formativa 1 | [01-exploracion-inicial.ipynb](03-evaluaciones/formativa-1-eda-inferencia/01-exploracion-inicial.ipynb) | [MCDI501_Formativa1_Grupo7.docx](03-evaluaciones/formativa-1-eda-inferencia/informe/MCDI501_Formativa1_Grupo7.docx) |
| Sumativa 1 | [01-analisis-exploratorio-inferencial.ipynb](03-evaluaciones/sumativa-1-analisis-exploratorio-inferencial/01-analisis-exploratorio-inferencial.ipynb) | [MCDI501_Sumativa_S1_Grupo7.docx](03-evaluaciones/sumativa-1-analisis-exploratorio-inferencial/informe/MCDI501_Sumativa_S1_Grupo7.docx) |
| Sumativa 2 | [01-validacion-simulacion-remuestreo.ipynb](03-evaluaciones/sumativa-2-validacion-simulacion-remuestreo/01-validacion-simulacion-remuestreo.ipynb) | [MCDI501_Sumativa_S2_Grupo7.docx](03-evaluaciones/sumativa-2-validacion-simulacion-remuestreo/informe/MCDI501_Sumativa_S2_Grupo7.docx) |
| Formativa 2 | [01-modelamiento-predictivo.ipynb](03-evaluaciones/formativa-2-modelamiento-predictivo/01-modelamiento-predictivo.ipynb) | Producto de la evaluación: notebook |
| Sumativa 3 | [01-modelamiento-predictivo-integrado.ipynb](03-evaluaciones/sumativa-3-modelamiento-predictivo-integrado/01-modelamiento-predictivo-integrado.ipynb) | [MCDI501_Sumativa_S3_Grupo7.docx](03-evaluaciones/sumativa-3-modelamiento-predictivo-integrado/informe/MCDI501_Sumativa_S3_Grupo7.docx) |

| Ejecución validada | Celdas de código | CSV exportados | Figuras PNG | Evidencias | Figuras |
|---|---|---|---|---|---|
| F1 | 13 consecutivas, sin errores | 17 | 4 | [formativa-1](docs/evidencias/formativa-1/) | [formativa-1](docs/figuras/formativa-1/) |
| S1 | 20 consecutivas, sin errores | 25 | 7 | [sumativa-1](docs/evidencias/sumativa-1/) | [sumativa-1](docs/figuras/sumativa-1/) |
| S2 | 16 consecutivas, sin errores | 14 | 7 | [sumativa-2](docs/evidencias/sumativa-2/) | [sumativa-2](docs/figuras/sumativa-2/) |
| S3 | 26 consecutivas, sin errores | 27 | 8 | [sumativa-3](docs/evidencias/sumativa-3/) | [sumativa-3](docs/figuras/sumativa-3/) |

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

## Modelamiento predictivo integrado de S3

S3 utiliza los resultados de S1 y S2 y desarrolla la retroalimentación docente sobre asociación con compra, imputación, multicolinealidad, selección de modelos y desequilibrio de clases. La partición es única: **70% entrenamiento y 30% prueba**, estratificada por `Revenue`, con semilla 42; comprende 8.631 y 3.699 sesiones, respectivamente. Las imputaciones, escalas y selecciones se ajustan con entrenamiento.

### Tratamiento de datos faltantes

Se comparan eliminación de observaciones, imputación por mediana e imputación por regresión lineal múltiple. Cada regresión utiliza cuatro predictores observados, elegidos desde S1 y priorizando relaciones estables en S2. **Ni `Revenue` ni `PageValues` participan en los imputadores.** Los valores originales ocultados se utilizan exclusivamente como referencia para evaluar el error.

La estrategia se fija con el RMSE de los ocultos de entrenamiento. La regresión reduce ese error en 53,0% para duración y 64,0% para rebote frente a mediana. La comprobación posterior en prueba mantiene la ventaja de recuperación: el RMSE de duración es 835,21 s con regresión frente a 2.092,40 s con mediana. Ambas imputaciones conservan las 12.330 sesiones; eliminar filas deja 9.974 y descarta el 19,11%.

### Tres modelos y selección

La asociación de cada candidata con `Revenue` se documenta explícitamente en entrenamiento. Las correlaciones entre predictores validadas en S2 se distinguen de las asociaciones con compra. Se conservan ceros y extremos, se aplica `log1p` a páginas de productos y duración, y se estandarizan las numéricas con parámetros de entrenamiento. Visitante recurrente es la categoría de referencia.

| Modelo | Selección y variables retenidas | AUC medio de validación cruzada |
|---|---|---|
| M1, dominio | Duración de productos, tasa de salida y tipo de visitante | 0,7376 |
| M2, stepwise AIC | Variables de M1, proximidad a fecha especial y páginas administrativas | 0,7391 |
| M3, reducido BIC | Duración de productos y tasa de salida; BIC compara seis subconjuntos de una o dos variables originales de M1 | 0,7339 |

La validación cruzada estratificada utiliza cinco particiones dentro de entrenamiento y reaprende la preparación y la selección en cada una. La regla previa favorece menos términos entre procedimientos a no más de 0,005 del mejor AUC medio. **Se selecciona M1**, antes de evaluar prueba. El conjunto candidato excluye rebote y las duraciones administrativa e informativa; el VIF máximo del diseño final de M1 es 2,606.

### Desempeño y costo de ponderar las clases

Se distinguen dos ajustes de cada especificación: **MLE sin pesos** para coeficientes, odds ratios, intervalos de Wald, AIC/BIC y bootstrap; y **reajuste ponderado** para clasificación. Los pesos balanceados aprendidos en entrenamiento son 3,230 para compra y 0,592 para no compra. El umbral permanece en 0,5. Los puntajes ponderados no se interpretan como probabilidades de compra calibradas.

| Clasificador ponderado en prueba | Accuracy | Precision | Recall | F1 | AUC |
|---|---|---|---|---|---|
| M1 | 58,83% | 23,77% | 75,35% | 0,361 | 0,719 |
| M2 | 59,12% | 23,74% | 74,30% | 0,360 | 0,718 |
| M3 | 57,39% | 23,35% | 76,92% | 0,358 | 0,710 |

M1 detecta **431 de 572 compras**, omite 141 y produce **1.382 falsas alarmas**, además de 1.745 no compras correctamente clasificadas. El AUC indica discriminación moderada y la precision muestra que solo 23,77% de las alertas corresponde a compra. Accuracy se interpreta junto con estas métricas y con la referencia que siempre predice sin compra.

La reproducción de F2 mantiene sus variables y preparación: ponderar aumenta las compras detectadas de 3 a 427 y las falsas alarmas de 8 a 1.369. Esta comparación responde a la observación docente y distingue el efecto de ponderar de los cambios de preparación de S3. **Detectar más compras aumenta las falsas alarmas.**

### Bootstrap y diagnósticos

Se generan **2.000 remuestras de entrenamiento con reemplazo**, semilla 20261212, y se reajusta el MLE del modelo seleccionado. Las 2.000 réplicas convergen. Se comparan IC percentiles del 95% para coeficientes y OR con los IC tradicionales de Wald.

| Predictor de M1 | OR MLE | IC bootstrap del 95% del OR | Interpretación |
|---|---|---|---|
| Duración de productos, `log1p` | 1,849 | [1,637; 2,106] | Asociación positiva; intervalo excluye uno |
| Tasa de salida | 0,246 | [0,192; 0,304] | Asociación negativa; intervalo excluye uno |
| Visitante nuevo / recurrente | 1,654 | [1,392; 1,936] | Asociación positiva; intervalo excluye uno |
| Otro / recurrente | 1,772 | [0,699; 3,514] | Estimación imprecisa; intervalo incluye uno y 8% de cambios de signo |

Los OR de las numéricas corresponden a una desviación estándar de la variable utilizada; en duración, de `log(1 + segundos)`. No son cambios directos de probabilidad ni efectos causales. El bootstrap mantiene imputación, escalas y especificación: sus intervalos son condicionales y no incorporan toda la incertidumbre de preparación y selección.

Los diagnósticos incluyen VIF, linealidad en el logit, residuos e influencia. Se detecta no linealidad en el logit (p ≈ 5,60 × 10⁻⁸). Los 417 casos señalados por Cook se conservan como observaciones que requieren interpretación, sin tratarlos automáticamente como errores.

### Impacto de imputar y alcance de la decisión

La comparación final reajusta únicamente M1 con las tres estrategias y utiliza una referencia común de escala. En las mismas **2.998 sesiones de prueba**, el AUC es 0,7070 con eliminación, 0,7080 con mediana y 0,7079 con regresión. Se mantiene regresión por su menor error de recuperación y por conservar sesiones; **no se demuestra una mejora relevante de discriminación frente a mediana**. Los OR, intervalos y tamaños muestrales se comparan en el notebook y el informe.

`PageValues` queda fuera de las tres especificaciones base. Como sensibilidad separada, agregarla a M1 eleva el AUC de prueba de 0,719 a 0,881. Su relación con la transacción exige verificar construcción y disponibilidad temporal antes de atribuirle utilidad para anticipar compras.

Se propone M1 como referencia analítica. Su uso comercial requiere definir costos de errores, verificar la disponibilidad de las variables y validar con datos nuevos. La no linealidad, la incertidumbre de la categoría Otro, los faltantes MCAR artificiales y la imputación determinista limitan las conclusiones.

| Evidencia de S3 | Ubicación |
|---|---|
| Resultados integrados | [resultados-validados-s3.json](docs/evidencias/sumativa-3/resultados-validados-s3.json) |
| Registro de ejecución e integridad | [ejecucion-s3.json](docs/evidencias/sumativa-3/ejecucion-s3.json) |
| Resultados de imputación | [resultados-imputacion-s3.json](docs/evidencias/sumativa-3/resultados-imputacion-s3.json) |
| Asociaciones con compra | [logistica-asociaciones-Revenue.csv](docs/evidencias/sumativa-3/logistica-asociaciones-Revenue.csv) |
| Comparación de modelos | [logistica-metricas.csv](docs/evidencias/sumativa-3/logistica-metricas.csv) |
| Coeficientes e intervalos | [logistica-coeficientes.csv](docs/evidencias/sumativa-3/logistica-coeficientes.csv) |
| Intervalos bootstrap | [bootstrap-coeficientes.csv](docs/evidencias/sumativa-3/bootstrap-coeficientes.csv) |
| Impacto de imputación | [impacto-imputacion-metricas.csv](docs/evidencias/sumativa-3/impacto-imputacion-metricas.csv) |
| Comparación de pesos | [logistica-impacto-pesos.csv](docs/evidencias/sumativa-3/logistica-impacto-pesos.csv) |
| Sensibilidad con PageValues | [logistica-sensibilidad-pagevalues.csv](docs/evidencias/sumativa-3/logistica-sensibilidad-pagevalues.csv) |

S3 registra **27 CSV, ocho figuras PNG y cuatro JSON**. El notebook genera los cálculos, tablas, gráficos y huellas de integridad; el informe Word es un documento separado que integra S1, S2 y S3.

## Entorno y trazabilidad

El entorno documentado corresponde a Windows, Python 3.13.17 y el kernel `.venv` del proyecto. La última ejecución de S3 registra NumPy 2.5.5, pandas 3.1.2, SciPy 1.18.1, statsmodels 0.15.0, scikit-learn 1.8.0 y Matplotlib 3.11.2.

Los registros de ejecución contienen las versiones efectivas, las semillas y las huellas SHA-256 de insumos y resultados. Los notebooks conservan las salidas de tablas y gráficos. Los datos compartidos y las evidencias de etapas anteriores se verifican sin reescribirse.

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
