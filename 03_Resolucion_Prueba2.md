# Resolución Prueba 2: Help Desk Fonasa (100 pts)

Este problema es **casi igual** al ejemplo "Flujo de servicio Help Desk" de las diapositivas de Flujo de Caja (el del retail, con 1000 UF, 110% y préstamo al 3,5%). Resolví la prueba copiando la estructura de ese ejemplo. Los montos van en **miles de $ (M$)**. Los cálculos están en `calculos/resolver_pruebas.py`.

## Supuestos (lo que hay que interpretar)
| Tema | Decisión | Por qué |
|---|---|---|
| "Ingresos" | El **costo alternativo de externalizar** se trata como ingreso (es el ahorro si se hace internamente). | Lo dice el enunciado y lo hace el ejemplo del profe. |
| "+120% adicional" | Desde el año 2 el ingreso es × 2,2, constante hasta el año 5. | 120% adicional = 100% + 120%. |
| N° de estaciones | **9 = 8 puestos de agentes + 1 de supervisor.** 40 agentes / 5 agentes por puesto (24x7) = 8 puestos. Los supervisores también trabajan en turnos 24x7, así que 5/5 = 1 puesto. | El ejemplo del profe dice "40 agentes en **8 puestos** operando simultáneamente". Su tabla (12.150 neto) calza exacto con 9 estaciones. ⚠️ Si tu pauta usó otra cantidad, abajo está la sensibilidad. |
| IVA | Solo en los activos fijos. Se paga en el año 0 y se recupera en el año 1. | Lo dice el enunciado; año 1 = crédito fiscal, igual que en los ejemplos. |
| Préstamo | 100% de la inversión **bruta** (con IVA). El capital de trabajo va con recursos propios. | En el ejemplo, préstamo = 58.493 ≈ bruto 58.489. |
| "4 años con un período de gracia" | Año 1 de gracia (el interés se capitaliza) + 3 cuotas (años 2 a 4). | Criterio del profe. |
| Interés de la gracia | Aparece como gasto en el estado de resultados del año 1, con amortización 0. | Así está en el ejemplo Help Desk. |
| Arriendo $10.000.000/mes | Es un costo relevante: se paga solo si se hace internamente. | El ejemplo lo incluye. |
| Capital de trabajo | 100% de la inversión **neta**. Se recupera en el año 5. | Lo dice el enunciado. |

---

## 1. Inversiones, depreciación y G/P (horizonte de 5 años)
| Activo | Cálculo | Neto | IVA | Bruto | Vida | VR | Dep. anual | VL año 5 | G/P |
|---|---|---|---|---|---|---|---|---|---|
| Estaciones de trabajo | 9 × 1.437 US$ × 990 / 1000 | 12.804 | 2.433 | 15.237 | 5 | 20% = 2.561 | (12.804 − 2.561)/5 = **2.049** | 2.561 | 0 |
| Habilitación | 37.000 neto | 37.000 | 7.030 | 44.030 | 10 | 5% = 1.850 | (37.000 − 1.850)/10 = **3.515** | 37.000 − 5 × 3.515 = 19.425 | **−17.575** |
| **Total** | | **49.804** | **9.463** | **59.267** | | **4.411** | **5.564** | 21.986 | **−17.575** |

Capital de trabajo = 100% × 49.804 = **M$49.804** (recursos propios).

## 2. Préstamo: M$59.267 al 4% anual, 4 años, 1 período de gracia
- Gracia: 59.267 × 0,04 = 2.371, que se capitaliza. Saldo = 61.638.
- Cuota = 61.638 × [0,04 × 1,04³] / [1,04³ − 1] = **M$22.211**

| Año | Saldo | Interés | Amortización | Cuota |
|---|---|---|---|---|
| 0 | 59.267 | | | |
| 1 | 61.638 | 2.371 | 0 | 0 |
| 2 | 41.892 | 2.466 | 19.746 | 22.211 |
| 3 | 21.357 | 1.676 | 20.535 | 22.211 |
| 4 | 0 | 854 | 21.357 | 22.211 |
| **Total** | | **7.366** | **61.638** | **66.633** |

## 3. Ingresos y costos anuales
| Ítem | Cálculo | Año 1 | Años 2 a 5 |
|---|---|---|---|
| Ingresos (costo alternativo) | 900 UF × 42.000 × 12 | **453.600** | × 2,2 = **997.920** |
| Agentes | 40 × 1.000.000 × 12 | 480.000 | 480.000 |
| Supervisores | 5 × 2.218.000 × 12 | 133.080 | 133.080 |
| Arriendo | 10.000.000 × 12 | 120.000 | 120.000 |
| Costos fijos | 250 UF × 42.000 × 12 | 126.000 | 126.000 |
| **Total costos** | | **859.080** | **859.080** |

