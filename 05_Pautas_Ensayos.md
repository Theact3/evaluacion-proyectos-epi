# Pautas de los ensayos de práctica

Los valores están calculados con `calculos/resolver_ensayos.py`, en miles de pesos (M$) y con el método del profe. Una diferencia de ±1 por redondeo se considera correcta.

---

## ENSAYO A

### P1 a) Inversiones (8 pts)
UF₃ = 42.000 × 1,035³ = **$46.566,15**

| Activo | Neto | IVA | Bruto |
|---|---|---|---|
| Terreno (15.000 UF + IVA) | 630.000 | 119.700 | 749.700 |
| Edificio (12.000 UF + IVA) | 504.000 | 95.760 | 599.760 |
| Equipos ($60 MM con IVA → / 1,19) | 50.420 | 9.580 | 60.000 |
| Ampliación año 3 (4.000 UF × 46.566,15, con IVA) | 156.525 | 29.740 | 186.265 |
| Capital de trabajo | 50.000 (se dispone de 20.000) | | |

### P1 b) Préstamo inicial (17 pts)
| Concepto | M$ |
|---|---|
| Terreno + edificio + equipos (bruto) | 1.409.460 |
| + capital de trabajo **no disponible** (60% × 50.000) | 30.000 |
| **Recursos necesarios** | **1.439.460** |
| Propios (30%) | 431.838 |
| **Préstamo (70%)** | **1.007.622** |

Tasa semestral r = 6%/2 = 3%, n = 4 × 2 = 8 semestres. **Cuota = M$143.542**.

| Semestre | Saldo | Interés | Amortización | Cuota |
|---|---|---|---|---|
| 0 | 1.007.622 | | | |
| 1 | 894.308 | 30.229 | 113.314 | 143.542 |
| 2 | 777.596 | 26.829 | 116.713 | 143.542 |
| 3 | 657.381 | 23.328 | 120.214 | 143.542 |
| 4 | 533.560 | 19.721 | 123.821 | 143.542 |
| 5 | 406.025 | 16.007 | 127.535 | 143.542 |
| 6 | 274.664 | 12.181 | 131.361 | 143.542 |
| 7 | 139.361 | 8.240 | 135.302 | 143.542 |
| 8 | 0 | 4.181 | 139.361 | 143.542 |
| **Total** | | **140.716** | **1.007.622** | **1.148.338** |

**Resumen anual** (se suman los 2 semestres de cada año):

| | Año 1 | Año 2 | Año 3 | Año 4 |
|---|---|---|---|---|
| Intereses | 57.058 | 43.049 | 28.188 | 12.421 |
| Amortización | 230.026 | 244.035 | 258.897 | 274.664 |

❌ **Error típico:** usar la TEA, (1,03)² − 1 = 6,09%, con 4 cuotas anuales. El profe usa r = 3% con 8 cuotas.

### P1 c) Crédito de la ampliación: M$186.265 al 5%, 3 años con 1 de gracia (10 pts)
| Período | Año del proyecto | Saldo | Interés | Amortización | Cuota |
|---|---|---|---|---|---|
| 0 | 3 | 186.265 | | | |
| 1 (gracia) | 4 | 195.578 | 9.313* | 0 | 0 |
| 2 | 5 | 100.174 | 9.779 | 95.404 | 105.183 |
| 3 | 6 | 0 | 5.009 | 100.174 | 105.183 |
| **Total** | | | **24.101** | **195.578** | **210.366** |

\* Interés capitalizado.

### P1 d) Depreciación (15 pts)
| Activo | Neto | VR | Dep. anual | Años de uso | VL | G/P |
|---|---|---|---|---|---|---|
| Terreno | 630.000 | 630.000 × 1,6 = 1.008.000 | n/a | n/a | 630.000 | **+378.000** |
| Edificio | 504.000 | 252.000 | 6.300 | 6 | 466.200 | **−214.200** |
| Equipos | 50.420 | 15.126 | 7.059 | 5 (vida < 6) | 15.126 | **0** |
| Ampliación | 156.525 | 62.610 | 4.696 | 3 (años 4 a 6) | 142.438 | **−79.828** |
| **Total** | | **1.337.736** | | | **1.253.764** | **+83.972** |

---

