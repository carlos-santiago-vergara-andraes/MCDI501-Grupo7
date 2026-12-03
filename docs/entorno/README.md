# Entorno de desarrollo — MCDI501

Documentación del entorno local del proyecto `MCDI501-Grupo7`, utilizado en la Formativa 1 de Estadística computacional para la toma de decisiones, Universidad Andrés Bello.

Integrante: Carlos Vergara Andraes. Grupo: 7.

## Documentación

- [Instalación, versiones y reconstrucción del entorno](instalacion_entorno.md).
- [Ejecución de la Formativa 1 en VS Code](ejecucion_f1.md).
- [Notebook de la Formativa 1](../../03-evaluaciones/formativa-1-eda-inferencia/01-exploracion-inicial.ipynb).
- [Dependencias directas](../../requirements.txt).
- [Inventario de versiones del entorno](../../requirements.lock.txt).
- [Registro estructurado del entorno](../evidencias/entorno_desarrollo.json).
- [Fuente e integridad del dataset](../datos/fuente_dataset.md).

## Estado de las comprobaciones

| Comprobación | Resultado registrado |
|---|---|
| Python | 3.13.17, 64 bits |
| Kernel del notebook | `.venv\Scripts\python.exe` de `MCDI501-Grupo7`, confirmado mediante `sys.executable` |
| Dependencias directas | Siete versiones registradas en el notebook y coincidentes con `requirements.txt` |
| Compatibilidad de dependencias | `pip check`: `No broken requirements found.` |
| Ejecución del notebook | 15 celdas de código ejecutadas en orden, sin errores guardados |
| Inventario del entorno | `requirements.lock.txt` generado, con 101 paquetes y versiones fijadas |

Las comprobaciones se sustentan en las salidas de PowerShell, el notebook ejecutado y los archivos de dependencias del proyecto. Una reproducción independiente desde un clon limpio no está documentada.
