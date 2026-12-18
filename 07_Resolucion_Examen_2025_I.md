# Resolución Examen EPI 2025-I: UTEM nuevas carreras (100 pts)

Enunciado en `md/Examen_2025_I.md`. Resuelto **a mano, paso a paso**, con el método del profe. Los montos van en **pesos ($)**, redondeados al entero, porque el enunciado pide "evalúe el proyecto en pesos". Los números están verificados en `calculos/resolver_examen_2025.py`.

> El examen original se rendía en una planilla Excel en blanco. Aquí está todo desarrollado con fórmulas y cuentas, para que puedas hacerlo con calculadora o reproducirlo en Excel celda por celda.

Pauta de puntaje del profe (cada ítem debe estar 100% correcto):

| Ítem | Pts |
|---|---|
| 1. Tabla de alumnos | 10 |
| 2. Financiamiento | 10 |
| 3. Depreciación | 10 |
| 4. Ingresos | 10 |
| 5. Costos | 10 |
| 6. FC operacional | 10 |
| 7. FC de capitales | 10 |
| 8. FC neto | 10 |
| 9. VAN paso a paso | 5 |
| 10. TIR | 5 |
| 11. PRC | 5 |
| 12. Justificación | 5 |

---

## Paso 0: Datos e interpretación

| Dato | Cómo lo uso | Por qué |
|---|---|---|
| Matrícula nueva: 500 el año 1, "se incrementarán en 600" el año 2, 800 estables desde el año 3 | Nuevos: **500; 1.100; 800; 800; 800** | "Se incrementarán en 600" = 500 + 600. ⚠️ Si tu pauta usó 600 nuevos el año 2, al final está la sensibilidad. |
| Deserción 5% al final de **cada año** | La cohorte en su año k tiene N × 0,95^(k−1) alumnos | Aplica "al final de cada año", sobre los que quedan |
| 90% se titula el año 4 y el resto en el 5° | En su año 5, una cohorte tiene el **10%** de los alumnos que tenía en el año 4 | Los que se titulan dejan de pagar |
| Precio 90 UF anual, "la cual se aprecia 3,8% anual"; UF0 = $39.990 y se reajusta 3,8% anual | Ingreso_t = alumnos_t × 90 × UF_t, con **UF_t = 39.990 × 1,038ᵗ** | El 3,8% es el reajuste de la UF; se aplica una sola vez para no contarlo doble |
| Campus Ñuñoa, costo marginal cero | No hay arriendo ni inversión en infraestructura | Lo dice el enunciado |
| Equipamiento "35.000.000 millones más IVA" | **$35.000.000 neto** + IVA | Es el mismo error de tipeo de la Prueba 1 ("25.000.000 millones" = $25 millones) |
| CT 9.000 UF al inicio + 35% el año 3 | Año 0: 9.000 × UF0. Año 3: 3.150 UF × UF3. Todo se recupera el año 5 | Igual al ejemplo "Fábrica de puertas": el aumento va en la columna del año 3 |
| Crédito CORFO 1,8%, 5 cuotas, "inversión inicial considerando el CT" | Préstamo = equipamiento **bruto** + CT inicial (**100%**, no hay recursos propios) | Criterio del profe: se financia el valor bruto (con IVA) |
| Crédito banco 6%, 2 cuotas | 100% del aumento de CT, recibido el año 3 y pagado en los años 4 y 5 | Lo dice el enunciado |
| 53 empleados a $2.200.000/mes | Constante, sin reajuste | "Durante todo el periodo" |
| 18 docentes, aumentan "en la misma proporción que aumentan los alumnos" | Docentes_t = 18 × alumnos_t / alumnos_1, redondeado al entero | Proporción respecto del total de alumnos del año 1 |
| Costo fijo 0,3% de los ingresos | 0,003 × ingresos_t | |
| IVA 19% | Solo en el equipamiento: se paga el año 0 y se recupera el año 1 | La educación está exenta de IVA |
| Impuesto 15%, tasa de descuento 9%, horizonte 5 años | | |

---

## 1. Tabla de alumnos (10 pts)

Regla: cada cohorte pierde el 5% al final de cada año. En su 5° año solo queda el 10% que no se tituló.

| Cohorte (ingreso) | Año 1 | Año 2 | Año 3 | Año 4 | Año 5 |
|---|---|---|---|---|---|
| C1 (500) | 500 | 500 × 0,95 = 475 | 500 × 0,95² = 451 | 500 × 0,95³ = 429 | 10% × 428,7 = 43 |
| C2 (1.100) | | 1.100 | 1.100 × 0,95 = 1.045 | 1.100 × 0,95² = 993 | 1.100 × 0,95³ = 943 |
| C3 (800) | | | 800 | 800 × 0,95 = 760 | 800 × 0,95² = 722 |
| C4 (800) | | | | 800 | 760 |
| C5 (800) | | | | | 800 |
| **Total alumnos** | **500** | **1.575** | **2.296** | **2.982** | **3.268** |

