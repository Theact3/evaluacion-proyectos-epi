# Resolución Prueba Recuperativa 2026-I: empresa de servicios de TI (100 pts)

Proyecto de una empresa de servicios TI evaluado a **6 años**, en **miles de pesos (M$)**, redondeando al entero. Arrienda oficinas en Santiago los años 1 y 2 y compra oficinas en Quilicura en el año 2. Los cálculos están en `calculos/resolver_recuperativa.py`.

## Datos del enunciado
| Dato | Valor |
|---|---|
| UF año 0 / inflación anual | $40.000 / 4,2% |
| Dólar (constante todo el horizonte) | $920 |
| Arriendo oficinas (años 1 y 2, sin IVA) | 25.000 M$/año |
| Costo de oportunidad del inversionista | 13% real anual |
| Impuesto a las utilidades / IVA | 22% / 19% |
| Préstamo | 250.000 M$, 4 cuotas iguales, 1 año de gracia, 12% real anual |

| Concepto | Moneda | % anticipado | Año 1 | Año 2 | Año 3 | Año 4 | Año 5 | Año 6 |
|---|---|---|---|---|---|---|---|---|
| Ingresos | UF | 0% | 5.000 | 7.000 | 9.000 | 11.000 | 13.000 | 15.000 |
| Personal | M$ | 10% | 35.000 | 60.000 | 85.000 | 95.000 | 95.000 | 120.000 |
| Licencias de uso | US$ | 18% | 41.000 | 120.000 | 210.000 | 250.000 | 260.000 | 260.000 |

| Inversión (neta, sin IVA) | Vida útil | Año 0 | Año 1 | Año 2 | Valor residual |
|---|---|---|---|---|---|
| Oficinas | 20 | | | 180.000 | 100.000 |
| Equipamiento | 5 | 25.000 | 20.000 | | 0 |
| Vehículos | 6 | 15.000 | 15.000 | 15.000 | 15.000 |

## Supuestos (lo que hay que interpretar)
| Tema | Decisión | Por qué |
|---|---|---|
| Valor de la UF | **UF_t = 40.000 × 1,042ᵗ** (año 1 = 41.680, año 6 = 51.199,57) | Criterio del profe: la UF se actualiza con la inflación. |
| Dólar | Fijo en $920 todos los años | Lo dice el enunciado. |
| Licencias | US$ × 920 / 1.000 → M$ (41.000 US$ = 37.720 M$) | Los montos de la tabla están en dólares. |
| Oficinas propias | Se compran en el año 2 y se deprecian desde el año 3 (4 años de uso) | La depreciación parte el año siguiente a la compra. |
| VR de vehículos | Los 15.000 son el VR **total** de la flota, repartido en 5.000 por cada lote | La tabla da un solo VR para la fila. |
| Equipamiento del año 0 | Vida útil 5 → se deprecia en los años 1 a 5 y queda con VL = VR = 0. No se repone. | El enunciado no menciona una reposición. |
| IVA | Inversiones: el IVA se paga el año de compra y se recupera **el año siguiente** como crédito fiscal. Ingresos y costos: el IVA débito y el crédito se compensan en el mismo año y no cambian la utilidad (son neutros). | Criterio del profe. Arriendo sin IVA. |
| Capital de trabajo | Son los **pagos anticipados**: 10% del personal y 18% de las licencias de cada año, pagados a comienzo de ese año (es decir, al final del año anterior). Se invierte el incremento y se recupera todo en el año 6. | Es lo que pide el enunciado ("calcular el capital de trabajo necesario"). |
| Préstamo | Se recibe completo en el año 0. Año 1 de gracia (el interés se capitaliza) + **4 cuotas iguales** en los años 2 a 5. | Criterio del profe para la gracia. El interés de la gracia va como gasto en el año 1, con amortización 0. |
| Tasa de descuento | 13% sobre los flujos | Dato del enunciado. Abajo está la sensibilidad con Fisher. |

---

## 1. Ingresos y costos (M$)
| Ítem | Cálculo | Año 1 | Año 2 | Año 3 | Año 4 | Año 5 | Año 6 |
|---|---|---|---|---|---|---|---|
| Valor UF ($) | 40.000 × 1,042ᵗ | 41.680,00 | 43.430,56 | 45.254,64 | 47.155,34 | 49.135,86 | 51.199,57 |
| **Ingresos** | UF × valor UF / 1.000 | **208.400** | **304.014** | **407.292** | **518.709** | **638.766** | **767.994** |
| Personal | dato | 35.000 | 60.000 | 85.000 | 95.000 | 95.000 | 120.000 |
| Licencias | US$ × 920 / 1.000 | 37.720 | 110.400 | 193.200 | 230.000 | 239.200 | 239.200 |
| Arriendo | dato | 25.000 | 25.000 | 0 | 0 | 0 | 0 |

