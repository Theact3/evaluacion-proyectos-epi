# Resolución Examen EPI 2026-I (100 pts)

Exigencia del 60%. Enunciado en `md/Examen_2026_I.md` y cálculos en `calculos/resolver_examen.py`.

Estructura del examen: Problema 1 (flujo de caja, 60 pts), Problema 2 (contabilidad básica, 20 pts) y 4 preguntas de teoría (5 pts cada una).

---

# PROBLEMA 1: Fábrica de sillas (60 pts), en US$

Es casi idéntico a los ejemplos "Fábrica de zapatos" y "Fábrica de puertas" de las diapositivas de Flujo de Caja. La diferencia es que aquí **se compra** terreno y se construye la fábrica (no se arrienda), y hay préstamo **con gracia**.

## Paso 0: Ordenar los datos e interpretar

| Dato del enunciado | Cómo lo uso | Por qué |
|---|---|---|
| Precio US$45; sube 10% años 2 y 3 y 20% años 4 y 5 **sobre el precio base** | Año 1: 45; años 2–3: 45 × 1,10 = **49,5**; años 4–5: 45 × 1,20 = **54** | "Sobre el precio base" = se aplica siempre al 45, no en cadena |
| 5.000 sillas al año | Constante los 5 años | |
| 6 personas × US$500/mes | 6 × 500 × 12 = **36.000/año**, sin reajuste | Solo el costo variable dice que se reajusta por IPC |
| CV US$21, reajuste IPC 3,4% compuesto desde el año 2 | CV_t = 21 × 1,034^(t−1) | "Considere interés compuesto" |
| Costos fijos US$5.000/mes | **60.000/año**, sin reajuste | |
| Capital de trabajo US$10.000 "capital con el cual cuenta" | Inversión en año 0 con **recursos propios** (no se financia); se recupera en el año 5 | Criterio del profe: lo que se "dispone" no entra al préstamo |
| Sin IVA | No hay IVA ni recuperación de IVA | Lo dice el enunciado |
| US$50.000 propios; resto con crédito al 12%, **4 cuotas fijas con 1 período de gracia** | Préstamo = 165.000 − 50.000 = **115.000**. Año 1 de gracia (interés se capitaliza) + 4 cuotas (años 2 a 5) | 1 + 4 = 5 años = horizonte exacto |
| "VAN y PRC suponiendo una TIR del 13%" | Calculo VAN (9%), TIR y PRC, y además muestro el VAN al 13% | El enunciado es ambiguo; con cualquiera de las lecturas la decisión no cambia |

## Paso 1: Inversiones, depreciación, valor libro y G/P (horizonte 5 años)

Depreciación (criterio del profe) = (Costo − Valor residual) / Vida útil, desde el año 1.

| Activo | Costo | Vida | VR (valor comercial año 5) | Dep. anual | Años depreciados | VL año 5 | G/P = VR − VL |
|---|---|---|---|---|---|---|---|
| Terreno | 80.000 | no se deprecia | 100% = 80.000 | 0 | – | 80.000 | 0 |
| Construcción | 50.000 | 10 | 30% = 15.000 | (50.000 − 15.000)/10 = **3.500** | 5 | 50.000 − 5 × 3.500 = 32.500 | **−17.500** |
| Maquinaria | 25.000 | 5 | 20% = 5.000 | (25.000 − 5.000)/5 = **4.000** | 5 | 5.000 | 0 |
| Otros AF | 10.000 | 3 | 10% = 1.000 | (10.000 − 1.000)/3 = **3.000** | 3 (años 1–3) | 1.000 | 0 |
| **Total** | **165.000** | | **101.000** | | | **118.500** | **−17.500** |

Depreciación por año: **10.500** (años 1–3) y **7.500** (años 4–5, porque los otros AF ya terminaron su vida útil).

> Ojo: la construcción vive 10 años, pero el proyecto dura 5. Por eso queda con un VL (32.500) mayor que su valor de venta (15.000) y se produce una **pérdida de capital** de 17.500, que baja el impuesto del año 5.

## Paso 2: Préstamo de US$115.000 al 12%, 1 año de gracia + 4 cuotas

- **Gracia (año 1):** interés = 115.000 × 0,12 = 13.800 → se capitaliza. Saldo = **128.800**.
- **Cuota** = 128.800 × [0,12 × 1,12⁴] / [1,12⁴ − 1] = **US$42.405**

