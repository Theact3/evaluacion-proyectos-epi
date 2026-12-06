# Resolución numérica Prueba 1 y Prueba 2 (método del profe Hidalgo)
R = lambda x: int(round(x + 1e-9)) if x >= 0 else -int(round(-x + 1e-9))

def cuota(P, i, n):
    return P * i * (1 + i) ** n / ((1 + i) ** n - 1)

def tabla(P, i, n_total, gracia=0):
    """Gracia: interés se capitaliza; luego n_total-gracia cuotas fijas."""
    filas = []; saldo = P
    for t in range(1, gracia + 1):
        it = saldo * i; saldo += it
        filas.append((t, saldo, it, 0, 0))
    c = cuota(saldo, i, n_total - gracia)
    for t in range(gracia + 1, n_total + 1):
        it = saldo * i; am = c - it; saldo -= am
        filas.append((t, saldo, it, am, c))
    return c, filas

def show(titulo, P, filas):
    print(f"\n{titulo}\n per | saldo | interés | amort | cuota\n   0 | {R(P)}")
    for t, s, it, am, c in filas:
        print(f"{t:4d} | {R(s)} | {R(it)} | {R(am)} | {R(c)}")
    print(" TOT |  | %d | %d | %d" % (R(sum(f[2] for f in filas)), R(sum(f[3] for f in filas)), R(sum(f[4] for f in filas))))

print("="*20, "PRUEBA 1 - P1", "="*20)
UF0, inf, IVA = 42000, 0.041, 0.19
UF2 = UF0 * (1 + inf) ** 2
print("UF año 2 =", round(UF2, 2))
terreno_n = 28000 * UF0 / 1000
edif_n = 8000 * UF0 / 1000; edif_b = edif_n * 1.19
equip_n = 25000; equip_b = equip_n * 1.19
amp_b = 5500 * UF2 / 1000; amp_n = amp_b / 1.19
for k, v in dict(terreno_n=terreno_n, edif_n=edif_n, edif_b=edif_b, equip_n=equip_n, equip_b=equip_b, amp_b=amp_b, amp_n=amp_n).items():
    print(k, R(v))
financiar = R(edif_b) + R(equip_b)
propio = financiar * 0.40; prest = financiar - propio
print("A financiar (edif+equip bruto) =", financiar, " propio 40% =", R(propio), " préstamo =", R(prest))
c1, f1 = tabla(prest, 0.028, 5); show("Crédito 1 CORFO 2,8% 5 cuotas sin gracia (años 1-5)", prest, f1)
c2, f2 = tabla(R(amp_b), 0.038, 4, 1); show("Crédito 2 CORFO ampliación 3,8% 4 años 1 gracia (t=1 → año 3 ... t=4 → año 6)", R(amp_b), f2)

def activo(nombre, neto, vida, vr_pct, años_uso):
    vr = neto * vr_pct
    dep = (neto - vr) / vida
    usado = min(años_uso, vida)
    vl = neto - dep * usado
    print(f"{nombre:14s} neto={R(neto)} vida={vida} VR={R(vr)} dep={R(dep)} años={años_uso} VL={R(vl)} G/P={R(vr-vl)}")
    return R(vr), R(vl)
print("\nDepreciación horizonte 6 años")
print(f"Terreno        neto={R(terreno_n)} VR={R(terreno_n*1.83)} VL={R(terreno_n)} G/P={R(terreno_n*0.83)}")
activo("Edificio", R(edif_n), 30, 0.55, 6)
activo("Equipamiento", equip_n, 4, 0.40, 6)
activo("Ampliación a2", R(amp_n), 15, 0.38, 4)

print("\n", "="*20, "PRUEBA 1 - P2", "="*20)
def hipo(nombre, precio, pie, tasa, m, años, seg):
    cred = precio * (1 - pie); i = tasa / m; n = años * m
    c = cuota(cred, i, n); s = c * seg; ct = c + s
    tot = ct * n
    print(f"{nombre}: pie={precio*pie:.4f} crédito={cred:.4f} i={i:.6f} n={n} cuota={c:.4f} seguro={s:.4f} cuota total={ct:.4f} total pagado={tot:.4f} total propiedad={tot+precio*pie:.4f} intereses={c*n-cred:.4f} seguros totales={s*n:.4f}")
hipo("Banco Estado", 2350, 0.10, 0.048, 12, 30, 0.008)
hipo("Banco Chile ", 2350, 0.15, 0.052, 6, 30, 0.006)