Docentes (18 × alumnos_t / 500):

| Año | Cálculo | Docentes |
|---|---|---|
| 1 | | 18 |
| 2 | 18 × 1.575/500 = 56,7 | 57 |
| 3 | 18 × 2.296/500 = 82,7 | 83 |
| 4 | 18 × 2.982/500 = 107,4 | 107 |
| 5 | 18 × 3.268/500 = 117,6 | 118 |

## UF de cada año

UF_t = 39.990 × 1,038ᵗ

| Año | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| UF | 39.990,00 | 41.509,62 | 43.086,99 | 44.724,29 | 46.423,81 | 48.187,92 |

---

## 2. Tabla de financiamiento (10 pts)

### Crédito CORFO (inversión inicial + CT inicial)
| Concepto | $ |
|---|---|
| Equipamiento bruto (35.000.000 × 1,19) | 41.650.000 |
| CT inicial (9.000 UF × 39.990) | 359.910.000 |
| **Préstamo CORFO** | **401.560.000** |

**Cuota** = P × i(1+i)ⁿ / [(1+i)ⁿ − 1], con i = 0,018 y n = 5:
- 1,018⁵ = 1,093299
- Factor = 0,018 × 1,093299 / 0,093299 = 0,210928
- **Cuota = 401.560.000 × 0,210928 = $84.700.420**

En cada fila: interés = saldo anterior × 0,018; amortización = cuota − interés; saldo = saldo anterior − amortización.

| Año | Saldo | Interés | Amortización | Cuota |
|---|---|---|---|---|
| 0 | 401.560.000 | | | |
| 1 | 324.087.660 | 7.228.080 | 77.472.340 | 84.700.420 |
| 2 | 245.220.817 | 5.833.578 | 78.866.842 | 84.700.420 |
| 3 | 164.934.372 | 4.413.975 | 80.286.446 | 84.700.420 |
| 4 | 83.202.770 | 2.968.819 | 81.731.602 | 84.700.420 |
| 5 | 0 | 1.497.650 | 83.202.770 | 84.700.420 |
| **Total** | | **21.942.102** | **401.560.000** | **423.502.101** |

### Crédito bancario (aumento de CT el año 3)
- Monto = 35% × 9.000 = 3.150 UF × UF3 (44.724,29) = **$140.881.517**
- i = 0,06, n = 2: factor = 0,06 × 1,1236 / 0,1236 = 0,545437
- **Cuota = 140.881.517 × 0,545437 = $76.841.977**

| Año | Saldo | Interés | Amortización | Cuota |
|---|---|---|---|---|
| 3 | 140.881.517 | | | |
| 4 | 72.492.431 | 8.452.891 | 68.389.086 | 76.841.977 |
| 5 | 0 | 4.349.546 | 72.492.431 | 76.841.977 |

### Resumen para el flujo
| Año | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| Intereses totales | 7.228.080 | 5.833.578 | 4.413.975 | 2.968.819 + 8.452.891 = **11.421.710** | 1.497.650 + 4.349.546 = **5.847.196** |
| Amortización CORFO | 77.472.340 | 78.866.842 | 80.286.446 | 81.731.602 | 83.202.770 |
| Amortización banco | | | | 68.389.086 | 72.492.431 |

---

## 3. Tabla de depreciación (10 pts)

| Activo | Neto | IVA | Bruto | Vida | VR (10%) | Dep. anual | VL año 5 | G/P |
|---|---|---|---|---|---|---|---|---|
| Equipamiento | 35.000.000 | 6.650.000 | 41.650.000 | 5 | 3.500.000 | (35.000.000 − 3.500.000)/5 = **6.300.000** | 35.000.000 − 5 × 6.300.000 = 3.500.000 | **0** |

La vida útil (5) coincide con el horizonte, así que VL = VR y no hay ganancia ni pérdida de capital.

---

## 4. Ingresos (10 pts)

Ingreso_t = alumnos_t × 90 UF × UF_t