| Año | Saldo | Interés | Amortización | Cuota |
|---|---|---|---|---|
| 0 | 115.000 | | | |
| 1 | 128.800 | 13.800 | 0 | 0 |
| 2 | 101.851 | 15.456 | 26.949 | 42.405 |
| 3 | 71.667 | 12.222 | 30.183 | 42.405 |
| 4 | 37.862 | 8.600 | 33.805 | 42.405 |
| 5 | 0 | 4.543 | 37.862 | 42.405 |
| **Total** | | **54.621** | **128.799** | **169.621** |

(La suma de amortizaciones da 128.799 y no 128.800 por el redondeo de cada fila.)

## Paso 3: Beneficios y costos relevantes

| Ítem | Año 1 | Año 2 | Año 3 | Año 4 | Año 5 |
|---|---|---|---|---|---|
| Precio (US$) | 45,0 | 49,5 | 49,5 | 54,0 | 54,0 |
| CV unitario (US$) | 21,00 | 21,71 | 22,45 | 23,22 | 24,00 |
| **Ingresos** (5.000 × P) | 225.000 | 247.500 | 247.500 | 270.000 | 270.000 |
| **Costo variable** (5.000 × CV) | 105.000 | 108.570 | 112.261 | 116.078 | 120.025 |
| Personal | 36.000 | 36.000 | 36.000 | 36.000 | 36.000 |
| Costos fijos | 60.000 | 60.000 | 60.000 | 60.000 | 60.000 |

## Paso 4: Flujo de caja (US$)

| Concepto | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| Ingresos | | 225.000 | 247.500 | 247.500 | 270.000 | 270.000 |
| Costo variable | | −105.000 | −108.570 | −112.261 | −116.078 | −120.025 |
| Costo personal | | −36.000 | −36.000 | −36.000 | −36.000 | −36.000 |
| Costos fijos | | −60.000 | −60.000 | −60.000 | −60.000 | −60.000 |
| Intereses | | −13.800 | −15.456 | −12.222 | −8.600 | −4.543 |
| Depreciación | | −10.500 | −10.500 | −10.500 | −7.500 | −7.500 |
| Pérdida de ejercicios anteriores | | 0 | −300 | 0 | 0 | 0 |
| Pérdida de capital | | | | | | −17.500 |
| **Utilidad antes de impuesto** | | **−300** | **16.674** | **16.517** | **41.822** | **24.432** |
| Impuesto (27%) | | 0 | −4.502 | −4.460 | −11.292 | −6.597 |
| **Utilidad después de impuesto** | | −300 | 12.172 | 12.057 | 30.530 | 17.835 |
| + Depreciación | | 10.500 | 10.500 | 10.500 | 7.500 | 7.500 |
| + Pérdida de ejercicios anteriores | | 0 | 300 | 0 | 0 | 0 |
| + Pérdida de capital | | | | | | 17.500 |
| **Flujo de caja operacional** | 0 | **10.200** | **22.972** | **22.557** | **38.030** | **42.835** |
| Préstamo | 115.000 | | | | | |
| Amortizaciones | | 0 | −26.949 | −30.183 | −33.805 | −37.862 |
| Inversiones (terreno, construcción, maquinaria, otros) | −165.000 | | | | | |
| Capital de trabajo | −10.000 | | | | | |
| Recuperación de valores residuales | | | | | | 101.000 |
| Recuperación del capital de trabajo | | | | | | 10.000 |
| **Flujo de caja de capitales** | **−60.000** | **0** | **−26.949** | **−30.183** | **−33.805** | **73.138** |
| **FLUJO DE CAJA NETO** | **−60.000** | **10.200** | **−3.977** | **−7.626** | **4.225** | **115.973** |
| FCN acumulado | −60.000 | −49.800 | −53.777 | −61.403 | −57.178 | 58.795 |

Claves del flujo (lo que el profe revisa):
1. El año 1 da UAI = −300, así que no paga impuesto y esa pérdida se descuenta en el año 2 (PEA).
2. El interés de la gracia (13.800) va como gasto en el año 1, con amortización 0.
3. La depreciación, la PEA y la pérdida de capital **no son salidas de caja**: se restan para calcular el impuesto y se vuelven a sumar.
4. En el año 0 solo salen los recursos propios: 50.000 de inversión + 10.000 de capital de trabajo = **−60.000**.
5. En el año 5 se recuperan los valores residuales (101.000) y el capital de trabajo (10.000).

## Paso 5: Indicadores

