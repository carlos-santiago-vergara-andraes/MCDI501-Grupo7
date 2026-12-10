# Resultados validados de S2 para continuar a S3

El análisis utiliza los datos y resultados de S1 del commit 42600f0. Se ejecutan tres parámetros, una permutación, tres correlaciones y un modelo Monte Carlo, con 10.000 repeticiones por procedimiento/escenario.

| Hallazgo | Evidencia | Interpretación |
|---|---|---|
| Proporción de compra: 15,47% | BCa 95% [14.84%; 16.14%] | IC cercano al clásico; persiste el desbalance |
| Duración media: 1.192,92 s | BCa 95% [1159.26; 1230.33] s | Concordancia observada entre métodos |
| Diferencia de duración: 787,97 s | BCa 95% [679.73; 907.06] s | Dirección positiva bajo el remuestreo |
| Diferencia de duraciones: prueba bilateral | T de Welch = 13,630; 0 excedencias absolutas; p corregido 0,000100 | Coincide con Welch en rechazar la diferencia nula; no p = 0 |
| Compras en 12.330 sesiones | Media simulada 1907.23; intervalo de simulación [1829; 1985] | Conteos condicionados a p fija, no IC de p |
| Valores extremos | 18 con compra y 94 sin compra, identificados en CSV | Revisables para S3, sin declararlos errores |
| Limitación p99 | Diferencia 802,22 s frente a 787,97 s | Conserva dirección; cambia el estimando |
| Sensibilidad de p | Se varía únicamente la tasa ±10% relativo | Escenarios hipotéticos, sin efecto causal demostrado |
| Dataset sintético parcial | Medias, dispersión, cuantiles, ceros y tasas comparados | Fidelidad parcial, sin añadir evidencia real |

## Correlaciones

| Par | n | Pearson | IC bootstrap 95% |
|---|---:|---:|---|
| BounceRates / ExitRates | 11097 | 0.913 | [0.907; 0.920] |
| ProductRelated_Duration / ExitRates | 11097 | -0.250 | [-0.274; -0.226] |
| ProductRelated_Duration / BounceRates | 9974 | -0.184 | [-0.203; -0.165] |

Los tres signos se conservan en sus IC individuales. No se atribuye causalidad ni se confunde estabilidad con magnitud.

## Recomendaciones para S3

1. Separar entrenamiento y evaluación antes de ajustar imputaciones o transformaciones.
2. Conservar los valores ocultos solo como referencia de evaluación, no como entrada al ajuste.
3. Excluir PageValues del modelo base de S3 hasta verificar su disponibilidad antes del resultado de compra.
4. Conservar la revisión de colas, ceros y redundancia rebote–salida.
5. No tratar sintéticos como clientes reales ni usarlos para inflar evidencia o evaluar sobre el mismo origen artificial.

Bootstrap y Monte Carlo dependen de independencia y comparabilidad asumidas. La convergencia numérica no prueba representatividad. El JSON conserva cifras completas, observaciones a revisar y límites del análisis.

La permutación utiliza la diferencia de medias estandarizada por su error de Welch, recalculado en cada reparto. Con varianzas y distribuciones distintas se justifica como aproximación en muestras grandes; la exactitud finita exige intercambiabilidad.
