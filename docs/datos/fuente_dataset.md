# Fuente y referencia del dataset

## Identificación y procedencia

La Formativa 1 utiliza el conjunto de datos Give Me Some Credit (Credit Fusion, 2011). El archivo de trabajo es `data/raw/cs-training.csv`, obtenido de la copia distribuida en el repositorio docente de Jean Paul Maidana (2026).

| Elemento | Identificación |
|---|---|
| Nombre del dataset | Give Me Some Credit |
| Fuente original | [Kaggle: Give Me Some Credit](https://www.kaggle.com/competitions/GiveMeSomeCredit/data) |
| Material docente de referencia | [MCDI501-202683](https://github.com/jpmaidana/MCDI501-202683) |
| Commit de la fuente docente consultada | `6f05fbc75c99e8aeac42689245731a6d3bea7b22` |
| Archivo utilizado en el proyecto | `data/raw/cs-training.csv` |
| Variable objetivo | `SeriousDlqin2yrs`: indicador de morosidad grave de 90 días o más en un horizonte de dos años |
| Unidad de observación | Perfil crediticio |

El commit identifica el material docente de procedencia; no corresponde al historial Git propio de `MCDI501-Grupo7`.

## Integridad y estructura

La huella se comprobó sobre el CSV incluido en la copia del proyecto `MCDI501-Grupo7`. Las dimensiones, los faltantes y las frecuencias del objetivo coinciden con las salidas del notebook ejecutado.

| Propiedad | Valor |
|---|---|
| Tamaño del archivo | 8.120.666 bytes |
| SHA-256 | `3a487359db1e751bee0a7a163768e62af189a5d5c978166ad3598dbf18e25c0c` |
| Registros | 150.000 |
| Variables analizadas | 11: una variable objetivo y diez predictoras |
| Primera columna del CSV | Índice; excluida de las variables analizadas |
| Faltantes en `MonthlyIncome` | 29.731 (19,82 %) |
| Faltantes en `NumberOfDependents` | 3.924 (2,62 %) |
| Casos con morosidad grave: objetivo 1 | 10.026 (6,684 %) |
| Casos sin morosidad grave: objetivo 0 | 139.974 (93,316 %) |

La integridad puede contrastarse desde PowerShell, en la raíz del proyecto:

```powershell
Get-FileHash -LiteralPath .\data\raw\cs-training.csv -Algorithm SHA256
```

## Uso y tratamiento en la Formativa 1

- El CSV original se conserva sin modificaciones y se carga mediante `pd.read_csv(..., index_col=0)`.
- `SeriousDlqin2yrs` se clasifica como variable categórica nominal binaria, aunque su almacenamiento sea entero.
- El análisis distingue los faltantes de los valores cero; no se introducen ausencias artificiales ni se imputan valores.
- Se mantiene `df` como copia original en memoria y se crea `df_analisis` para el tratamiento analítico.
- En `df_analisis`, una edad no positiva y los valores 96/98 de los tres recuentos de atraso se recodifican como faltantes. Los 269 perfiles afectados por estos valores coinciden en las tres variables. Su recodificación es una decisión provisional; no se atribuye un significado confirmado a esos valores.
- Se conservan las 150.000 filas, incluidos los 609 perfiles que coinciden en las 11 variables. Esa coincidencia no demuestra que correspondan a una misma persona.

El diccionario de variables, su clasificación y las decisiones de tratamiento están documentados en el [notebook de la Formativa 1](../../03-evaluaciones/formativa-1-eda-inferencia/01-exploracion-inicial.ipynb), secciones 6 y 9.

## Referencias

Credit Fusion. (2011). *Give me some credit* [Conjunto de datos]. Kaggle. https://www.kaggle.com/competitions/GiveMeSomeCredit/data

Maidana, J. P. (2026). *MCDI501-202683* [Material docente y código]. GitHub. https://github.com/jpmaidana/MCDI501-202683
