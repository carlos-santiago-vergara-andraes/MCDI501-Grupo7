# Dataset sintético parcial de S2

`online-shoppers-parcial-lognormal.csv` contiene 12.330 registros artificiales con un identificador y tres variables analíticas: `VisitorType`, `Revenue` y `ProductRelated_Duration`.

El tipo se genera con frecuencias de S1, Revenue según la tasa de cada tipo y la duración según Revenue, con masa en cero y tiempos positivos lognormales. La calibración por momentos no garantiza reproducir toda la distribución ni otras dependencias. La comparación incluye medias, desviación, medianas, p99, ceros y tasas por tipo.

Este archivo no sustituye los datos reales, no completa la copia MCAR y no reproduce las 18 columnas originales. La semilla se encuentra en el notebook y en `ejecucion-s2.json`.
