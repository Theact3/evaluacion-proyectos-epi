# Resolución Prueba 1: EPI 2026-II, sección 302

Resuelta con el método del profe Hidalgo (sus diapositivas de Préstamos y Depreciación y la pauta de la Prueba 1). Los cálculos están verificados en `calculos/resolver_pruebas.py`. Los montos van en **miles de $ (M$)**, redondeados al entero.

---

## Pregunta 1 (50 pts): Nuevas carreras UTEM

### Paso 1: Ordenar los datos y actualizar la UF
| Activo | Dato del enunciado | IVA | Año | Vida útil | VR |
|---|---|---|---|---|---|
| Terreno | 28.000 UF, **se dispone** | No incluye | 0 | No se deprecia | Aumenta 83% |
| Edificio | 8.000 UF | Sin IVA → es neto | 0 | 30 | 55% |
| Ampliación | 5.500 UF | **IVA incluido** → es bruto | **2** | 15 | 38% |
| Equipamiento | $25.000.000 (el "millones" es un error de tipeo) | Más IVA → es neto | 0 | 4 | 40% |
| Capital de trabajo | $32.000.000, **se dispone** | n/a | 0 | n/a | n/a |

La ampliación es del año 2, así que se usa la UF de ese año:

**UF₂ = 42.000 × (1,041)² = $45.514,60**

### Paso 2: Valores neto, bruto e IVA (M$)
| Activo | Cálculo | Neto | IVA | Bruto |
|---|---|---|---|---|
| Terreno | 28.000 × 42.000 / 1000 | 1.176.000 | n/a | n/a (se dispone) |
| Edificio | 8.000 × 42.000 / 1000 = 336.000; × 1,19 | 336.000 | 63.840 | **399.840** |
| Equipamiento | 25.000 × 1,19 | 25.000 | 4.750 | **29.750** |
| Ampliación (año 2) | 5.500 × 45.514,60 / 1000 = 250.330; / 1,19 | 210.362 | 39.968 | **250.330** |

### Paso 3: Monto del préstamo inicial (criterio de la pauta)
El terreno y el capital de trabajo **se disponen**, así que no se financian. Se financian solo el edificio y el equipamiento, a valor bruto:

| Concepto | M$ |
|---|---|
| Edificio (bruto) | 399.840 |
| Equipamiento (bruto) | 29.750 |
| **Recursos a financiar** | **429.590** |
| Recursos propios (40%) | 171.836 |
| **Préstamo CORFO (60%)** | **257.754** |

### Paso 4: Crédito 1. CORFO al 2,8% anual, 5 cuotas fijas, sin gracia
Cuota = 257.754 × [0,028 × 1,028⁵] / [1,028⁵ − 1] = **M$55.961**

| Año | Saldo insoluto | Interés | Amortización | Cuota |
|---|---|---|---|---|
| 0 | 257.754 | | | |
| 1 | 209.010 | 7.217 | 48.744 | 55.961 |
| 2 | 158.902 | 5.852 | 50.108 | 55.961 |
| 3 | 107.390 | 4.449 | 51.512 | 55.961 |
| 4 | 54.437 | 3.007 | 52.954 | 55.961 |
| 5 | 0 | 1.524 | 54.437 | 55.961 |
| **Total** | | **22.050** | **257.754** | **279.804** |

Así se calcula la primera fila: interés = 257.754 × 0,028 = 7.217; amortización = 55.961 − 7.217 = 48.744; saldo = 257.754 − 48.744 = 209.010.

### Paso 5: Crédito 2. CORFO para la ampliación, 3,8% anual, 4 años con 1 período de gracia
Se financia el 100% de la ampliación a valor bruto: **M$250.330**, otorgado al final del año 2.

- **Gracia (año 3):** interés = 250.330 × 0,038 = 9.513, que se capitaliza. Saldo = 259.843.
- **3 cuotas** (años 4, 5 y 6): Cuota = 259.843 × [0,038 × 1,038³] / [1,038³ − 1] = **M$93.279**