- **VAN (9%)** = −60.000 + 10.200/1,09 − 3.977/1,09² − 7.626/1,09³ + 4.225/1,09⁴ + 115.973/1,09⁵ = **US$18.489**
- **TIR = 15,38%** (el VAN al 13% sigue positivo: US$6.164; o sea, la TIR es mayor que 13%).
- **PRC** = último año con acumulado negativo + |acumulado| / FCN del año siguiente = 4 + 57.178 / 115.973 = **4,49 años**
  - 0,49 × 12 = 5,9 → **5 meses**; 0,92 × 30 → **27 días**. PRC = **4 años, 5 meses y 27 días**.

## Paso 6: Recomendación: **SÍ, hacer el proyecto**, con reparos

1. **VAN > 0** (US$18.489): el proyecto genera más que el 9% exigido; crea valor para el inversionista.
2. **TIR (15,38%) > tasa de descuento (9%)**, y también es mayor que el 13% que menciona el enunciado.
3. **PRC = 4,49 años** en un horizonte de 5: la inversión propia se recupera recién en el último año. Esto es un **riesgo**: el VAN depende mucho del año 5.
4. **Gran parte del valor viene de la recuperación del año 5** (terreno 80.000, valores residuales y capital de trabajo). Si el terreno no se vende al 100%, el VAN cae fuerte.
5. **Años 2 y 3 con flujo neto negativo**: las cuotas del préstamo (42.405) superan al flujo operacional, así que hay que tener caja o línea de crédito para cubrirlo.
6. El margen es sensible al costo variable (sube con el IPC) y al precio (los aumentos de 10% y 20% son supuestos).

**Conclusión:** se recomienda **realizar el proyecto**, porque VAN > 0 y TIR > tasa de descuento. Hay que tomar en cuenta el PRC cercano al horizonte y la dependencia del valor de venta del terreno.

> Comparación (no se pide, pero ayuda a entender): el **proyecto puro** (100% recursos propios, sin deuda) da VAN = US$30.272 y TIR = 13,69%. La deuda al 12% es más cara que la tasa de descuento (9%), por eso el VAN con deuda es menor.

---

# PROBLEMA 2: Contabilidad del año 2025 (20 pts), en UF

## Interpretación del préstamo
- 15% anual **capitalizable mensualmente** → i = 15%/12 = **1,25% mensual**; 3 años = **36 meses**.
- 3 períodos de gracia (meses 1 a 3): el interés se capitaliza; luego **33 cuotas** (criterio del profe: N − G).
- Es tasa **real** porque el crédito está en UF.
- Saldo tras la gracia: 10.000 × 1,0125³ = **10.379,71**
- Cuota = 10.379,71 × [0,0125 × 1,0125³³] / [1,0125³³ − 1] = **385,79 UF/mes**
- En 2025 se pagan 9 cuotas (abril a diciembre) = **3.472,12 UF**.

| Mes | Saldo | Interés | Amortización | Cuota |
|---|---|---|---|---|
| 1 | 10.125,00 | 125,00 | 0 | 0 |
| 2 | 10.251,56 | 126,56 | 0 | 0 |
| 3 | 10.379,71 | 128,14 | 0 | 0 |
| 4 | 10.123,66 | 129,75 | 256,05 | 385,79 |
| 5 | 9.864,42 | 126,55 | 259,25 | 385,79 |
| 6 | 9.601,93 | 123,31 | 262,49 | 385,79 |
| 7 | 9.336,16 | 120,02 | 265,77 | 385,79 |
| 8 | 9.067,07 | 116,70 | 269,09 | 385,79 |
| 9 | 8.794,62 | 113,34 | 272,45 | 385,79 |
| 10 | 8.518,76 | 109,93 | 275,86 | 385,79 |
| 11 | 8.239,45 | 106,48 | 279,31 | 385,79 |
| 12 | 7.956,66 | 102,99 | 282,80 | 385,79 |
| **Total 2025** | | **1.428,78** | **2.423,05** | **3.472,12** |

Saldo al 31-dic: **7.956,66 UF**. De ese saldo, **3.682,35** se amortizan en 2026 (corto plazo) y **4.274,30** después (largo plazo).

Depreciación de la maquinaria = (25.000 − 30% × 25.000) / 10 = **1.750 UF** (año completo).

## 1. Tabla del Disponible (caja)

| Movimiento | Entrada | Salida | Saldo |
|---|---|---|---|
| Aporte de capital | 20.000,00 | | 20.000,00 |
| Préstamo | 10.000,00 | | 30.000,00 |
| Compra de maquinaria | | 25.000,00 | 5.000,00 |
| Materia prima, 20% al contado | | 4.000,00 | 1.000,00 |
| Cobro del 25% de las ventas (31.929 × 25%) | 7.982,25 | | 8.982,25 |
| Remuneraciones | | 6.414,00 | 2.568,25 |
| Gastos de administración y ventas | | 8.000,00 | −5.431,75 |
| Licencias ERP (28 × 12) | | 336,00 | −5.767,75 |
| Cuotas del préstamo (9 × 385,79) | | 3.472,12 | **−9.239,87** |

