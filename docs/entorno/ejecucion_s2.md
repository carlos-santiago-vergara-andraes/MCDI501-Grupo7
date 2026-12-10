# Guía de ejecución de la Sumativa 2

1. En Windows, abrir la carpeta completa `MCDI501-Grupo7` en VS Code.
2. Conservar los datos originales, copia MCAR, respaldo y CSV de S1.
3. Abrir `03-evaluaciones/sumativa-2-validacion-simulacion-remuestreo/01-validacion-simulacion-remuestreo.ipynb`.
4. Seleccionar el kernel `.venv\Scripts\python.exe`.
5. Reiniciar, ejecutar **Run All** y guardar las salidas.
6. Comprobar que la última celda muestre **Controles completados**, 14 CSV, siete figuras y un dataset sintético. La celda de permutación debe indicar la diferencia de duración, T de Welch y el valor p bilateral.
7. Guardar el notebook y conservar `docs/evidencias/sumativa-2/ejecucion-s2.json`, generado por esa ejecución.

## Alcance

Tres parámetros de S1 con 10.000 remuestras percentil/BCa; una prueba bilateral de permutación de la diferencia de duraciones con 10.000 repeticiones; tres correlaciones pareadas; un modelo binomial de 10.000 iteraciones por escenario; un dataset sintético parcial; comparación p99 y sensibilidad de una entrada.

Se utilizan NumPy, pandas, SciPy, Matplotlib e IPython, disponible con el kernel Jupyter. El lote de 64 controla memoria y las semillas por bloque hacen repetibles los sorteos. Se utilizan 10.000 repeticiones y se evalúa la precisión de la simulación.

## Qué contiene cada celda de código

| Celda | Contenido |
|---|---|
| 1 | Importaciones, versiones, semillas y tamaños |
| 2 | Carga y verificación de datos/evidencias de S1 |
| 3 | Recuperación de tres estimaciones e IC clásicos |
| 4 | Bootstrap percentil y BCa |
| 5 | Gráfico e interpretación del bootstrap |
| 6 | Permutación bilateral de la diferencia de duraciones (T de Welch) |
| 7 | Estabilidad de tres correlaciones |
| 8 | Monte Carlo binomial |
| 9 | Convergencia y error Monte Carlo |
| 10 | Parámetros del generador sintético |
| 11 | Generación de registros sintéticos |
| 12 | Comparación de fidelidad |
| 13 | Robustez p99 e identificación de filas extremas |
| 14 | Sensibilidad de la tasa de compra |
| 15 | Síntesis y resultados validados para S3 |
| 16 | Controles y registro de ejecución |

## Archivos generados al ejecutar el notebook

- 14 CSV en `docs/evidencias/sumativa-2/`.
- Siete PNG en `docs/figuras/sumativa-2/`.
- Un archivo artificial parcial en `data/synthetic/sumativa-2/`.
- `resultados-validados-s2.json` y `ejecucion-s2.json`.

Al finalizar la ejecución completa en VS Code, guardar el notebook para conservar el texto, las tablas y las figuras de salida. El archivo `ejecucion-s2.json` registra la fecha, el sistema operativo y las versiones de Python y las librerías del entorno utilizado.

La preparación MCAR y los resultados de S1 se verifican sin modificarse. Los valores ocultados para simular datos perdidos se mantienen como faltantes y no se recuperan del respaldo para calcular las estimaciones.

## Informe técnico

El informe se entrega en Word y se mantiene por separado. El notebook regenera los cálculos, las tablas y las figuras; no genera ni actualiza automáticamente el documento Word. Antes de entregar, comprobar que los resultados del informe coincidan con los de la ejecución guardada del notebook.
