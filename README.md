# MCDI501 — Estadística computacional para la toma de decisiones

Universidad Andrés Bello.  
Integrante: Carlos Vergara Andraes.  
Grupo: 7.

## Formativa 1

Análisis exploratorio e inferencial del dataset **Give Me Some Credit**, con 150.000 perfiles crediticios y 11 variables. El trabajo caracteriza la calidad de los datos, describe las variables y examina la asociación entre atrasos registrados y morosidad grave para orientar decisiones bajo incertidumbre.

## Contenido

| Recurso | Ubicación |
|---|---|
| Notebook ejecutado y documentado | [01-exploracion-inicial.ipynb](03-evaluaciones/formativa-1-eda-inferencia/01-exploracion-inicial.ipynb) |
| Documentación del entorno | [docs/entorno/README.md](docs/entorno/README.md) |
| Instalación y versiones | [instalacion_entorno.md](docs/entorno/instalacion_entorno.md) |
| Procedimiento de ejecución | [ejecucion_f1.md](docs/entorno/ejecucion_f1.md) |
| Fuente e integridad del dataset | [fuente_dataset.md](docs/datos/fuente_dataset.md) |
| Dataset original | [cs-training.csv](data/raw/cs-training.csv) |
| Resultados numéricos exportados | [docs/evidencias/formativa-1/](docs/evidencias/formativa-1/) |
| Gráficos exportados | [docs/figuras/formativa-1/](docs/figuras/formativa-1/) |
| Registro del entorno | [entorno_desarrollo.json](docs/evidencias/entorno_desarrollo.json) |
| Dependencias directas | [requirements.txt](requirements.txt) |
| Inventario de versiones del entorno | [requirements.lock.txt](requirements.lock.txt) |

Ubicación del informe técnico: `03-evaluaciones/formativa-1-eda-inferencia/informe/`.

## Análisis realizado

- Identificación y clasificación estadística de las variables.
- Revisión de faltantes, perfiles repetidos, edades no positivas y valores 96/98 en los recuentos de atraso.
- Preparación de una copia analítica, conservando el CSV original y las 150.000 filas.
- Estadística descriptiva, histogramas, asimetría y curtosis de exceso.
- Correlaciones de Pearson y Spearman, con tamaños de muestra por pareja.
- Estimación de medias y proporción de morosidad con intervalos de confianza del 95 %.
- Prueba chi-cuadrado de independencia y tamaño del efecto mediante V de Cramér.

La morosidad grave corresponde al 6,684 % de los perfiles. Entre los casos con recuento analítico válido de atrasos de 30–59 días, se observa morosidad en el 4,000 % del grupo sin atrasos y en el 20,402 % del grupo con atrasos. La prueba obtiene p < 0,001 y V de Cramér = 0,241223. Estos resultados describen una asociación observada, sin establecer causalidad ni constituir un modelo predictivo validado.

## Ejecución

El entorno registrado utiliza Windows, Python 3.13.17 y VS Code con las extensiones Python y Jupyter.

1. Preparar el entorno virtual y las dependencias según la [guía de instalación](docs/entorno/instalacion_entorno.md).
2. Abrir la carpeta completa `MCDI501-Grupo7` en VS Code.
3. Abrir el notebook de la Formativa 1 y seleccionar el kernel `.venv\Scripts\python.exe` de este proyecto.
4. Reiniciar el kernel, ejecutar **Run All** y guardar las salidas.

La ejecución registrada contiene 15 celdas de código consecutivas y sin errores. El inventario `requirements.lock.txt` está generado y sus siete dependencias directas coinciden con `requirements.txt`. Una reproducción independiente desde un clon limpio no está documentada.

## Datos y resultados

El archivo `data/raw/cs-training.csv` se conserva sin modificaciones. Los tratamientos se realizan en `df_analisis`; no se imputan valores ni se eliminan filas. La recodificación de los valores 96/98 se documenta como una decisión analítica provisional.

El notebook exporta siete CSV de resultados y dos figuras PNG. El gráfico de distribución del objetivo permanece incluido en sus salidas. La carpeta `.venv` y los archivos temporales se excluyen del control de versiones mediante `.gitignore`.
