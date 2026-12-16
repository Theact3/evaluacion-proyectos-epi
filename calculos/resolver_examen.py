# Resolución numérica EXAMEN EPI 2026-I (método del profe Hidalgo)
# Ejecutar: python -X utf8 calculos/resolver_examen.py
R = lambda x: int(round(x + 1e-9)) if x >= 0 else -int(round(-x + 1e-9))

def cuota(P, i, n):
    return P * i * (1 + i) ** n / ((1 + i) ** n - 1)

def tabla(P, i, n_total, gracia=0):
    """Gracia: el interés se capitaliza; luego n_total-gracia cuotas fijas."""
    filas = []; saldo = P
    for t in range(1, gracia + 1):
        it = saldo * i; saldo += it
        filas.append((t, saldo, it, 0, 0))
    c = cuota(saldo, i, n_total - gracia)
    for t in range(gracia + 1, n_total + 1):
        it = saldo * i; am = c - it; saldo -= am
        filas.append((t, saldo, it, am, c))
    return c, filas

def tir(f, lo=-0.99, hi=10):
    van = lambda r: sum(x / (1 + r) ** t for t, x in enumerate(f))
    for _ in range(200):
        m = (lo + hi) / 2
        if van(lo) * van(m) <= 0: hi = m
        else: lo = m
    return m

print("=" * 25, "PROBLEMA 1: fábrica de sillas (US$)", "=" * 25)
N = 5; T = 0.27; r = 0.09; ipc = 0.034; Q = 5000
precio = [45, 45 * 1.10, 45 * 1.10, 45 * 1.20, 45 * 1.20]
cv_u = [21 * (1 + ipc) ** t for t in range(N)]
ingresos = [Q * p for p in precio]
cv = [Q * c for c in cv_u]
personal = [6 * 500 * 12] * N
fijos = [5000 * 12] * N
print("precio", [round(p, 2) for p in precio])
print("CV unit", [round(c, 2) for c in cv_u])
print("ingresos", [R(x) for x in ingresos]); print("CV", [R(x) for x in cv])

# Activos: (nombre, costo, vida, %VR)
activos = [("Terreno", 80000, None, 1.00), ("Construcción", 50000, 10, 0.30),
           ("Maquinaria", 25000, 5, 0.20), ("Otros AF", 10000, 3, 0.10)]
dep = [0] * N; vr_tot = 0; gp_tot = 0
for nom, c, vida, p in activos:
    vr = c * p
    if vida is None:
        d = 0; vl = c
    else:
        d = (c - vr) / vida
        for t in range(min(vida, N)): dep[t] += d
        vl = c - d * min(vida, N)
    vr_tot += vr; gp_tot += vr - vl
    print(f"{nom:13s} costo={c} vida={vida} VR={R(vr)} dep={R(d)} VL5={R(vl)} G/P={R(vr - vl)}")
print("Dep por año", [R(d) for d in dep], " VR total", R(vr_tot), " G/P total", R(gp_tot))

inversion = sum(a[1] for a in activos)
CT = 10000
prestamo = inversion - 50000
print("Inversión activos", inversion, " CT (propio)", CT, " préstamo", prestamo)
c, filas = tabla(prestamo, 0.12, 5, 1)
interes = [R(f[2]) for f in filas]; amort = [R(f[3]) for f in filas]
print(f"Cuota = {c:.2f}")
for f in filas: print(f"  año {f[0]} saldo={R(f[1])} int={R(f[2])} amort={R(f[3])} cuota={R(f[4])}")
print("  totales int", sum(interes), "amort", sum(amort))

dep = [R(d) for d in dep]
gp = [0, 0, 0, 0, R(gp_tot)]
pea = 0; fco = []; filas_eerr = []
for t in range(N):
    uai = R(ingresos[t]) - R(cv[t]) - personal[t] - fijos[t] - interes[t] - dep[t] + gp[t] + pea
    imp = -R(uai * T) if uai > 0 else 0
    udi = uai + imp
    op = udi + dep[t] - pea - gp[t]
    filas_eerr.append((pea, uai, imp, udi, op))
    fco.append(op)
    pea = uai if uai < 0 else 0
for t, (p, u, i_, ud, op) in enumerate(filas_eerr, 1):
    print(f"año {t}: PEA={p} UAI={u} imp={i_} UDI={ud} FCO={op}")
