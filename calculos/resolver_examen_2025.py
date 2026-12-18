# Resolución numérica EXAMEN EPI 2025-I (UTEM nuevas carreras), en pesos
# Ejecutar: python -X utf8 calculos/resolver_examen_2025.py [ingreso_año2]
import sys
R = lambda x: int(round(x + 1e-9)) if x >= 0 else -int(round(-x + 1e-9))

def cuota(P, i, n):
    return P * i * (1 + i) ** n / ((1 + i) ** n - 1)

def tabla(P, i, n):
    filas = []; s = P; c = cuota(P, i, n)
    for t in range(1, n + 1):
        it = s * i; am = c - it; s -= am
        filas.append((t, s, it, am, c))
    return c, filas

def tir(f, lo=-0.99, hi=1000):
    van = lambda r: sum(x / (1 + r) ** t for t, x in enumerate(f))
    for _ in range(300):
        m = (lo + hi) / 2
        if van(lo) * van(m) <= 0: hi = m
        else: lo = m
    return m

N = 5; T = 0.15; r = 0.09; IVA = 0.19; UF0 = 39990; g = 0.038
nuevos2 = int(sys.argv[1]) if len(sys.argv) > 1 else 1100
nuevos = [500, nuevos2, 800, 800, 800]
UF = [UF0 * (1 + g) ** t for t in range(N + 1)]
print("UF", [round(u, 2) for u in UF])

# Alumnos: cohorte c en su año k: k=1..4 -> N*0,95^(k-1); k=5 -> 10% de los del año 4
coh = []
for c in range(N):
    fila = [0] * N
    for t in range(c, N):
        k = t - c + 1
        if k <= 4: fila[t] = R(nuevos[c] * 0.95 ** (k - 1))
        elif k == 5: fila[t] = R(0.10 * nuevos[c] * 0.95 ** 3)
    coh.append(fila); print(f"cohorte {c+1}", fila)
alum = [sum(coh[c][t] for c in range(N)) for t in range(N)]
print("Total alumnos", alum)
doc = [18] + [R(18 * alum[t] / alum[0]) for t in range(1, N)]
print("Docentes", doc, [18 * alum[t] / alum[0] for t in range(N)])

ing = [R(alum[t] * 90 * UF[t + 1]) for t in range(N)]
emp = [53 * 2200000 * 12] * N
docc = [d * 2800000 * 12 for d in doc]
fijo = [R(0.003 * x) for x in ing]
print("Ingresos", ing); print("Empleados", emp); print("Docentes $", docc); print("Fijo", fijo)

eq_n = 35000000; eq_iva = R(eq_n * IVA); eq_b = eq_n + eq_iva
vr = R(0.10 * eq_n); dep = R((eq_n - vr) / 5); vl = eq_n - dep * 5
print("Equipo neto", eq_n, "IVA", eq_iva, "bruto", eq_b, "VR", vr, "dep", dep, "VL", vl, "G/P", vr - vl)
ct0 = R(9000 * UF0); ct3 = R(9000 * 0.35 * UF[3])
print("CT0", ct0, "CT año 3 (3.150 UF x UF3)", ct3)
P1 = eq_b + ct0
c1, f1 = tabla(P1, 0.018, 5)
print(f"Crédito CORFO {P1} cuota {c1:.2f}")
for f in f1: print(f"  {f[0]} saldo={R(f[1])} int={R(f[2])} amort={R(f[3])} cuota={R(f[4])}")
c2, f2 = tabla(ct3, 0.06, 2)
print(f"Crédito banco {ct3} cuota {c2:.2f}")
for f in f2: print(f"  {f[0]+3} saldo={R(f[1])} int={R(f[2])} amort={R(f[3])} cuota={R(f[4])}")
inte = [R(f[2]) for f in f1]; amo = [R(f[3]) for f in f1]
inte[3] += R(f2[0][2]); inte[4] += R(f2[1][2]); amo2 = [0, 0, 0, R(f2[0][3]), R(f2[1][3])]
print("Intereses total", inte, "amort CORFO", amo, "amort banco", amo2)

pea = 0; fco = []
for t in range(N):
    uai = ing[t] - emp[t] - docc[t] - fijo[t] - inte[t] - dep + pea
    imp = -R(uai * T) if uai > 0 else 0
    udi = uai + imp; op = udi + dep - pea
    print(f"año {t+1}: costos={emp[t]+docc[t]+fijo[t]} PEA={pea} UAI={uai} imp={imp} UDI={udi} FCO={op}")
    fco.append(op); pea = uai if uai < 0 else 0
fcc = [P1 - eq_n - eq_iva - ct0, eq_iva, 0, ct3 - ct3, 0, 0]
for t in range(N): fcc[t + 1] -= amo[t] + amo2[t]
fcc[5] += vr + ct0 + ct3
print("FCC", fcc)
fcn = [fcc[0]] + [fco[t] + fcc[t + 1] for t in range(N)]
print("FCN", fcn)
van = 0
for t, x in enumerate(fcn):
    fa = 1 / (1 + r) ** t; v = x * fa; van += v
    print(f"  t={t} FCN={x} 1,09^t={(1+r)**t:.6f} VA={v:.0f}")
print(f"VAN={van:.0f}")
print(f"TIR={tir(fcn)*100:.2f}%" if fcn[0] < 0 else f"TIR (desde año 1, FCN0=0)={tir(fcn[1:])*100:.2f}%")
s = 0; ac = []
for x in fcn: s += x; ac.append(s)
print("Acum", ac)