| Año | Alumnos | UF del año | Ingresos ($) |
|---|---|---|---|
| 1 | 500 | 41.509,62 | 500 × 90 × 41.509,62 = **1.867.932.900** |
| 2 | 1.575 | 43.086,99 | 141.750 UF × 43.086,99 = **6.107.580.203** |
| 3 | 2.296 | 44.724,29 | 206.640 UF × 44.724,29 = **9.241.827.495** |
| 4 | 2.982 | 46.423,81 | 268.380 UF × 46.423,81 = **12.459.223.220** |
| 5 | 3.268 | 48.187,92 | 294.120 UF × 48.187,92 = **14.173.030.738** |

## 5. Costos (10 pts)

| Ítem | Cálculo | Año 1 | Año 2 | Año 3 | Año 4 | Año 5 |
|---|---|---|---|---|---|---|
| Empleados | 53 × 2.200.000 × 12 | 1.399.200.000 | 1.399.200.000 | 1.399.200.000 | 1.399.200.000 | 1.399.200.000 |
| Docentes | docentes × 2.800.000 × 12 | 18 → 604.800.000 | 57 → 1.915.200.000 | 83 → 2.788.800.000 | 107 → 3.595.200.000 | 118 → 3.964.800.000 |
| Costo fijo | 0,3% × ingresos | 5.603.799 | 18.322.741 | 27.725.482 | 37.377.670 | 42.519.092 |
| **Total costos** | | **2.009.603.799** | **3.332.722.741** | **4.215.725.482** | **5.031.777.670** | **5.406.519.092** |

---

## 6, 7 y 8. Flujo de caja ($)

| Concepto | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| Ingresos | | 1.867.932.900 | 6.107.580.203 | 9.241.827.495 | 12.459.223.220 | 14.173.030.738 |
| Costos totales | | −2.009.603.799 | −3.332.722.741 | −4.215.725.482 | −5.031.777.670 | −5.406.519.092 |
| Intereses | | −7.228.080 | −5.833.578 | −4.413.975 | −11.421.710 | −5.847.196 |
| Depreciación | | −6.300.000 | −6.300.000 | −6.300.000 | −6.300.000 | −6.300.000 |
| Pérdida de ejercicios anteriores | | 0 | −155.198.979 | 0 | 0 | 0 |
| Ganancia/pérdida de capital | | | | | | 0 |
| **Utilidad antes de impuesto** | | **−155.198.979** | **2.607.524.905** | **5.015.388.038** | **7.409.723.840** | **8.754.364.450** |
| Impuesto (15%) | | 0 | −391.128.736 | −752.308.206 | −1.111.458.576 | −1.313.154.668 |
| **Utilidad después de impuesto** | | −155.198.979 | 2.216.396.169 | 4.263.079.832 | 6.298.265.264 | 7.441.209.782 |
| + Depreciación | | 6.300.000 | 6.300.000 | 6.300.000 | 6.300.000 | 6.300.000 |
| + Pérdida de ejercicios anteriores | | 0 | 155.198.979 | 0 | 0 | 0 |
| **6. Flujo de caja operacional** | 0 | **−148.898.979** | **2.377.895.148** | **4.269.379.832** | **6.304.565.264** | **7.447.509.782** |
| Préstamo CORFO | 401.560.000 | | | | | |
| Préstamo bancario | | | | 140.881.517 | | |
| Amortización CORFO | | −77.472.340 | −78.866.842 | −80.286.446 | −81.731.602 | −83.202.770 |
| Amortización banco | | | | | −68.389.086 | −72.492.431 |
| Inversión equipamiento (neta) | −35.000.000 | | | | | |
| IVA de la inversión | −6.650.000 | | | | | |
| Recuperación del IVA | | 6.650.000 | | | | |
| Capital de trabajo | −359.910.000 | | | −140.881.517 | | |
| Recuperación de valores residuales | | | | | | 3.500.000 |
| Recuperación del capital de trabajo | | | | | | 500.791.517 |
| **7. Flujo de caja de capitales** | **0** | **−70.822.340** | **−78.866.842** | **−80.286.446** | **−150.120.688** | **348.596.316** |
| **8. FLUJO DE CAJA NETO** | **0** | **−219.721.319** | **2.299.028.306** | **4.189.093.386** | **6.154.444.576** | **7.796.106.098** |
| FCN acumulado | 0 | −219.721.319 | 2.079.306.987 | 6.268.400.373 | 12.422.844.949 | 20.218.951.047 |

Cómo se arma, por partes:
- **Año 1:** los costos superan a los ingresos (solo hay 500 alumnos y 53 empleados), así que UAI = −155.198.979. No paga impuesto y esa pérdida se descuenta el año 2 (PEA).
- **Año 0 = 0:** el crédito CORFO (401.560.000) cubre exactamente el equipamiento bruto (41.650.000) más el CT (359.910.000). La UTEM no pone recursos propios.
- **Año 3:** el crédito bancario (+140.881.517) se anula con el aumento de CT (−140.881.517).
- **Año 5:** se recupera el CT total, 359.910.000 + 140.881.517 = 500.791.517, más el valor residual del equipamiento (3.500.000).

