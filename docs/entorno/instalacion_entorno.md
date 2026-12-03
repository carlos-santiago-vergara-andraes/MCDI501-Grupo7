# Configuración del entorno de desarrollo — MCDI501

## 1. Propósito y alcance

Documentar el entorno de Windows utilizado para desarrollar y ejecutar la Formativa 1 de Estadística computacional para la toma de decisiones (MCDI501), con PowerShell, Visual Studio Code, Python y notebooks Jupyter.

El proyecto corresponde a Carlos Vergara Andraes, Grupo 7. Las versiones y comprobaciones se sustentan en las salidas de PowerShell, el notebook ejecutado y los archivos del proyecto `MCDI501-Grupo7`.

## 2. Configuración registrada

| Componente | Valor registrado |
|---|---|
| Sistema operativo | Windows 11 (`Windows-11-10.0.26300-SP0`) |
| Carpeta del proyecto | `C:\Users\devco\Documents\Magister\MCDI501-Grupo7` |
| Python | 3.13.17, 64 bits |
| Entorno virtual | `.venv` |
| Intérprete | `C:\Users\devco\Documents\Magister\MCDI501-Grupo7\.venv\Scripts\python.exe` |
| pip | 26.2.2 |
| Git | 2.34.1.windows.1 |
| VS Code | 1.148.0, x64 |
| Compilación de VS Code | `661626d0e72f97806550790a98fb87116c9db825` |
| Notebook | `03-evaluaciones/formativa-1-eda-inferencia/01-exploracion-inicial.ipynb` |

Las versiones de Windows, Git y VS Code proceden del registro de consola. Python, el intérprete y las siete versiones de bibliotecas también se encuentran registrados en la primera celda ejecutada del notebook.

## 3. Organización del proyecto

El material docente de referencia procede de https://github.com/jpmaidana/MCDI501-202683, commit `6f05fbc75c99e8aeac42689245731a6d3bea7b22`. Este identificador corresponde a la fuente docente, no a un commit del proyecto del Grupo 7.

`MCDI501-Grupo7` se preparó en una carpeta independiente con el notebook de la Formativa 1, el dataset utilizado, las dependencias y la documentación asociada. Su repositorio Git se inicializó de forma independiente. La procedencia del dataset y del material de referencia se documenta en [fuente_dataset.md](../datos/fuente_dataset.md).

El entorno virtual se encuentra dentro de esta carpeta y está excluido del control de versiones mediante `.gitignore`.

## 4. Entorno virtual y uso de PowerShell

El análisis utiliza una `.venv` local con Python 3.13.17. Se invoca su ejecutable explícitamente para identificar el entorno sobre el que se instalan y comprueban las dependencias:

```powershell
Set-Location "C:\Users\devco\Documents\Magister\MCDI501-Grupo7"

& .\.venv\Scripts\python.exe --version
& .\.venv\Scripts\python.exe -c "import sys; print(sys.executable)"
```

Las salidas registradas confirman Python 3.13.17 y el intérprete `MCDI501-Grupo7\.venv\Scripts\python.exe`.

La activación de la terminal es opcional al utilizar la ruta explícita del ejecutable:

```powershell
.\.venv\Scripts\Activate.ps1
```

En la preparación del proyecto, la política de ejecución de PowerShell se ajustó únicamente para la sesión cuando fue necesario ejecutar el script de activación:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
```

La activación de PowerShell y la selección del kernel en VS Code son operaciones distintas. La salida de `sys.executable` dentro del notebook determina el intérprete que ejecuta el análisis.

## 5. Dependencias e instalación

El archivo [requirements.txt](../../requirements.txt) contiene las siete dependencias directas con versiones fijadas:

| Paquete | Versión | Uso en el entorno |
|---|---|---|
| ipykernel | 7.4.0 | Kernel Python para ejecutar las celdas |
| JupyterLab | 4.6.6 | Interfaz Jupyter instalada; su versión se registra en el notebook |
| NumPy | 2.5.5 | Operaciones numéricas |
| pandas | 3.1.2 | Lectura, preparación y análisis tabular |
| SciPy | 1.18.1 | Intervalos de confianza y pruebas estadísticas |
| Matplotlib | 3.11.2 | Gráficos |
| seaborn | 0.13.2 | Mapas de correlación |

La instalación y la comprobación se realizan desde la raíz del proyecto:

```powershell
& .\.venv\Scripts\python.exe -m pip install -r requirements.txt

if ($LASTEXITCODE -ne 0) {
    throw "Falló la instalación de dependencias."
}