## 2. Inversiones, depreciación y G/P
Depreciación anual = (inversión neta − VR) / vida útil

| Activo (año de compra) | Neto | IVA 19% | Bruto | Dep. anual | Años de uso | VL año 6 | VR |
|---|---|---|---|---|---|---|---|
| Oficinas (2) | 180.000 | 34.200 | 214.200 | (180.000 − 100.000)/20 = **4.000** | 4 (años 3 a 6) | 164.000 | 100.000 |
| Equipamiento (0) | 25.000 | 4.750 | 29.750 | 25.000/5 = **5.000** | 5 (años 1 a 5) | 0 | 0 |
| Equipamiento (1) | 20.000 | 3.800 | 23.800 | 20.000/5 = **4.000** | 5 (años 2 a 6) | 0 | 0 |
| Vehículos (0) | 15.000 | 2.850 | 17.850 | (15.000 − 5.000)/6 = **1.667** | 6 | 5.000 | 5.000 |
| Vehículos (1) | 15.000 | 2.850 | 17.850 | **1.667** | 5 | 6.667 | 5.000 |
| Vehículos (2) | 15.000 | 2.850 | 17.850 | **1.667** | 4 | 8.333 | 5.000 |
| **Total** | **270.000** | **51.300** | **321.300** | | | **184.000** | **115.000** |

- **Pérdida de capital = VR − VL = 115.000 − 184.000 = −69.000** (va en el año 6).
- Depreciación por año: 6.667 · 12.333 · 18.000 · 18.000 · 18.000 · 13.000.
- Inversión neta por año: año 0 = 40.000, año 1 = 35.000, año 2 = 195.000. IVA: 7.600, 6.650 y 37.050.

## 3. Capital de trabajo (pagos anticipados)
| | Año 1 | Año 2 | Año 3 | Año 4 | Año 5 | Año 6 |
|---|---|---|---|---|---|---|
| 10% personal | 3.500 | 6.000 | 8.500 | 9.500 | 9.500 | 12.000 |
| 18% licencias | 6.790 | 19.872 | 34.776 | 41.400 | 43.056 | 43.056 |
| **Requerimiento** | **10.290** | **25.872** | **43.276** | **50.900** | **52.556** | **55.056** |

| Inversión en capital de trabajo | Año 0 | Año 1 | Año 2 | Año 3 | Año 4 | Año 5 | Año 6 |
|---|---|---|---|---|---|---|---|
| Incremento (se paga al comienzo del año siguiente) | −10.290 | −15.582 | −17.404 | −7.624 | −1.656 | −2.500 | |
| Recuperación | | | | | | | **+55.056** |

**Capital de trabajo necesario: 55.056 M$** en total (10.290 al inicio, más los aumentos).

## 4. Préstamo: 250.000 M$ al 12%, 1 año de gracia + 4 cuotas
- Gracia: 250.000 × 0,12 = 30.000, que se capitaliza. Saldo = 280.000.
- Cuota = 280.000 × [0,12 × 1,12⁴] / [1,12⁴ − 1] = **92.186 M$**

| Año | Saldo | Interés | Amortización | Cuota |
|---|---|---|---|---|
| 0 | 250.000 | | | |
| 1 | 280.000 | 30.000 | 0 | 0 |
| 2 | 221.414 | 33.600 | 58.586 | 92.186 |
| 3 | 155.798 | 26.570 | 65.616 | 92.186 |
| 4 | 82.309 | 18.696 | 73.490 | 92.186 |
| 5 | 0 | 9.877 | 82.308 | 92.186 |

