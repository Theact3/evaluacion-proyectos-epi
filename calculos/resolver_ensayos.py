# Pautas numéricas de los ensayos de práctica (mismo método del profe)
import math
from resolver_pruebas import R, cuota, tabla, show, tir, prc
print("\n\n######## ENSAYO A ########")
UF0, inf = 42000, 0.035
UF3 = UF0 * (1 + inf) ** 3; print("UF año 3 =", round(UF3, 2))
ter_n = 15000 * UF0 / 1000; ter_b = ter_n * 1.19
ed_n = 12000 * UF0 / 1000; ed_b = ed_n * 1.19
eq_b = 60000; eq_n = eq_b / 1.19
am_b = 4000 * UF3 / 1000; am_n = am_b / 1.19
CT = 50000; ct_fin = CT * 0.60
for k, v in dict(ter_n=ter_n, ter_b=ter_b, ed_n=ed_n, ed_b=ed_b, eq_n=eq_n, eq_b=eq_b, am_b=am_b, am_n=am_n).items(): print(k, R(v))
fin = R(ter_b) + R(ed_b) + R(eq_b) + R(ct_fin)
print("Recursos a financiar =", fin, "propio 30% =", R(fin * .3), "préstamo =", R(fin * .7))
P = R(fin * .7)
c, f = tabla(P, 0.06 / 2, 8); show("Crédito 1: 6% anual cap. semestral, 4 años (8 semestres) sin gracia", P, f)
anual_i = [R(f[k][2] + f[k+1][2]) for k in (0, 2, 4, 6)]; anual_a = [R(f[k][3] + f[k+1][3]) for k in (0, 2, 4, 6)]
print("Intereses por año", anual_i, "Amortización por año", anual_a)
c2, f2 = tabla(R(am_b), 0.05, 3, 1); show("Crédito 2: ampliación 5% anual 3 años 1 gracia (años 4-6)", R(am_b), f2)
def act(n, neto, vida, pct, uso):
    vr = neto * pct; dep = (neto - vr) / vida; vl = neto - dep * min(uso, vida)
    print(f"{n:12s} neto={R(neto)} VR={R(vr)} dep={R(dep)} uso={uso} VL={R(vl)} G/P={R(vr)-R(vl)}")
print(f"Terreno      neto={R(ter_n)} VR={R(ter_n*1.6)} VL={R(ter_n)} G/P={R(ter_n*1.6)-R(ter_n)}")
act("Edificio", R(ed_n), 40, .5, 6); act("Equipos", R(eq_n), 5, .3, 6); act("Ampliación", R(am_n), 20, .4, 3)

print("\n-- Ensayo A P2: notebook --")
precio = 1800000
print("X: total", 12 * 172000, "interés", 12 * 172000 - precio)
cy = cuota(precio, .02, 12); print("Y: cuota", round(cy), "total", round(cy * 12), "interés", round(cy * 12 - precio))
s3 = precio * 1.02 ** 3; cz = cuota(s3, .02, 9); print("Z: saldo tras gracia", round(s3), "cuota", round(cz), "total", round(cz * 9), "interés", round(cz * 9 - precio))
print("TEA 24% cap mensual =", round(((1 + .02) ** 12 - 1) * 100, 4), "%")
# tasa implícita de X
lo, hi = 0.0001, 0.2
for _ in range(200):
    m = (lo + hi) / 2
    if cuota(precio, m, 12) > 172000: hi = m
    else: lo = m
print("X tasa mensual implícita =", round(m * 100, 4), "% ; TEA =", round(((1 + m) ** 12 - 1) * 100, 2), "%")

print("\n\n######## ENSAYO B ########")
UF, USD, tax, r = 42000, 950, 0.27, 0.12
srv_n = R(6 * 2000 * USD / 1000); srv_b = R(srv_n * 1.19)
hab_n = 20000; hab_b = R(hab_n * 1.19)
neto = srv_n + hab_n; bruto = srv_b + hab_b; iva = bruto - neto
vr_s = R(srv_n * .25); dep_s = R((srv_n - vr_s) / 6); vl_s = srv_n - dep_s * 4
vr_h = 0; dep_h = R(hab_n / 10); vl_h = hab_n - dep_h * 4
gp = (vr_s - vl_s) + (vr_h - vl_h); dep = dep_s + dep_h
print(f"Servidores neto {srv_n} bruto {srv_b} VR {vr_s} dep {dep_s} VL {vl_s} G/P {vr_s-vl_s}")
print(f"Habilitación neto {hab_n} bruto {hab_b} VR {vr_h} dep {dep_h} VL {vl_h} G/P {vr_h-vl_h}")
print(f"Neto {neto} IVA {iva} Bruto {bruto}")
P = R(bruto * .6); propio_inv = bruto - P; CT = R(neto * .3)
print("Préstamo 60% bruto =", P, " propio =", propio_inv, " CT =", CT)
c, f = tabla(P, .06, 4, 1); show("Préstamo 6% 4 años 1 gracia", P, f)
inter = [R(x[2]) for x in f]; amort = [R(x[3]) for x in f]
ing = [R(700 * UF * 12 / 1000)] + [R(700 * 1.5 * UF * 12 / 1000)] * 3
dev = 12 * 1500000 * 12 / 1000; jef = 2 * 2800000 * 12 / 1000; arr = 4000000 * 12 / 1000; cf = R(80 * UF * 12 / 1000)
costos = dev + jef + arr + cf
print("Ingresos", ing, "Costos", dev, jef, arr, cf, "total", costos)
prev = 0; FO = []
print("año | UAI | imp | UDI | FO")
for t in range(4):
    pea = prev if prev < 0 else 0; g = gp if t == 3 else 0
    uai = ing[t] - costos - inter[t] - dep + pea + g
    imp = -R(uai * tax) if uai > 0 else 0
    udi = uai + imp; fo = udi + dep - pea - g; FO.append(fo); prev = uai
    print(t + 1, "| pea", pea, "| g/p", g, "| UAI", R(uai), "| imp", imp, "| UDI", R(udi), "| FO", R(fo))
FK = [P - neto - iva - CT, iva - amort[0], -amort[1], -amort[2], -amort[3] + vr_s + vr_h + CT]
FCN = [FK[0]] + [FO[t] + FK[t + 1] for t in range(4)]
van = sum(x / (1 + r) ** t for t, x in enumerate(FCN))
print("Flujo capitales", FK); print("FCN", [R(x) for x in FCN])
acc = 0; print("Acum", [R(acc := acc + x) for x in FCN])
print(f"VAN(12%)={R(van)} TIR={tir(FCN)*100:.2f}% PRC={prc(FCN):.4f}")

print("\n-- Ejercicios cortos --")
print("1) VF simple 2.000.000, 1,5% mensual, 18 meses =", 2000000 * (1 + .015 * 18))
print("2) VF compuesto mismo =", round(2000000 * 1.015 ** 18))
print("3) TEA 12% cap trimestral =", round((1.03 ** 4 - 1) * 100, 4))
print("4) Fisher nominal 9%, IPC 4% → real =", round((1.09 / 1.04 - 1) * 100, 4), "% (aprox 5%)")
print("5) n para triplicar al 7% =", round(math.log(3) / math.log(1.07), 4))
fl = [-10000, 2500, 3500, 4000, 5000]
print("6) VAN 10% =", round(sum(x / 1.1 ** t for t, x in enumerate(fl)), 2), " TIR =", round(tir(fl) * 100, 2), "% PRC =", round(prc(fl), 4))
print("7) cuota 5.000.000 a 1,2% mensual 36 meses =", round(cuota(5000000, .012, 36)))