| Período | Año del proyecto | Saldo | Interés | Amortización | Cuota |
|---|---|---|---|---|---|
| 0 | 2 | 250.330 | | | |
| 1 (gracia) | 3 | 259.843 | 9.513* | 0 | 0 |
| 2 | 4 | 176.438 | 9.874 | 83.405 | 93.279 |
| 3 | 5 | 89.864 | 6.705 | 86.574 | 93.279 |
| 4 | 6 | 0 | 3.415 | 89.864 | 93.279 |
| **Total** | | | **29.506** | **259.843** | **279.836** |

\* Interés capitalizado: no se paga y se suma al saldo.

### Paso 6: Depreciación, VL, VR y ganancia o pérdida de capital (horizonte de 6 años)
| Activo | Neto | Vida | VR | Dep. anual | Años de uso | Dep. acum. | **VL** | **G/P = VR − VL** |
|---|---|---|---|---|---|---|---|---|
| Terreno | 1.176.000 | n/a | 1.176.000 × 1,83 = **2.152.080** | 0 | n/a | 0 | 1.176.000 | **+976.080** |
| Edificio | 336.000 | 30 | 55% = **184.800** | (336.000 − 184.800)/30 = **5.040** | 6 | 30.240 | 305.760 | **−120.960** |
| Equipamiento | 25.000 | 4 | 40% = **10.000** | (25.000 − 10.000)/4 = **3.750** | 4 (vida < horizonte) | 15.000 | 10.000 | **0** |
| Ampliación (año 2) | 210.362 | 15 | 38% = **79.938** | (210.362 − 79.938)/15 = **8.695** | 4 (años 3 a 6) | 34.780 | 175.582 | **−95.644** |
| **Total** | | | **2.426.818** | | | | **1.667.342** | **+759.476** |

Depreciación por año: años 1–2: 8.790 · años 3–4: 17.485 · años 5–6: 13.735. El equipamiento deja de depreciarse después del año 4.

**Conclusión:** el proyecto termina con una **ganancia de capital neta de M$759.476**, explicada por la plusvalía del terreno (+83%). Esa ganancia paga impuesto en el año 6. El edificio y la ampliación dan pérdida de capital porque su valor residual es menor que su valor libro.

> Ojo: el enunciado trae datos de alumnos, docentes y costos fijos, pero la pregunta **solo pide préstamos y depreciación**. No pierdas tiempo armando el flujo si no lo piden. Igual, en la recuperativa podrían pedir el flujo completo (ver `04_Ensayos_Practica.md`).

---

## Pregunta 2 (30 pts): Crédito hipotecario

Se aplica la misma plantilla del profe (ejemplo "Préstamo Hipotecario" de la Unidad III). Todo va en UF con 4 decimales.

| Concepto | **Banco Estado** | **Banco Chile** |
|---|---|---|
| Precio casa | 2.350 UF | 2.350 UF |
| Pie | 10% = 235,0000 UF | 15% = 352,5000 UF |
| Monto crédito | 2.115,0000 UF | 1.997,5000 UF |
| Tasa real anual | 4,8% | 5,2% |
| Capitalización | mensual (m = 12) | **bimensual (m = 6)** |
| Tasa del período | 0,048/12 = 0,0040 | 0,052/6 = 0,0087 (0,008667) |
| N° cuotas | 30 × 12 = 360 | 30 × 6 = 180 |
| **Valor cuota** | **11,0967 UF** | **21,9567 UF** |
| Seguro desgravamen | 0,8% × cuota = 0,0888 UF | 0,6% × cuota = 0,1317 UF |
| **Cuota total** | **11,1854 UF** | **22,0884 UF** |
| Total pagado crédito (cuota total × n) | 4.026,7604 UF | 3.975,9139 UF |
| **TOTAL DE PROPIEDAD** (+ pie) | **4.261,7604 UF** | **4.328,4139 UF** |
| Intereses totales | 1.879,8020 UF | 1.954,7007 UF |
| Total pagado en seguros | 31,9584 UF | 23,7132 UF |