## 5. Flujo de caja del inversionista (con préstamo, M$)
| Concepto | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|---|
| Ingresos | | 208.400 | 304.014 | 407.292 | 518.709 | 638.766 | 767.994 |
| Personal | | −35.000 | −60.000 | −85.000 | −95.000 | −95.000 | −120.000 |
| Licencias de uso | | −37.720 | −110.400 | −193.200 | −230.000 | −239.200 | −239.200 |
| Arriendo oficinas | | −25.000 | −25.000 | 0 | 0 | 0 | 0 |
| Intereses | | −30.000 | −33.600 | −26.570 | −18.696 | −9.877 | 0 |
| Depreciación | | −6.667 | −12.333 | −18.000 | −18.000 | −18.000 | −13.000 |
| Pérdida de ejercicios anteriores | | 0 | 0 | 0 | 0 | 0 | 0 |
| Pérdida de capital | | | | | | | −69.000 |
| **Utilidad antes de impuesto** | | **74.013** | **62.681** | **84.522** | **157.013** | **276.689** | **326.794** |
| Impuesto (22%) | | −16.283 | −13.790 | −18.595 | −34.543 | −60.872 | −71.895 |
| **Utilidad después de impuesto** | | 57.730 | 48.891 | 65.927 | 122.470 | 215.817 | 254.899 |
| + Depreciación | | 6.667 | 12.333 | 18.000 | 18.000 | 18.000 | 13.000 |
| + Pérdida de capital | | | | | | | 69.000 |
| **Flujo de caja operacional** | 0 | **64.397** | **61.224** | **83.927** | **140.470** | **233.817** | **336.899** |
| Préstamo | 250.000 | | | | | | |
| Amortizaciones | | 0 | −58.586 | −65.616 | −73.490 | −82.308 | |
| Inversiones (netas) | −40.000 | −35.000 | −195.000 | | | | |
| IVA de las inversiones | −7.600 | −6.650 | −37.050 | | | | |
| Recuperación del IVA | | 7.600 | 6.650 | 37.050 | | | |
| Capital de trabajo | −10.290 | −15.582 | −17.404 | −7.624 | −1.656 | −2.500 | |
| Recuperación de valores residuales | | | | | | | 115.000 |
| Recuperación del capital de trabajo | | | | | | | 55.056 |
| **Flujo de caja de capitales** | **192.110** | **−49.632** | **−301.390** | **−36.190** | **−75.146** | **−84.808** | **170.056** |
| **FLUJO DE CAJA NETO** | **192.110** | **14.765** | **−240.166** | **47.737** | **65.324** | **149.009** | **506.955** |
| FCN acumulado | 192.110 | 206.875 | −33.291 | 14.446 | 79.770 | 228.779 | 735.734 |

## 6. Indicadores
| Indicador | Con préstamo (inversionista) | Proyecto puro (sin préstamo) |
|---|---|---|
| **VAN (13%)** | **414.616 M$** | 414.440 M$ |
| **TIR** | No existe: el préstamo deja positivo el año 0 y el VAN es positivo a cualquier tasa | **66,75%** |
| **PRC** | 2 + 33.291 / 47.737 = **2,70 años** (2 años, 8 meses y 11 días) | 3,27 años (3 años, 3 meses y 6 días) |

Flujo neto del proyecto puro: −57.890 · 38.165 · −155.372 · 134.078 · 153.397 · 239.021 · 506.955.

**Cómo se calcula el PRC:** se busca el último año con flujo acumulado negativo (año 2, −33.291) y se divide ese valor por el flujo del año siguiente (47.737). Con préstamo el acumulado parte positivo, porque el préstamo llega en el año 0. Se vuelve negativo en el año 2 con la compra de las oficinas y se recupera durante el año 3.

## 7. Recomendación: **SÍ, recomendaría ejecutar el proyecto**
1. **El VAN es positivo (414.616 M$)** al 13%: después de cubrir el costo de oportunidad del inversionista, el proyecto genera 414 millones de pesos adicionales.
2. **La TIR del proyecto puro (66,75%) es muy superior al 13%** exigido. En el flujo con deuda la TIR no existe porque el VAN es positivo a cualquier tasa, lo que refuerza la conveniencia.
3. **La inversión se recupera en unos 2,7 años** con préstamo (3,3 años sin él), dentro del horizonte de 6 años.
4. **La utilidad es positiva todos los años**, así que no hay pérdidas que arrastrar. El crecimiento de los ingresos en UF (de 5.000 a 15.000 UF, además reajustadas por inflación) supera con creces el aumento de personal y licencias.
5. **Riesgos a considerar:** el año 2 es crítico (flujo neto −240.166 por la compra de las oficinas). Además, las licencias dependen del dólar: si sube de $920, los costos aumentan. La pérdida de capital de las oficinas (−64.000) muestra que se venden bajo su valor libro al final del horizonte.

### Sensibilidad: tasa real con Fisher
Si el 13% se trata como tasa **real** y se aplica a flujos **nominales**, la tasa nominal es (1,13)(1,042) − 1 = 17,746%. Con esa tasa:
- VAN con préstamo = **350.724 M$**
- VAN del proyecto puro = 320.240 M$

**La decisión no cambia:** el proyecto sigue siendo rentable.

> **Lo que el profe más premia aquí:** la UF actualizada con la inflación, la conversión del dólar, la depreciación desde el año siguiente a la compra, el IVA de las inversiones recuperado al año siguiente, el capital de trabajo a partir de los pagos anticipados, la gracia con el interés capitalizado, la pérdida de capital en el último año y **una recomendación justificada con VAN, TIR y PRC**.
