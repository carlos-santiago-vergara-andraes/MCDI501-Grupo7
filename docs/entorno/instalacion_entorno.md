# Configuración y uso del entorno de desarrollo

## Entorno registrado

MCDI501, Grupo 7. F1 y S1 se ejecutan en la carpeta `C:\Users\devco\Documents\Magister\MCDI501-Grupo7` con un entorno virtual local.

| Componente | Versión o ruta | Procedencia |
|---|---|---|
| Windows | Windows 11, `Windows-11-10.0.26300-SP0` | Salidas de ambos notebooks |
| Python | 3.13.17, 64 bits | Versión en ambos notebooks; arquitectura en registro de configuración |
| Intérprete | `.venv\Scripts\python.exe` del proyecto | `sys.executable` en ambos notebooks |
| pip | 26.2.2 | Registro de configuración |
| Git | 2.34.1.windows.1 | Registro de configuración |
| VS Code | 1.148.0, x64 | Registro de configuración |

## Dependencias

| Paquete | Versión fijada | Uso |
|---|---|---|
| ipykernel | 7.4.0 | Kernel Python |
| JupyterLab | 4.6.6 | Interfaz Jupyter instalada |
| NumPy | 2.5.5 | Operaciones numéricas |
| pandas | 3.1.2 | Lectura y análisis tabular |
| SciPy | 1.18.1 | Intervalos y pruebas estadísticas |
| Matplotlib | 3.11.2 | Gráficos |
| seaborn | 0.13.2 | Biblioteca de visualización incluida en el entorno |

Las cuatro versiones de análisis se muestran en la primera celda de F1 y S1. Las siete versiones directas se conservan en `requirements.txt` y coinciden con `requirements.lock.txt`, que contiene 101 paquetes. La disponibilidad de seaborn en el entorno no implica que los notebooks actuales la importen.

## Instalación en una carpeta del proyecto

Desde PowerShell, con Python 3.13.17 instalado:

```powershell
Set-Location "C:\Users\devco\Documents\Magister\MCDI501-Grupo7"
```

Si se necesita crear el entorno por primera vez:

```powershell
py -3.13 -m venv .venv
```

Comprobar el intérprete e instalar el inventario:

```powershell
& .\.venv\Scripts\python.exe -c "import sys; print(sys.executable); print(sys.version); assert sys.version_info[:3] == (3, 13, 17)"
& .\.venv\Scripts\python.exe -m pip install -r requirements.lock.txt
& .\.venv\Scripts\python.exe -m pip check
```

La salida de compatibilidad conservada en el registro de configuración es `No broken requirements found.`. `pip check` comprueba requisitos declarados; la ejecución de las celdas verifica el funcionamiento del análisis.

## Activación y kernel de VS Code

La ruta explícita del intérprete permite ejecutar comandos sin activar la terminal. Para activarla:

```powershell
.\.venv\Scripts\Activate.ps1
```

Cuando la sesión de PowerShell requiere habilitar la ejecución del script de activación, el ajuste utilizado se limita al proceso:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
```

1. Abrir la carpeta completa del proyecto en VS Code.
2. Habilitar las extensiones Python y Jupyter de Microsoft.
3. Seleccionar `.venv\Scripts\python.exe` en **Python: Select Interpreter**.
4. Abrir F1 o S1 y seleccionar el mismo entorno en **Select Kernel**.
5. Reiniciar el kernel, ejecutar **Run All** y guardar las salidas.

La ruta de `sys.executable` dentro del notebook identifica el kernel efectivo. La activación de una terminal no sustituye esta selección.

## Insumos y exportaciones

Ambas evaluaciones necesitan el CSV original, la copia MCAR y el respaldo de valores ocultados. Su preparación se documenta en [fuente_dataset.md](../datos/fuente_dataset.md). F1 ejecuta 13 celdas y S1, 20; los resultados se conservan en las carpetas de cada evaluación.

Las guías [ejecucion_f1.md](ejecucion_f1.md) y [ejecucion_s1.md](ejecucion_s1.md) describen las secuencias e inventarios. Los registros de ejecución guardan las versiones y huellas calculadas en ese entorno.

## Inventario de paquetes

El inventario se obtiene desde el entorno del proyecto:

```powershell
& .\.venv\Scripts\python.exe -m pip freeze |
    Set-Content -LiteralPath requirements.lock.txt -Encoding UTF8
```

Este archivo registra paquetes; la versión de Python y las herramientas se mantienen en `entorno_desarrollo.json`. El inventario corresponde a Windows e incluye paquetes propios de esa plataforma. `.venv` se excluye mediante `.gitignore`.

## Referencias técnicas

- [Python: entornos virtuales con venv](https://docs.python.org/3.13/library/venv.html).
- [VS Code: notebooks Jupyter](https://code.visualstudio.com/docs/datascience/jupyter-notebooks).
- [pip check](https://pip.pypa.io/en/stable/cli/pip_check/).
- [pip freeze](https://pip.pypa.io/en/stable/cli/pip_freeze/).