**El disponible termina negativo (−9.239,87 UF):** la empresa gastó más caja de la que tenía. En el balance esto se muestra como un **sobregiro bancario** (pasivo).

> Los intereses capitalizados en la gracia (379,71) **no salen de caja**: se suman a la deuda.

## 2. Estado de Resultados al 31-12-2025

| Concepto | UF |
|---|---|
| Ventas | 31.929,00 |
| Costo de ventas (70% de la MP = 0,7 × 20.000) | −14.000,00 |
| **Margen bruto** | **17.929,00** |
| Remuneraciones | −6.414,00 |
| Gastos de administración y ventas | −8.000,00 |
| Licencias ERP | −336,00 |
| Depreciación maquinaria | −1.750,00 |
| **Resultado operacional** | **1.429,00** |
| Gastos financieros (intereses 2025) | −1.428,78 |
| **Utilidad antes de impuesto** | **0,22** |
| Impuesto (27%) | −0,06 |
| **Utilidad del ejercicio** | **0,16 ≈ 0** |

**La empresa queda en equilibrio (utilidad ≈ 0).** El resultado operacional alcanza justo para pagar los intereses. Que dé prácticamente cero confirma que la interpretación del préstamo (3 meses de gracia + 33 cuotas) y de la depreciación es la que usa el profe.

## 3. Balance al 31-12-2025

| ACTIVOS | UF | PASIVOS Y PATRIMONIO | UF |
|---|---|---|---|
| **Activo circulante** | | **Pasivo circulante** | |
| Disponible | 0,00 | Sobregiro bancario | 9.239,87 |
| Clientes (75% de las ventas) | 23.946,75 | Proveedores (80% de la MP) | 16.000,00 |
| Existencias MP (30% de 20.000) | 6.000,00 | Préstamo, porción corto plazo | 3.682,35 |
| | | Impuesto por pagar | 0,06 |
| **Total activo circulante** | **29.946,75** | **Total pasivo circulante** | **28.922,28** |
| **Activo fijo** | | **Pasivo largo plazo** | |
| Maquinaria | 25.000,00 | Préstamo, porción largo plazo | 4.274,30 |
| (−) Depreciación acumulada | −1.750,00 | **Total pasivo** | **33.196,58** |
| **Total activo fijo** | **23.250,00** | **Patrimonio** | |
| | | Capital | 20.000,00 |
| | | Utilidad del ejercicio | 0,16 |
| | | **Total patrimonio** | **20.000,16** |
| **TOTAL ACTIVOS** | **53.196,75** | **TOTAL PASIVO + PATRIMONIO** | **53.196,74** |

(La diferencia de 0,01 es por redondeo. **Activo = Pasivo + Patrimonio**: principio de dualidad.)

## 4. Conclusión sobre la solvencia

| Indicador | Fórmula | Resultado |
|---|---|---|
| Liquidez corriente | AC / PC | 29.946,75 / 28.922,28 = **1,04** |
| Prueba ácida | (AC − Existencias) / PC | 23.946,75 / 28.922,28 = **0,83** |
| Endeudamiento | Pasivo total / Patrimonio | 33.196,58 / 20.000,16 = **1,66** |
| Solvencia | Activo total / Pasivo total | 53.196,75 / 33.196,58 = **1,60** |

- **Es solvente en el largo plazo:** sus activos (53.197) cubren 1,6 veces sus deudas (33.197), y el patrimonio no se ha perdido (utilidad ≈ 0).
- **Pero tiene un serio problema de liquidez:**
  - Terminó el año **sin caja y con un sobregiro de 9.240 UF**.
  - La liquidez corriente (1,04) apenas cubre las deudas de corto plazo, y la prueba ácida (0,83) es menor que 1.
  - Depende de cobrarle a los clientes (75% de las ventas está pendiente) para pagarle a proveedores (16.000).
- **Está muy endeudada:** debe 1,66 UF por cada UF de patrimonio.
- **No genera utilidad:** el resultado operacional se lo comen los intereses.
- **Recomendación:** mejorar la cobranza a clientes, negociar plazos con proveedores, revisar los gastos de administración y ventas (8.000, el gasto más alto) y evitar nueva deuda hasta mejorar la rentabilidad.