print("\n", "="*20, "PRUEBA 2", "="*20)
def tir(fl):
    lo, hi = -0.99, 10
    f = lambda r: sum(x / (1 + r) ** t for t, x in enumerate(fl))
    if f(lo) * f(hi) > 0: return None
    for _ in range(200):
        mid = (lo + hi) / 2
        if f(lo) * f(mid) <= 0: hi = mid
        else: lo = mid
    return mid
def prc(fl):
    acc = 0; prev = None
    for t, x in enumerate(fl):
        prev = acc; acc += x
        if acc >= 0 and t > 0 and prev < 0: return (t - 1) + abs(prev) / x
    return None

def prueba2(n_est, factor=2.2, show_all=True):
    UF, USD, tax, r = 42000, 990, 0.27, 0.112
    est_n = R(n_est * 1437 * USD / 1000); est_b = R(est_n * 1.19)
    hab_n = 37000; hab_b = R(hab_n * 1.19)
    neto = est_n + hab_n; bruto = est_b + hab_b; iva = bruto - neto
    vr_e = R(est_n * .2); dep_e = R((est_n - vr_e) / 5); vl_e = vr_e  # vida útil = horizonte: VL = VR
    vr_h = R(hab_n * .05); dep_h = R((hab_n - vr_h) / 10); vl_h = hab_n - dep_h * 5
    gp = (vr_e - vl_e) + (vr_h - vl_h); dep = dep_e + dep_h
    CT = neto
    c, fl = tabla(bruto, 0.04, 4, 1)
    inter = [R(f[2]) for f in fl] + [0]; amort = [R(f[3]) for f in fl] + [0]
    ing = [R(900 * UF * 12 / 1000)] + [R(900 * factor * UF * 12 / 1000)] * 4
    ag = 40 * 1000000 * 12 / 1000; sup = R(5 * 2218000 * 12 / 1000); arr = 120000; cf = R(250 * UF * 12 / 1000)
    costos = ag + sup + arr + cf
    if show_all:
        print(f"Estaciones={n_est}: neto {est_n} bruto {est_b} | VR {vr_e} dep {dep_e} VL {vl_e}")
        print(f"Habilitación: neto {hab_n} bruto {hab_b} | VR {vr_h} dep {dep_h} VL {vl_h} G/P {vr_h-vl_h}")
        print(f"Total neto {neto} IVA {iva} bruto {bruto}; CT {CT}; préstamo {bruto}; cuota {R(c)}")
        show("Préstamo 4% 4 años 1 gracia", bruto, fl)
        print("Ingresos", ing, " costos anuales", costos, "(agentes", ag, "sup", sup, "arriendo", arr, "fijos", cf, ")")
    uai_prev = 0; FO = []; rows = []
    for t in range(5):
        pea = uai_prev if uai_prev < 0 else 0
        g = gp if t == 4 else 0
        uai = ing[t] - costos - inter[t] - dep + pea + g
        imp = -R(uai * tax) if uai > 0 else 0
        udi = uai + imp
        fo = udi + dep - pea - g
        rows.append((ing[t], inter[t], pea, g, uai, imp, udi, fo)); FO.append(fo); uai_prev = uai
    FK = [bruto - neto - iva - CT, iva - amort[0], -amort[1], -amort[2], -amort[3], (vr_e + vr_h) + CT - amort[4]]
    FCN = [FK[0]] + [FO[t] + FK[t + 1] for t in range(5)]
    van = sum(x / (1 + r) ** t for t, x in enumerate(FCN))
    if show_all:
        print("\n año | ingreso | interés | PEA | G/P | UAI | impuesto | UDI | FlujoOper")
        for t, rw in enumerate(rows, 1): print(t, "|", " | ".join(str(R(v)) for v in rw))
        print("Amortizaciones", amort[:4]); print("Flujo capitales", [R(x) for x in FK]); print("FCN", [R(x) for x in FCN])
        acc = 0; ac = []
        for x in FCN: acc += x; ac.append(R(acc))
        print("FCN acumulado", ac)
    t_ = tir(FCN); p = prc(FCN)
    print(f"→ estaciones={n_est} factor={factor}: VAN(11,2%)={R(van)}  TIR={t_*100 if t_ is not None else None:.2f}%  PRC={p}")
    return FCN
prueba2(9)
print("\n--- Sensibilidad ---")
prueba2(13, show_all=False); prueba2(10, show_all=False)