---

## 9. VAN paso a paso (5 pts)

VAN = Σ FCN_t / (1,09)ᵗ

| t | FCN | (1,09)ᵗ | FCN / (1,09)ᵗ |
|---|---|---|---|
| 0 | 0 | 1,000000 | 0 |
| 1 | −219.721.319 | 1,090000 | −201.579.192 |
| 2 | 2.299.028.306 | 1,188100 | 1.935.046.129 |
| 3 | 4.189.093.386 | 1,295029 | 3.234.748.709 |
| 4 | 6.154.444.576 | 1,411582 | 4.359.963.698 |
| 5 | 7.796.106.098 | 1,538624 | 5.066.934.044 |
| | | **VAN** | **$14.395.113.388** |

## 10. TIR (5 pts)

La TIR es la tasa que hace VAN = 0. Como el FCN del año 0 es 0, la TIR se obtiene desde el primer flujo negativo (año 1).
- Con Excel sería `=TIR(rango desde el año 1)`.
- A mano se prueba por tanteo: al 1.000% el VAN todavía es positivo; al 1.200% ya es negativo.
- **TIR ≈ 1.123%**, muchísimo mayor que el 9%.

> La TIR es enorme porque la UTEM **no pone capital propio**: todo se financia con deuda barata (1,8%) y la única salida neta es la del año 1. Cuando la inversión propia es ~0, la TIR pierde significado y **manda el VAN**. Eso vale la pena mencionarlo en la justificación.

## 11. PRC (5 pts)

PRC = último año con acumulado negativo + |acumulado de ese año| / FCN del año siguiente:
- PRC = 1 + 219.721.319 / 2.299.028.306 = **1,0956 años**
- 0,0956 × 12 = 1,15 → **1 mes**
- 0,15 × 30 = 4,4 → **4 días**
- **PRC = 1 año, 1 mes y 4 días**

## 12. Recomendación (5 pts): **SÍ, realizar el proyecto**

1. **VAN = $14.395 millones > 0:** el proyecto genera mucho más valor que el 9% exigido.
2. **TIR ≈ 1.123%, mayor que el 9%.** Es altísima porque casi no hay inversión propia: todo se financia con crédito CORFO a tasa preferencial (1,8%), menor que la tasa de descuento (9%). El apalancamiento crea valor.
3. **PRC de 1 año, 1 mes y 4 días**, muy por debajo del horizonte de 5 años: el riesgo de no recuperar es bajo.
4. **Solo el año 1 es negativo.** Con 500 alumnos los ingresos no cubren a 53 empleados y 18 docentes. Desde el año 2 la matrícula crece y los flujos son muy positivos. Hay que asegurar la caja del año 1 (219,7 millones).
5. **Riesgos a considerar:** el proyecto depende de alcanzar la matrícula (sobre todo los 1.100 del año 2) y de la tasa de deserción. También se supuso el campus a costo marginal cero; si hubiera que arrendar o ampliar, el resultado cambia.

**Conclusión:** realizar el proyecto. Todos los indicadores (VAN, TIR y PRC) son favorables y resisten incluso un escenario de menor matrícula.

### Sensibilidad: si el año 2 entran 600 alumnos nuevos (en vez de 1.100)
| Escenario | Alumnos por año | VAN | TIR | Decisión |
|---|---|---|---|---|
| 1.100 nuevos el año 2 ← mi supuesto | 500; 1.575; 2.296; 2.982; 3.268 | $14.395.113.388 | ≈ 1.123% | Hacer |
| 600 nuevos el año 2 | 500; 1.075; 1.821; 2.531; 2.839 | $11.033.245.162 | ≈ 661% | Hacer |

---

## Errores típicos que hay que evitar
- Leer "35.000.000 millones" como 35 billones: es un tipeo, son $35 millones.
- Reajustar el precio dos veces (3,8% del precio + 3,8% de la UF).
- Olvidar que los alumnos de 5° año son solo el 10% de la cohorte que llegó a 4° año.
- Financiar el equipamiento a valor neto: el profe financia el valor **bruto** (con IVA).
- No recuperar el IVA el año 1 ni el CT total (inicial + aumento) el año 5.
- Poner el aumento de CT en el año 2: el profe lo pone en la columna del año 3 (ejemplo "Fábrica de puertas").
- Calcular el VAN solo con la fórmula de Excel: el profe pide la tabla del VAN paso a paso.