### Decisión: **Banco Estado**
- **Costo total de la propiedad:** Banco Estado cuesta 4.261,7604 UF y Banco Chile 4.328,4139 UF. **Banco Estado ahorra 66,6535 UF**, que es el criterio principal del profe.
- Banco Chile muestra un total pagado del crédito menor (3.975,9139 UF), pero solo porque exige más pie (352,5 UF contra 235 UF) y presta menos. Al sumar el pie, sale más caro.
- **Tasa:** Banco Estado tiene menor tasa (4,8% contra 5,2%). En tasa efectiva: (1,004)¹² − 1 = 4,91% contra (1,008667)⁶ − 1 = 5,32%.
- **Seguros:** Banco Chile paga menos seguro en total (23,71 UF contra 31,96 UF) porque su tasa de seguro es menor (0,6%) y paga menos cuotas. Banco Estado paga 8,25 UF más, pero su desgravamen cubre una deuda mayor (2.115 UF). En ambos casos el seguro extingue la deuda si el deudor fallece. El ahorro en seguro del Banco Chile no compensa su mayor costo en intereses y pie.
- **Liquidez:** Banco Estado exige un pie menor (117,5 UF menos), así que se necesita menos dinero de entrada. Su cuota mensual es de 11,19 UF, mientras que Banco Chile cobra 22,09 UF **cada dos meses** (≈ 11,04 UF al mes).

---

## Pregunta 3 (20 pts): PESTAL de Líder Chile (Walmart Chile), respuesta modelo

| Dimensión | Factores (contexto Chile) | O / A |
|---|---|---|
| **Política** | Estabilidad institucional; agenda pro-inversión y reducción de **permisología** para nuevos locales y centros de distribución. | O |
| | Cambios de gobierno que pueden traer reformas tributarias o laborales. | A |
| | Tratados de libre comercio que facilitan la importación de productos (marca propia, Walmart global). | O |
| **Económica** | Inflación y **TPM** en baja → más poder de compra y crédito más barato. | O |
| | Desempleo cercano al 8–9% y endeudamiento de los hogares → consumidores sensibles al precio, lo que favorece el posicionamiento de "precio bajo" de Líder. | O/A |
| | Tipo de cambio volátil → encarece los productos importados. | A |
| **Social** | Envejecimiento de la población, hogares más pequeños, inmigración → cambian el surtido y los formatos (Express, Super Bodega aCuenta). | O |
| | Preferencia por la comodidad y la compra omnicanal; mayor conciencia de vida saludable. | O |
| **Tecnológica** | E-commerce, app Líder, delivery en el día y retiro en tienda; autoservicio en cajas. | O |
| | IA y analítica para la demanda e inventarios; automatización de los centros de distribución. | O |
| | Competencia digital (Mercado Libre, apps de delivery) y ciberseguridad. | A |
| **Ambiental** | **Ley REP** (envases y embalajes), prohibición de bolsas plásticas, metas de huella de carbono y energías renovables (paneles solares en locales). | O/A |
| | Sequía y cambio climático → suben los costos de los alimentos frescos. | A |
| **Legal** | **Ley del Consumidor (Sernac)**, Ley de 40 horas, etiquetado de alimentos (Ley 20.606), Ley de Protección de Datos Personales y fiscalización de la FNE por colusión. | A |

**Conclusión:** el macroentorno es **moderadamente favorable**. La baja de la inflación y de la tasa, junto con la digitalización, son oportunidades para crecer en omnicanalidad y en formatos de descuento. Las principales amenazas son legales y laborales (40 horas, Sernac y FNE) y la competencia digital. **Recomendación:** invertir en tecnología y eficiencia logística para sostener la estrategia de **liderazgo en costos**.

> Para tener puntaje completo: usa las **6 dimensiones**, al menos 2 factores concretos en cada una, clasificación O/A y una conclusión ligada a la estrategia.
