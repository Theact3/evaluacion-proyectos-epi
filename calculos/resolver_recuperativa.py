"""Prueba Recuperativa 2026-I: empresa de servicios de TI (horizonte 6 años, M$).

Calcula inversiones, depreciación, préstamo, capital de trabajo, flujo de caja,
VAN, TIR y PRC con los criterios del profe. Correr con:
    python -X utf8 calculos/resolver_recuperativa.py
"""
import numpy_financial as npf

H = 6
anios = list(range(H + 1))
r = lambda x: int(round(x))  # redondeo al entero más próximo

# ---------- Datos ----------
UF0, IPC, DOLAR = 40_000, 0.042, 920
IVA, IMP, TASA_DESC, TASA_PREST = 0.19, 0.22, 0.13, 0.12
ing_uf = [0, 5_000, 7_000, 9_000, 11_000, 13_000, 15_000]
personal = [0, 35_000, 60_000, 85_000, 95_000, 95_000, 120_000]          # M$
licencias_usd = [0, 41_000, 120_000, 210_000, 250_000, 260_000, 260_000]  # US$
arriendo = [0, 25_000, 25_000, 0, 0, 0, 0]                                # M$, sin IVA
ANT_PERS, ANT_LIC = 0.10, 0.18

# Inversiones netas (sin IVA) por año de compra: (año, monto, vida útil, VR)
inversiones = {
    "Oficinas":     [(2, 180_000, 20, 100_000)],
    "Equipamiento": [(0, 25_000, 5, 0), (1, 20_000, 5, 0)],
    # VR total 15.000 repartido en partes iguales entre los 3 lotes
    "Vehículos":    [(0, 15_000, 6, 5_000), (1, 15_000, 6, 5_000), (2, 15_000, 6, 5_000)],
}

# ---------- 1. UF, ingresos y costos ----------
uf = [UF0 * (1 + IPC) ** t for t in anios]
ingresos = [r(ing_uf[t] * uf[t] / 1000) for t in anios]
licencias = [r(licencias_usd[t] * DOLAR / 1000) for t in anios]

print("== 1. UF e ingresos ==")
for t in anios[1:]:
    print(t, f"UF={uf[t]:,.2f}", "Ingresos", ingresos[t], "Personal", personal[t],
          "Licencias", licencias[t], "Arriendo", arriendo[t])

# ---------- 2. Inversiones, depreciación, VL, G/P ----------
inv_t = [0] * (H + 1)
dep_t = [0.0] * (H + 1)
vr_total = vl_total = 0.0
print("\n== 2. Inversiones y depreciación ==")
for nombre, lotes in inversiones.items():
    for (a, monto, vu, vr) in lotes:
        dep = (monto - vr) / vu
        anios_uso = min(H - a, vu)
        for t in range(a + 1, a + 1 + anios_uso):
            dep_t[t] += dep
        vl = monto - dep * anios_uso
        inv_t[a] += monto
        vr_total += vr
        vl_total += vl
        print(f"{nombre:12s} año {a}: neto {monto:,} IVA {r(monto*IVA):,} bruto {r(monto*(1+IVA)):,} "
              f"dep {dep:,.2f} uso {anios_uso} VL {vl:,.2f} VR {vr:,}")
dep_t = [r(d) for d in dep_t]
iva_inv = [r(x * IVA) for x in inv_t]
gp = r(vr_total - vl_total)
print("Inversión neta por año", inv_t, "IVA", iva_inv)
print("Depreciación por año", dep_t)
print("VR total", r(vr_total), "VL total", r(vl_total), "G/P", gp)

# ---------- 3. Capital de trabajo (pagos anticipados) ----------
ct_stock = [0] * (H + 1)
for t in anios[1:]:
    ct_stock[t] = r(ANT_PERS * personal[t] + ANT_LIC * licencias[t])
ct_inv = [0] * (H + 1)
for t in range(H):  # lo del año t+1 se paga al comienzo de ese año = fin del año t
    ct_inv[t] = ct_stock[t + 1] - ct_stock[t]
ct_rec = sum(ct_inv)
print("\n== 3. Capital de trabajo ==")
print("Requerimiento año 1..6", ct_stock[1:])
print("Inversión en CT (años 0..5)", ct_inv[:H], "Recuperación año 6", ct_rec)

