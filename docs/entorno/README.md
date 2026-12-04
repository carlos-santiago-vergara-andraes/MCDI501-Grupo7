# Entorno de desarrollo — MCDI501

Entorno de Windows utilizado en F1 y S1 con Online Shoppers Purchasing Intention. Integrante: Carlos Vergara Andraes. Grupo: 7.

| Documento | Contenido |
|---|---|
| [instalacion_entorno.md](instalacion_entorno.md) | Configuración, dependencias y selección del kernel |
| [ejecucion_f1.md](ejecucion_f1.md) | Secuencia y exportaciones de las 13 celdas de F1 |
| [ejecucion_s1.md](ejecucion_s1.md) | Secuencia y exportaciones de las 20 celdas de S1 |
| [entorno_desarrollo.json](../evidencias/entorno_desarrollo.json) | Registro estructurado y procedencia de las verificaciones |
| [fuente_dataset.md](../datos/fuente_dataset.md) | Fuente, integridad y preparación MCAR |
| [requirements.txt](../../requirements.txt) | Siete dependencias directas |
| [requirements.lock.txt](../../requirements.lock.txt) | Inventario de 101 paquetes y versiones |

## Verificaciones registradas

| Comprobación | Evidencia |
|---|---|
| Python | 3.13.17 en ambos notebooks |
| Sistema | Windows 11, `Windows-11-10.0.26300-SP0` |
| Kernel efectivo | `.venv\Scripts\python.exe` de `MCDI501-Grupo7`, según `sys.executable` |
| Versiones verificadas en las ejecuciones | NumPy 2.5.5, pandas 3.1.2, SciPy 1.18.1 y Matplotlib 3.11.2 |
| F1 | 13 celdas consecutivas, sin errores; 17 CSV, cuatro PNG y un registro JSON |
| S1 | 20 celdas consecutivas, sin errores; 25 CSV, siete PNG y un registro JSON |
| Dependencias | Siete versiones directas coincidentes con el inventario de 101 paquetes |
| Compatibilidad declarada | Salida de PowerShell conservada: `No broken requirements found.` |

Las versiones de Git, VS Code, pip y las otras herramientas instaladas proceden del registro de configuración aportado. Las cuatro versiones de análisis, el intérprete y la ejecución se comprueban en las salidas de los notebooks actualizados.