## 4. Flujo de caja (M$)
| Concepto | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| Ingresos | | 453.600 | 997.920 | 997.920 | 997.920 | 997.920 |
| Costos (agentes, supervisores, arriendo, fijos) | | −859.080 | −859.080 | −859.080 | −859.080 | −859.080 |
| Intereses | | −2.371 | −2.466 | −1.676 | −854 | 0 |
| Depreciación | | −5.564 | −5.564 | −5.564 | −5.564 | −5.564 |
| Pérdida de ejercicios anteriores | | 0 | −413.415 | −282.605 | −151.005 | −18.583 |
| Ganancia/Pérdida de capital | | | | | | −17.575 |
| **Utilidad antes de impuesto** | | **−413.415** | **−282.605** | **−151.005** | **−18.583** | **97.118** |
| Impuesto (27%) | | 0 | 0 | 0 | 0 | −26.222 |
| **Utilidad después de impuesto** | | −413.415 | −282.605 | −151.005 | −18.583 | 70.896 |
| + Depreciación | | 5.564 | 5.564 | 5.564 | 5.564 | 5.564 |
| + Pérdida de ejercicios anteriores | | 0 | 413.415 | 282.605 | 151.005 | 18.583 |
| + Pérdida de capital | | | | | | 17.575 |
| **Flujo de caja operacional** | 0 | **−407.851** | **136.374** | **137.164** | **137.986** | **112.618** |
| Préstamo | 59.267 | | | | | |
| Amortizaciones | | 0 | −19.746 | −20.535 | −21.357 | 0 |
| Inversiones (netas) | −49.804 | | | | | |
| IVA de las inversiones | −9.463 | | | | | |
| Recuperación del IVA | | 9.463 | | | | |
| Capital de trabajo | −49.804 | | | | | |
| Recuperación de valores residuales | | | | | | 4.411 |
| Recuperación del capital de trabajo | | | | | | 49.804 |
| **Flujo de caja de capitales** | **−49.804** | **9.463** | **−19.746** | **−20.535** | **−21.357** | **54.215** |
| **FLUJO DE CAJA NETO** | **−49.804** | **−398.388** | **116.628** | **116.629** | **116.629** | **166.833** |
| FCN acumulado | −49.804 | −448.192 | −331.564 | −214.935 | −98.306 | 68.527 |

## 5. Indicadores
- **VAN (11,2%) = −M$54.534**
- **TIR = 5,36%**, menor que la tasa de descuento de 11,2%.
- **PRC** = 4 + |−98.306| / 166.833 = **4,59 años**, es decir, **4 años, 7 meses y 2 días** (recupera apenas al final del horizonte).

## 6. Recomendación: **EXTERNALIZAR el Help Desk**
1. El **VAN es negativo** (−M$54.534): hacerlo internamente destruye valor frente a la alternativa de contratar a la empresa externa.
2. La **TIR (5,36%) es menor que el costo de oportunidad (11,2%)**: el proyecto interno no alcanza la rentabilidad exigida.
3. El **PRC es de 4,59 años** en un horizonte de 5: la inversión se recupera recién en el último año, con mucho riesgo.
4. La causa principal es el **año 1**. El servicio externo cuesta solo 453.600 y la operación interna cuesta 859.080 al año, lo que genera una pérdida de 413.415 que no se recupera con los flujos de los años 2 a 5.
5. Lo único que podría cambiar la decisión, en términos cualitativos, sería el control del servicio, la confidencialidad de los datos de los usuarios de Fonasa o la calidad de la atención. Sin embargo, el criterio económico indica **externalizar**.

### Sensibilidad según la cantidad de estaciones (la decisión no cambia)
| Estaciones | VAN (11,2%) | TIR | PRC |
|---|---|---|---|
| 9 (8 agentes + 1 supervisor) ← mi supuesto | −54.534 | 5,36% | 4,59 |
| 10 (5 agentes + 5 supervisores) | −55.945 | 5,25% | 4,60 |
| 13 (8 agentes + 5 supervisores) | −60.179 | 4,91% | 4,63 |

> **Lo que el profe más premia aquí:** identificar bien los ingresos (el costo alternativo), separar el flujo operacional del de capitales, el tratamiento de la gracia, la pérdida de ejercicios anteriores, la recuperación del IVA y del capital de trabajo, y **justificar la decisión con VAN, TIR y PRC**.