### P2) Notebook (30 pts)
| | Tienda X | Tienda Y | Tienda Z |
|---|---|---|---|
| Tasa del período | implícita ≈ 2,171% mensual | 24%/12 = 2% mensual | 2% mensual |
| Gracia | n/a | n/a | 1.800.000 × 1,02³ = 1.910.174 |
| N° cuotas | 12 | 12 | 9 |
| **Cuota** | 172.000 | **170.207** | **234.026** |
| **Total pagado** | 2.064.000 | **2.042.487** | 2.106.233 |
| **Intereses** | 264.000 | **242.487** | 306.233 |

- **TEA de Y** = (1,02)¹² − 1 = **26,82%**. La TEA de X es ≈ (1,02171)¹² − 1 ≈ **29,4%**.
- **Decisión: Tienda Y.** Tiene el menor total pagado y el menor interés. Z tiene la misma tasa que Y, pero la gracia capitaliza 110.174 de interés, lo que sube la cuota y el total. X esconde una tasa mayor.

### P3) 5 Fuerzas de Porter: Entel (20 pts; elementos esperados)
| Fuerza | Nivel | Argumentos |
|---|---|---|
| Rivalidad | **Alta** | 4 operadores principales (Entel, Movistar, Claro, WOM), guerra de precios en planes, portabilidad numérica fácil. |
| Nuevos entrantes | **Baja** | Altas barreras: espectro licitado por Subtel, inversión en redes 5G, economías de escala, marca. (Los OMV entran, pero son marginales). |
| Poder de proveedores | **Medio-alto** | Pocos fabricantes de equipos de red (Ericsson, Nokia, Huawei) y de teléfonos (Apple, Samsung). Costos altos de cambio de tecnología. |
| Poder de clientes | **Alto** | Producto poco diferenciado, costo de cambio bajo (portabilidad), clientes empresa con grandes volúmenes negocian precios. |
| Sustitutos | **Medio** | WhatsApp, apps de VoIP y Wi-Fi público reemplazan la voz y el SMS. Los datos móviles no tienen un sustituto perfecto. |

**Conclusión:** la industria es **poco atractiva o de rentabilidad media**, con mucha rivalidad y clientes poderosos. Entel debe competir con **diferenciación** (calidad de red y cobertura 5G) y con eficiencia en costos.

---

## ENSAYO B

### a) Inversiones (15 pts)
| Activo | Neto | IVA | Bruto | Vida | VR | Dep. | VL (año 4) | G/P |
|---|---|---|---|---|---|---|---|---|
| Servidores (6 × 2.000 × 950) | 11.400 | 2.166 | 13.566 | 6 | 2.850 | 1.425 | 5.700 | −2.850 |
| Habilitación | 20.000 | 3.800 | 23.800 | 10 | 0 | 2.000 | 12.000 | −12.000 |
| **Total** | **31.400** | **5.966** | **37.366** | | **2.850** | **3.425** | 17.700 | **−14.850** |

Capital de trabajo = 30% × 31.400 = **9.420**. Préstamo = 60% × 37.366 = **22.420** (los propios para inversión son 14.946).

### b) Préstamo: 6%, 4 años, 1 de gracia (15 pts)
Cuota = **8.891**.

| Año | Saldo | Interés | Amortización | Cuota |
|---|---|---|---|---|
| 0 | 22.420 | | | |
| 1 | 23.765 | 1.345 | 0 | 0 |
| 2 | 16.300 | 1.426 | 7.465 | 8.891 |
| 3 | 8.388 | 978 | 7.913 | 8.891 |
| 4 | 0 | 503 | 8.388 | 8.891 |