---

# PREGUNTAS DE TEORÍA (5 pts cada una)

## Pregunta 1: Interés nominal vs. interés real
- **Interés nominal:** es la tasa que se pacta o se cobra y **no descuenta la inflación**. Indica cuánto crece el dinero en pesos.
- **Interés real:** es el rendimiento **descontada la inflación**. Indica cuánto crece el **poder adquisitivo**.
- Relación (Fisher): **(1 + nominal) = (1 + real) × (1 + IPC)**. Aproximación: real ≈ nominal − inflación.
- Ejemplo: nominal 9% e IPC 4% → real = 1,09/1,04 − 1 = **4,81%** (aprox. 5%).
- En Chile, los **créditos en UF usan tasa real**, porque la UF ya se reajusta por IPC. Los créditos en pesos usan tasa nominal.

## Pregunta 2: Valores de un activo
| Concepto | Definición | Cálculo |
|---|---|---|
| **Valor libro** (contable o fiscal) | Valor del activo en la contabilidad en un momento dado | Valor de compra − depreciación acumulada |
| **Valor de salvamento** | Valor de venta del activo, es decir, su valor comercial en el momento en que se vende | Precio de mercado al venderlo (dato del enunciado, por ejemplo "30% del valor de compra") |
| **Valor residual** | Valor que tiene el activo al final de su vida útil, después de descontar la depreciación; es la parte que no se deprecia | Valor de compra − depreciación acumulada al final de la vida útil (o un % del valor de compra). Se usa en: dep. = (costo − VR) / vida útil |
| **Valor de desecho** | Valor que se le asigna al proyecto o a sus activos **al final del horizonte de evaluación**; va como beneficio no afecto a impuesto en el flujo (junto con la recuperación del capital de trabajo) | Método contable (suma de los valores libro), comercial (valor de venta ± efecto tributario de la G/P) o económico |
| **Valor económico** | Valor del activo o proyecto según su **capacidad de generar flujos futuros** | Valor actual de los flujos futuros. Para el valor de desecho: flujo anual normal / tasa de descuento (perpetuidad) |

Relación con el examen: **G/P de capital = valor de venta (salvamento) − valor libro**. Si es positiva, paga impuesto; si es negativa, lo reduce.

## Pregunta 3: Qué involucra el Estudio de Mercado
Busca estimar **cómo se articulan la oferta y la demanda** para proyectar los ingresos y egresos futuros del proyecto. Analiza:
1. **Mercado consumidor (demanda):** quiénes son los clientes, cuánto compran, a qué precio, sus hábitos y preferencias, y la proyección de la demanda.
2. **Mercado productor (oferta):** capacidad instalada y producción existente.
3. **Competidores:** quiénes son, sus precios, su participación de mercado y sus ventajas.
4. **Mercado proveedor:** disponibilidad, precio y calidad de los insumos.
5. **Mercado distribuidor (canales):** cómo llega el producto al cliente y su costo.
6. **Mercado externo:** importaciones, exportaciones y sustitutos.
7. Con ello define **precio, cantidad a vender, estrategia comercial (producto, precio, plaza, promoción)**, que son los datos de entrada del flujo de caja.

## Pregunta 4: Principio de Dualidad
- También se llama **partida doble**. Toda transacción tiene **dos efectos de igual monto**: lo que se recibe (cargo o débito) y lo que se entrega (abono o crédito). No hay deudor sin acreedor.
- Por eso siempre se cumple la **ecuación contable: Activo = Pasivo + Patrimonio**.
- Ejemplos del Problema 2:
  - Aporte de capital: aumenta el disponible (activo) y el capital (patrimonio).
  - Préstamo: aumenta el disponible (activo) y la deuda bancaria (pasivo).
  - Compra de materia prima a crédito: aumentan las existencias (activo) y los proveedores (pasivo).

---

## Errores típicos que hay que evitar
- Aplicar el aumento de precio en cadena (45 → 49,5 → 54,45) cuando dice "sobre el precio base".
- Financiar el capital de trabajo cuando el enunciado dice "con el cual cuenta".
- Olvidar que los "otros AF" se deprecian solo 3 años (en los años 4 y 5 la depreciación baja a 7.500).
- No registrar la pérdida de capital de la construcción (VL 32.500 contra valor de venta 15.000).
- Sumar los intereses capitalizados de la gracia como salida de caja en el Problema 2.
- Dejar el disponible negativo dentro del activo en vez de mostrarlo como sobregiro.