fcc = [prestamo - inversion - CT] + [-amort[t] for t in range(N)]
fcc[5] += R(vr_tot) + CT
fcn = [fcc[0]] + [fco[t] + fcc[t + 1] for t in range(N)]
print("FCC", fcc); print("FCN", fcn)
van = sum(x / (1 + r) ** t for t, x in enumerate(fcn))
acum = []; s = 0
for x in fcn: s += x; acum.append(s)
print("Acumulado", acum)
print(f"VAN 9% = {van:.0f}   TIR = {tir(fcn)*100:.2f}%   VAN 13% = {sum(x/1.13**t for t,x in enumerate(fcn)):.0f}")
k = max(t for t, a in enumerate(acum) if a < 0)
if k < N:
    prc = k + abs(acum[k]) / fcn[k + 1]
    m = (prc - int(prc)) * 12; d = (m - int(m)) * 30
    print(f"PRC = {prc:.2f} años = {int(prc)} años {int(m)} meses {round(d)} días")
else:
    print("PRC: no se recupera dentro del horizonte")
# Evaluación económica (proyecto puro) para comparar
pea = 0; fco_p = []
for t in range(N):
    uai = R(ingresos[t]) - R(cv[t]) - personal[t] - fijos[t] - dep[t] + gp[t] + pea
    imp = -R(uai * T) if uai > 0 else 0
    fco_p.append(uai + imp + dep[t] - pea - gp[t]); pea = uai if uai < 0 else 0
fp = [-inversion - CT] + fco_p; fp[5] += R(vr_tot) + CT
print("Puro FCN", fp, f"VAN={sum(x/(1+r)**t for t,x in enumerate(fp)):.0f} TIR={tir(fp)*100:.2f}%")

print("\n" + "=" * 25, "PROBLEMA 2: contabilidad (UF)", "=" * 25)
i = 0.15 / 12
c2, f2 = tabla(10000, i, 36, 3)
print(f"i mensual={i}, cuota (33 cuotas) = {c2:.2f}")
anio = f2[:12]; sig = f2[12:24]
int_anio = sum(f[2] for f in anio); amort_anio = sum(f[3] for f in anio); cuotas_anio = sum(f[4] for f in anio)
saldo_dic = anio[-1][1]; amort_cp = sum(f[3] for f in sig)
for f in anio: print(f"  mes {f[0]:2d} saldo={f[1]:.2f} int={f[2]:.2f} amort={f[3]:.2f} cuota={f[4]:.2f}")
print(f"Año 2025: intereses={int_anio:.2f} (capitalizados {sum(f[2] for f in f2[:3]):.2f}) amort={amort_anio:.2f} cuotas pagadas={cuotas_anio:.2f}")
print(f"Saldo 31-dic={saldo_dic:.2f}  porción CP (amort 2026)={amort_cp:.2f}  LP={saldo_dic-amort_cp:.2f}")
ventas = 31929; costo_venta = 0.70 * 20000; remu = 6414; gav = 8000; erp = 28 * 12
dep2 = (25000 - 0.30 * 25000) / 10
mb = ventas - costo_venta
rop = mb - remu - gav - erp - dep2
uai = rop - int_anio
imp = 0.27 * uai if uai > 0 else 0
print(f"Ventas {ventas} CV {costo_venta} MB {mb} remu {remu} GAV {gav} ERP {erp} dep {dep2} ROp {rop:.2f} int {int_anio:.2f} UAI {uai:.2f} imp {imp:.2f} UN {uai-imp:.2f}")
disp = [("Aporte de capital", 20000), ("Préstamo", 10000), ("Compra maquinaria", -25000),
        ("Pago 20% materia prima", -0.20 * 20000), ("Cobro 25% ventas", 0.25 * ventas),
        ("Remuneraciones", -remu), ("Gastos adm. y ventas", -gav), ("Licencias ERP", -erp),
        ("Cuotas préstamo (9)", -cuotas_anio)]
s = 0
for n_, v in disp: s += v; print(f"  {n_:25s} {v:12.2f}  saldo {s:12.2f}")
clientes = 0.75 * ventas; exist = 0.30 * 20000; prov = 0.80 * 20000
AC = s + clientes + exist; AF = 25000 - dep2; AT = AC + AF
imp_pp = imp
PC = prov + amort_cp + imp_pp; PL = saldo_dic - amort_cp; PT = PC + PL
pat = 20000 + uai - imp
print(f"AC={AC:.2f} (disp {s:.2f}, clientes {clientes:.2f}, existencias {exist:.2f}) AF neto={AF:.2f} AT={AT:.2f}")
print(f"PC={PC:.2f} (prov {prov:.2f}, préstamo CP {amort_cp:.2f}, imp {imp_pp:.2f}) PLP={PL:.2f} Patrimonio={pat:.2f}  P+Pat={PT+pat:.2f}")
print(f"Liquidez corriente={AC/PC:.2f}  Prueba ácida={(AC-exist)/PC:.2f}  Endeudamiento (Pas/Pat)={PT/pat:.2f}  Solvencia (AT/PT)={AT/PT:.2f}  Pasivo/AT={PT/AT:.2%}")