# ---------- 4. Préstamo: 250.000 M$, 1 año de gracia + 4 cuotas iguales, 12% ----------
P = 250_000
saldo = [0.0] * (H + 1)
interes = [0.0] * (H + 1)
amort = [0.0] * (H + 1)
cuota_v = [0.0] * (H + 1)
saldo[0] = P
interes[1] = P * TASA_PREST
saldo[1] = P + interes[1]                    # gracia: el interés se capitaliza
cuota = saldo[1] * TASA_PREST * (1 + TASA_PREST) ** 4 / ((1 + TASA_PREST) ** 4 - 1)
for t in range(2, 6):
    interes[t] = saldo[t - 1] * TASA_PREST
    amort[t] = cuota - interes[t]
    cuota_v[t] = cuota
    saldo[t] = saldo[t - 1] - amort[t]
print("\n== 4. Préstamo ==")
print(f"Cuota = {cuota:,.2f}")
for t in range(0, 6):
    print(t, r(saldo[t]), r(interes[t]), r(amort[t]), r(cuota_v[t]))
interes = [r(x) for x in interes]
amort = [r(x) for x in amort]
# Ajuste de redondeo: las amortizaciones deben sumar el saldo capitalizado
amort[5] = r(saldo[1]) - sum(amort[2:5])


# ---------- 5. Flujo de caja ----------
def flujo(con_deuda=True):
    uai = [0] * (H + 1)
    imp = [0] * (H + 1)
    pea = [0] * (H + 1)
    fco = [0] * (H + 1)
    for t in anios[1:]:
        pea[t] = uai[t - 1] if uai[t - 1] < 0 else 0
        base = (ingresos[t] - personal[t] - licencias[t] - arriendo[t]
                - (interes[t] if con_deuda else 0) - dep_t[t] + pea[t]
                + (gp if t == H else 0))
        uai[t] = base
        imp[t] = -r(IMP * base) if base > 0 else 0
        udi = base + imp[t]
        fco[t] = udi + dep_t[t] - pea[t] - (gp if t == H else 0)
    cap = [0] * (H + 1)
    for t in anios:
        cap[t] = (-inv_t[t] - iva_inv[t] + (iva_inv[t - 1] if t > 0 else 0) - ct_inv[t])
        if con_deuda:
            cap[t] += (P if t == 0 else 0) - amort[t]
        if t == H:
            cap[t] += r(vr_total) + ct_rec
    neto = [fco[t] + cap[t] for t in anios]
    return uai, imp, pea, fco, cap, neto


def indicadores(neto, tasa):
    van = npf.npv(tasa, neto)
    tir = npf.irr(neto)
    acum, s = [], 0
    for x in neto:
        s += x
        acum.append(s)
    prc = None
    for t in range(1, len(acum)):
        if acum[t - 1] < 0 <= acum[t]:
            prc = (t - 1) + abs(acum[t - 1]) / neto[t]
    return van, tir, acum, prc


for etiqueta, deuda in [("FINANCIERO (con préstamo)", True), ("PURO (sin préstamo)", False)]:
    uai, imp, pea, fco, cap, neto = flujo(deuda)
    van, tir, acum, prc = indicadores(neto, TASA_DESC)
    print(f"\n== 5. Flujo {etiqueta} ==")
    print("UAI", uai[1:])
    print("Impuesto", imp[1:])
    print("PEA", pea[1:])
    print("FCO", fco)
    print("Capitales", cap)
    print("NETO", neto)
    print("Acumulado", acum)
    tir_txt = "no existe (VAN > 0 a cualquier tasa)" if tir != tir else f"{tir*100:.2f}%"
    a = int(prc); m = (prc - a) * 12; d = (m - int(m)) * 30
    print(f"VAN(13%) = {van:,.0f}  TIR = {tir_txt}  PRC = {prc:.2f} años "
          f"({a} años, {int(m)} meses, {int(d)} días)")
    print("   VAN a 5%, 50%, 200%:", [round(npf.npv(x, neto)) for x in (0.05, 0.5, 2.0)])
    # Alternativa: tratar 13% como real y descontar flujos nominales con Fisher
    tasa_nom = (1 + TASA_DESC) * (1 + IPC) - 1
    print(f"   Sensibilidad: VAN a tasa nominal Fisher {tasa_nom*100:.3f}% = {npf.npv(tasa_nom, neto):,.0f}")