### c) Flujo de caja (40 pts)
| Concepto | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| Ingresos (700 UF × 42.000 × 12; luego × 1,5) | | 352.800 | 529.200 | 529.200 | 529.200 |
| Desarrolladores (12 × 1.500 × 12) | | −216.000 | −216.000 | −216.000 | −216.000 |
| Jefes (2 × 2.800 × 12) | | −67.200 | −67.200 | −67.200 | −67.200 |
| Arriendo (4.000 × 12) | | −48.000 | −48.000 | −48.000 | −48.000 |
| Costos fijos (80 UF × 42.000 × 12) | | −40.320 | −40.320 | −40.320 | −40.320 |
| Intereses | | −1.345 | −1.426 | −978 | −503 |
| Depreciación | | −3.425 | −3.425 | −3.425 | −3.425 |
| Pérdida de ejercicios anteriores | | 0 | −23.490 | 0 | 0 |
| Pérdida de capital | | | | | −14.850 |
| **UAI** | | **−23.490** | **129.339** | **153.277** | **138.902** |
| Impuesto (27%) | | 0 | −34.922 | −41.385 | −37.504 |
| **UDI** | | −23.490 | 94.417 | 111.892 | 101.398 |
| + Depreciación, PEA y pérdida de capital | | 3.425 | 26.915 | 3.425 | 18.275 |
| **Flujo operacional** | 0 | **−20.065** | **121.332** | **115.317** | **119.673** |
| Préstamo | 22.420 | | | | |
| Amortizaciones | | 0 | −7.465 | −7.913 | −8.388 |
| Inversiones | −31.400 | | | | |
| IVA de las inversiones / recuperación | −5.966 | 5.966 | | | |
| Capital de trabajo / recuperación | −9.420 | | | | 9.420 |
| Valores residuales | | | | | 2.850 |
| **Flujo de capitales** | **−24.366** | **5.966** | **−7.465** | **−7.913** | **3.882** |
| **FCN** | **−24.366** | **−14.099** | **113.867** | **107.404** | **123.555** |
| Acumulado | −24.366 | −38.465 | 75.402 | 182.806 | 306.361 |

### d) Indicadores (15 pts)
- **VAN (12%) = M$208.789**
- **TIR = 143,5%**
- **PRC** = 1 + 38.465/113.867 = **1,34 años**, es decir, **1 año, 4 meses y 2 días**.

### e) Decisión (15 pts)
**Desarrollar internamente.** El VAN es mayor que 0 (crea M$208.789 de valor), la TIR (143,5%) es mucho mayor que el 12% y la inversión se recupera en 1,34 años, dentro del horizonte de 4. Solo el año 1 da pérdida, porque el ingreso aún no sube 50%. Esa pérdida se compensa con la PEA del año 2. Como riesgos cualitativos hay que mencionar la dependencia del personal clave y la obsolescencia de los servidores.

---

## ENSAYO C
1. VF = 2.000.000 (1 + 0,015 × 18) = **$2.540.000**
2. VF = 2.000.000 × 1,015¹⁸ = **$2.614.681**
3. TEA = (1 + 0,12/4)⁴ − 1 = **12,5509%**
4. Fisher: 1,09/1,04 − 1 = **4,8077%**. Con la aproximación: 9% − 4% = **5%**.
5. n = log 3 / log 1,07 = **16,24 años**
6. **VAN(10%) = 1.585,62**, **TIR = 16,36%**. Acumulado: −10.000, −7.500, −4.000, 0 → **PRC = 2 + 4.000/4.000 = 3,0 años**.
7. Cuota = 5.000.000 × [0,012 × 1,012³⁶]/[1,012³⁶ − 1] = **$171.861**
8. Verdadero o Falso:
   a) **F**: la depreciación es un gasto no desembolsable; solo sirve para bajar el impuesto.
   b) **F**: los intereses van **antes** de impuesto. Las amortizaciones van después.
   c) **F**: es un costo hundido.
   d) **V**: el proyecto puro se financia 100% con capital propio.
   e) **V**.
   f) **F**: se usa la tasa **real**, porque la UF ya se reajusta por IPC.
   g) **F**: las amortizaciones no son gasto; solo los intereses reducen la base imponible.
9. **Contable:** la fija el SII para depreciar. **Económica:** el horizonte del proyecto. **Técnica:** la del fabricante, según operación y rendimiento.
10. FODA de la UTEM (ejemplo):
    - **F:** prestigio en ingeniería, acreditación, aranceles accesibles. **D:** infraestructura antigua, paros y movilizaciones. **O:** gratuidad y demanda por carreras TI, alianzas con empresas. **A:** competencia de universidades privadas y de los IP, caída de la natalidad.
    - **Estrategias:** FO: abrir carreras TI con alianzas empresariales. DO: postular a fondos del Estado para modernizar la infraestructura. FA: diferenciarse por la empleabilidad. DA: plan de continuidad académica ante paros.