& .\.venv\Scripts\python.exe -m pip check
```

El resultado registrado de `pip check` fue:

```text
No broken requirements found.
```

`pip check` comprueba la compatibilidad declarada entre los paquetes instalados. No demuestra por sí solo que estén instaladas todas las bibliotecas requeridas por el análisis. La verificación funcional se completa con las importaciones y la ejecución de las 15 celdas del notebook.

Puede comprobarse por separado la disponibilidad de las bibliotecas de análisis:

```powershell
& .\.venv\Scripts\python.exe -c "import sys, pandas, numpy, scipy, matplotlib, seaborn; print(sys.executable); print('Importaciones correctas')"
```

## 6. Configuración de VS Code y ejecución

1. Abrir la carpeta completa `MCDI501-Grupo7` en VS Code.
2. Habilitar las extensiones **Python** y **Jupyter** de Microsoft.
3. En **Python: Select Interpreter**, seleccionar `.venv\Scripts\python.exe` de este proyecto.
4. Abrir `03-evaluaciones/formativa-1-eda-inferencia/01-exploracion-inicial.ipynb`.
5. En **Select Kernel > Python Environments**, seleccionar el mismo entorno de `MCDI501-Grupo7`.
6. Reiniciar el kernel, ejecutar **Run All** y guardar el notebook con sus salidas.

La ejecución registrada contiene 15 celdas de código con contadores consecutivos 1–15 y sin errores. La primera celda confirma el intérprete del proyecto y las versiones de las bibliotecas. Las versiones específicas de las extensiones de VS Code no están registradas.

La secuencia de las celdas, el tratamiento de los datos y las exportaciones se detallan en [ejecucion_f1.md](ejecucion_f1.md).

## 7. Inventario y reconstrucción

El archivo [requirements.lock.txt](../../requirements.lock.txt) está generado y contiene 101 paquetes con versiones fijadas. Las siete dependencias directas coinciden con `requirements.txt`.

El inventario se obtiene del entorno validado mediante:

```powershell
& .\.venv\Scripts\python.exe -m pip freeze |
    Set-Content -LiteralPath requirements.lock.txt -Encoding UTF8
```

Este archivo registra las versiones de los paquetes instalados; las versiones de Python y de las herramientas se documentan por separado. La carpeta `.venv` se reconstruye en la ubicación de destino y no se copia entre proyectos.

### Reconstrucción en otra instalación de Windows

El siguiente procedimiento requiere los archivos del proyecto y Python 3.13.17 instalado. Si se dispone del lanzador `py` con esa versión de Python, desde la raíz de una copia nueva del proyecto puede crearse el entorno e instalarse el inventario:

```powershell
py -3.13 -m venv .venv

if ($LASTEXITCODE -ne 0) {
    throw "No se pudo crear el entorno virtual."
}

& .\.venv\Scripts\python.exe -c "import sys; print(sys.executable); print(sys.version); assert sys.version_info[:3] == (3, 13, 17)"

if ($LASTEXITCODE -ne 0) {
    throw "La versión de Python no coincide con la registrada."
}

& .\.venv\Scripts\python.exe -m pip install -r requirements.lock.txt

if ($LASTEXITCODE -ne 0) {
    throw "Falló la instalación del inventario."
}

& .\.venv\Scripts\python.exe -m pip check
```

La comprobación final de una reconstrucción incluye seleccionar ese kernel en VS Code y ejecutar el notebook completo. El procedimiento anterior describe cómo reproducir el entorno; una reproducción independiente desde un clon limpio no está documentada.

El inventario contiene paquetes específicos de Windows, como `pywinpty`. No se ha comprobado su instalación íntegra en Linux.

## 8. Estado de las comprobaciones

| Comprobación | Estado y evidencia |
|---|---|
| Python y sistema operativo | Versiones registradas en las salidas de consola |
| Intérprete de la terminal | Verificado: `.venv\Scripts\python.exe` de `MCDI501-Grupo7`, Python 3.13.17 |
| Versiones de Git y VS Code | Registradas en la salida de consola |
| Kernel efectivo de VS Code | Verificado mediante `sys.executable` en la primera celda |
| Versiones de las siete dependencias directas | Registradas en el notebook y coincidentes con `requirements.txt` |
| Importaciones de bibliotecas de análisis y procedimientos estadísticos | Completados sin errores en el notebook |
| Compatibilidad declarada de dependencias | `pip check` satisfactorio: `No broken requirements found.` |
| Ejecución completa del notebook | Verificada: 15 celdas de código, contadores 1–15, sin errores guardados |
| Inventario `requirements.lock.txt` | Generado: 101 paquetes; dependencias directas coincidentes |
| Versiones de las extensiones de VS Code | No registradas |
| Reproducción independiente desde un clon limpio | No documentada |

## Referencias técnicas

- [Python 3.13: entornos virtuales con venv](https://docs.python.org/3.13/library/venv.html).
- [VS Code: Jupyter Notebooks](https://code.visualstudio.com/docs/datascience/jupyter-notebooks).
- [pip check: comprobación de dependencias](https://pip.pypa.io/en/stable/cli/pip_check/).
- [pip freeze: inventario de paquetes instalados](https://pip.pypa.io/en/stable/cli/pip_freeze/).
