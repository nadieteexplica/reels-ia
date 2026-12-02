# -*- coding: utf-8 -*-
"""Arte del Ep. 18 (la grúa que gira sola de noche) en laboratorio nocturno, el estilo del beat v5 aprobado.

La grúa torre es 3D de verdad (puntos en metros, proyectados con K.Cam3D): así, cuando gira, la pluma se acorta
y se alarga como en la vida real. Celosía de acero clara con luz cálida y borde frío; energía oro sólo en lo que
importa (el freno, la flecha de giro). Todo en coordenadas de pantalla 1080×1920 (la cámara del Lienzo las mueve).
"""
import math
import os
import sys

import numpy as np

RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "..", ".."))
sys.path.insert(0, os.path.join(RAIZ, "studio", "plantilla"))
import kit_explica as K  # noqa: E402

EST = K.ESTILOS["laboratorio_nocturno"]
TINTA, GRIS, ORO, ROJO = K.rgb(EST["tinta"]), K.rgb(EST["gris"]), K.rgb(EST["energia"]), K.rgb(EST["peligro"])
VERDE = K.rgb("#5CD68A")
ACERO_C = (214, 218, 224)        # celosía de la grúa (blanca, con luz)
ACERO_S = (118, 126, 140)        # lado en sombra
CONCRETO = [(0.0, (70, 72, 80)), (0.35, (132, 134, 140)), (0.6, (158, 160, 166)), (1.0, (76, 78, 86))]
ACERO = [(0.0, (72, 76, 86)), (0.3, (176, 182, 192)), (0.45, (226, 230, 236)), (0.7, (124, 130, 140)),
         (1.0, (78, 82, 92))]

# ================================================================================================== cielo y ciudad
_CIELO = {}
NOCHE = [(-4000, (10, 10, 14)), (-200, (18, 18, 24)), (0, (54, 46, 58)), (60, (40, 36, 56)), (260, (24, 26, 44)),
         (700, (14, 17, 30)), (2600, (8, 10, 18))]


def cielo_noche(horizonte, w=K.ANCHO, h=K.ALTO):
    """Cielo de noche: cenit casi negro → bruma tibia de la ciudad en el horizonte, con estrellas quietas."""
    clave = int(round(horizonte / 4))
    if clave in _CIELO:
        return _CIELO[clave].copy()
    q = 4
    yy, xx = np.mgrid[0:h // q, 0:w // q].astype(np.float32) * q
    d = horizonte - yy
    pos = np.array([c[0] for c in NOCHE], np.float32)
    cols = np.array([c[1] for c in NOCHE], np.float32)
    arr = np.stack([np.interp(d, pos, cols[:, k]) for k in range(3)], -1)
    r = np.hypot((xx - 0.22 * w) / h, (yy - horizonte) / h * 1.8)
    arr += np.array((40, 26, 12), np.float32) * np.exp(-(r / 0.5) ** 2)[..., None]
    rng = np.random.default_rng(4)
    for _ in range(90):                                       # estrellas fijas (en el cielo, no en la bruma)
        x, y = int(rng.uniform(0, w // q)), int(rng.uniform(0, max(1, (horizonte - 300) // q)))
        if 0 <= y < h // q:
            arr[y, x] += rng.uniform(40, 110)
    im = K._acabar(arr, EST, w, h)
    if len(_CIELO) > 60:
        _CIELO.clear()
    _CIELO[clave] = im
    return im.copy()


def ciudad_noche(L, cam3, semilla=9, alpha=1.0, cam=True):
    """Siluetas de la ciudad en 3 capas (parallax real), ventanas tibias encendidas."""
    bruma = (70, 58, 70)
    for yb, a, k_bruma, edif in K._ciudad(semilla):
        col = K.mezcla((14, 15, 24), bruma, k_bruma * 0.8)
        cv = K.mezcla((255, 196, 120), bruma, k_bruma * 0.5)
        for X, w, alto, ventanas in edif:
            pts = [cam3.pr(X, yb, 0), cam3.pr(X + w, yb, 0), cam3.pr(X + w, yb, alto), cam3.pr(X, yb, alto)]
            if pts[1][0] < -60 or pts[0][0] > 1140:
                continue
            K.poligono(L, pts, col, alpha=alpha, cam=cam)
            sz = max(0.7, cam3.escala(X, yb, 0) * 0.6)
            for wx, wz in ventanas[::2]:
                q = cam3.pr(wx, yb, wz)
                K.poligono(L, [(q[0] - sz, q[1] - sz), (q[0] + sz, q[1] - sz), (q[0] + sz, q[1] + sz), (q[0] - sz, q[1] + sz)],
                           cv, alpha=(0.7 - k_bruma * 0.5) * alpha, cam=cam)


# ================================================================================================== grúa torre 3D
def _v(a, b, k=1.0):
    return (a[0] + b[0] * k, a[1] + b[1] * k, a[2] + b[2] * k)


def _ancho(cam3, p, m, minimo=1.2, maximo=16):
    """Grosor de una barra de m metros en el punto p (px)."""
    return K.clamp(cam3.escala(*p) * m, minimo, maximo)


def _barra(L, cam3, p0, p1, m, color, alpha=1.0, cam=True):
    a, b = cam3.pr(*p0), cam3.pr(*p1)
    K.linea(L, [a, b], color, _ancho(cam3, p0, m), alpha=alpha, cam=cam, puntas=False)


def _barra_e(L, cam3, p0, p1, m, alpha=1.0, cam=True):
    a, b = cam3.pr(*p0), cam3.pr(*p1)
    K.linea(L, [a, b], capa="energia", ancho=_ancho(cam3, p0, m), alpha=alpha, cam=cam, puntas=False)


def _tono(direccion, luz=(-0.6, -0.5, 0.62)):
    """Color de una barra según hacia dónde mira (luz cálida arriba a la izquierda)."""
    n = math.sqrt(sum(c * c for c in direccion)) or 1
    k = abs(sum(a * b for a, b in zip(direccion, luz))) / n
    return K.mezcla(ACERO_S, K.luz_clave(ACERO_C, 0.18), 0.35 + 0.65 * k)


def grua(L, cam3, X0=0.0, Y0=0.0, giro=0.0, H=42.0, pluma=50.0, contra=16.0, carro=10.0, gancho=4.0,
         brillo_freno=0.0, brillo_pluma=0.0, luz_roja=True, t=0.0, alpha=1.0, cam=True, detalle=1.0,
         anillo_energia=0.0):
    """Grúa torre de pluma horizontal (como las de las obras). giro en radianes: 0 = la pluma apunta a la derecha
    (de costado a la cámara), π/2 = se aleja de la cámara. Devuelve puntos útiles en pantalla:
    {'punta', 'cabina', 'anillo', 'contrapeso', 'mastil_pie', 'gancho'}."""
    s2 = 1.0                                         # media sección de la torre (2 m de lado)
    paso = 3.0
    pie = (X0, Y0, 0.0)
    # ---------------------------------------------------------------- torre (fija)
    esq = [(-s2, -s2), (s2, -s2), (s2, s2), (-s2, s2)]
    niveles = int(H / paso)
    # zapata de hormigón
    base = [cam3.pr(X0 + x * 3.2, Y0 + y * 3.2, 0) for x, y in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    K.poligono(L, base, (60, 62, 70), alpha=alpha, cam=cam)
    caras = [(0, 1), (1, 2), (2, 3), (3, 0)]
    for (i, j) in caras:
        a, b = esq[i], esq[j]
        nrm = (a[1] + b[1], -(a[0] + b[0]), 0)       # normal aproximada de la cara
        col = _tono((b[0] - a[0], b[1] - a[1], 0.0))
        col_d = K.mezcla(col, (40, 44, 54), 0.35)
        for k in range(niveles):
            z0, z1 = k * paso, (k + 1) * paso
            p_a0, p_b1 = (X0 + a[0], Y0 + a[1], z0), (X0 + b[0], Y0 + b[1], z1)
            p_b0, p_a1 = (X0 + b[0], Y0 + b[1], z0), (X0 + a[0], Y0 + a[1], z1)
            if detalle > 0.5 or k % 2 == 0:
                _barra(L, cam3, p_a0, p_b1, 0.12, col_d, alpha, cam)
                _barra(L, cam3, p_b0, p_a1, 0.12, col_d, alpha * 0.8, cam)
            _barra(L, cam3, p_a1, (X0 + b[0], Y0 + b[1], z1), 0.12, col_d, alpha, cam)
    for x, y in esq:                                   # montantes
        _barra(L, cam3, (X0 + x, Y0 + y, 0), (X0 + x, Y0 + y, H), 0.26, _tono((0, 0, 1)), alpha, cam)
    # ---------------------------------------------------------------- parte giratoria
    c, s = math.cos(giro), math.sin(giro)
    d = (c, s, 0.0)                    # hacia la pluma
    n = (-s, c, 0.0)                   # lateral
    top = (X0, Y0, H)
    zr = H + 1.2                       # altura de la pluma (sobre el anillo)
    # anillo de giro (corona): elipse en 3D
    anillo = [cam3.pr(X0 + 1.6 * math.cos(a), Y0 + 1.6 * math.sin(a), H + 0.4) for a in np.linspace(0, 2 * math.pi, 28)]
    K.poligono(L, anillo, (56, 60, 70), alpha=alpha, cam=cam)
    K.linea(L, anillo, (150, 156, 168), _ancho(cam3, top, 0.18), alpha=alpha, cam=cam)
    if anillo_energia > 0:
        K.linea(L, anillo, capa="energia", ancho=_ancho(cam3, top, 0.35, 3, 20), alpha=anillo_energia * alpha, cam=cam)
    # ---- contrapluma con contrapeso (atrás)
    cw = 1.1
    for lado in (-1, 1):
        p0 = _v(_v(top, n, lado * cw), (0, 0, 1.2))
        p1 = _v(p0, d, -contra)
        _barra(L, cam3, p0, p1, 0.3, _tono(d), alpha, cam)
    # pasarela de la contrapluma
    for k in range(int(contra / 2) + 1):
        q0 = _v(_v(_v(top, n, -cw), (0, 0, 1.2)), d, -k * 2)
        q1 = _v(_v(_v(top, n, cw), (0, 0, 1.2)), d, -k * 2)
        _barra(L, cam3, q0, q1, 0.1, ACERO_S, alpha, cam)
    # contrapeso: bloques de hormigón al final
    cp0 = _v(_v(top, d, -contra + 0.3), (0, 0, 1.2))
    cara = []
    for (u, v, z) in ((-0.0, -1.3, -0.2), (3.2, -1.3, -0.2), (3.2, 1.3, -0.2), (0, 1.3, -0.2)):
        pass
    bloques = []
    for k in range(4):
        u0, u1 = -contra + 0.4 + k * 0.85, -contra + 0.4 + (k + 1) * 0.85 - 0.08
        caja = []
        for (u, v_) in ((u0, -1.3), (u1, -1.3), (u1, 1.3), (u0, 1.3)):
            caja.append(_v(_v(top, d, u), n, v_))
        bloques.append((u0, u1, caja))
    for u0, u1, caja in bloques:
        bajo = [cam3.pr(p[0], p[1], zr - 3.4) for p in caja]
        alto = [cam3.pr(p[0], p[1], zr + 0.2) for p in caja]
        # dos caras visibles: frente (hacia la cámara) y costado
        for i, j in ((0, 1), (1, 2), (2, 3), (3, 0)):
            cara_ = [bajo[i], bajo[j], alto[j], alto[i]]
            K.relleno_gradiente(L, cara_, CONCRETO, alto[i], bajo[j], alpha=alpha, cam=cam)
        K.poligono(L, alto, (150, 152, 158), alpha=alpha, cam=cam)
    pcp = cam3.pr(*_v(_v(top, d, -contra + 2), (0, 0, zr - H - 1.6)))
    # ---- torre de la punta (cabeza en A) y tirantes
    cabeza = (X0, Y0, H + 8.5)
    for lado in (-1, 1):
        _barra(L, cam3, _v(_v(top, n, lado * cw), (0, 0, 1.2)), cabeza, 0.28, _tono((0, 0, 1)), alpha, cam)
        _barra(L, cam3, _v(_v(_v(top, n, lado * cw), (0, 0, 1.2)), d, 2.2), cabeza, 0.2, _tono((0, 0, 1)), alpha, cam)
    _barra(L, cam3, cabeza, _v(_v(top, d, -contra + 1.5), (0, 0, 1.4)), 0.12, ACERO_S, alpha, cam)
    _barra(L, cam3, cabeza, _v(_v(top, d, pluma * 0.62), (0, 0, zr - H + 1.6)), 0.12, ACERO_S, alpha, cam)
    _barra(L, cam3, cabeza, _v(_v(top, d, pluma * 0.30), (0, 0, zr - H + 1.6)), 0.12, ACERO_S, alpha, cam)
    # ---- pluma: celosía triangular (2 cordones abajo, 1 arriba)
    hp, wp = 1.7, 0.85
    col_c = _tono(d)
    col_d = K.mezcla(col_c, (40, 44, 54), 0.3)
    b0 = _v(top, (0, 0, zr - H))
    cordones = [(-wp, 0), (wp, 0), (0, hp)]
    tramos = max(4, int(pluma / (2.5 if detalle > 0.5 else 5)))
    for k in range(tramos):
        u0, u1 = pluma * k / tramos, pluma * (k + 1) / tramos
        P = [[_v(_v(_v(b0, d, u), n, a), (0, 0, z)) for a, z in cordones] for u in (u0, u1)]
        # diagonales en las 3 caras
        for i, j in ((0, 2), (1, 2), (0, 1)):
            _barra(L, cam3, P[0][i], P[1][j], 0.08, col_d, alpha, cam)
            _barra(L, cam3, P[0][i], P[0][j], 0.08, col_d, alpha * 0.8, cam)
    for a, z in cordones:
        p0 = _v(_v(b0, n, a), (0, 0, z))
        _barra(L, cam3, p0, _v(p0, d, pluma), 0.22, col_c, alpha, cam)
        if brillo_pluma > 0:
            _barra_e(L, cam3, p0, _v(p0, d, pluma), 0.22, brillo_pluma * alpha, cam)
    punta = cam3.pr(*_v(b0, d, pluma))
    # ---- cabina (al lado de la torre, bajo la pluma)
    cab0 = _v(_v(_v(top, n, cw + 0.2), d, 0.4), (0, 0, -0.6))
    cab = []
    for (u, v_, z) in ((0, 0, 0), (2.4, 0, 0), (2.4, 1.8, 0), (0, 1.8, 0)):
        cab.append(_v(_v(_v(cab0, d, u), n, v_), (0, 0, z)))
    abajo = [cam3.pr(*p) for p in cab]
    arriba = [cam3.pr(p[0], p[1], p[2] + 2.4) for p in cab]
    for i, j in ((0, 1), (1, 2), (2, 3), (3, 0)):
        K.poligono(L, [abajo[i], abajo[j], arriba[j], arriba[i]], (196, 200, 206), alpha=alpha, cam=cam)
    vid = [cam3.pr(*_v(_v(cab0, d, 2.4), (0, 0, z))) for z in (0.9, 2.2)] + \
          [cam3.pr(*_v(_v(_v(cab0, d, 2.4), n, 1.8), (0, 0, z))) for z in (2.2, 0.9)]
    K.poligono(L, vid, (40, 56, 72), alpha=alpha, cam=cam)
    pcab = cam3.pr(*_v(cab0, (0, 0, 1.2)))
    # ---- carro + gancho (subido: posición fuera de servicio)
    pc = _v(b0, d, carro)
    pc_s = cam3.pr(*pc)
    car = [cam3.pr(*_v(_v(pc, d, a), n, b)) for a, b in ((-0.8, -0.9), (0.8, -0.9), (0.8, 0.9), (-0.8, 0.9))]
    K.poligono(L, car, (90, 96, 108), alpha=alpha, cam=cam)
    pg = _v(pc, (0, 0, -gancho))
    for dx in (-0.25, 0.25):
        _barra(L, cam3, _v(pc, n, dx), _v(pg, n, dx), 0.05, (170, 176, 186), alpha, cam)
    pg_s = cam3.pr(*pg)
    r = cam3.escala(*pg) * 0.5
    K.poligono(L, K.elipse_pts(pg_s[0], pg_s[1] + r, r * 0.8, r * 1.2, n=16), ORO if False else (226, 180, 40), alpha=alpha,
               cam=cam)
    # gancho: una "J" chica
    K.linea(L, K.elipse_pts(pg_s[0], pg_s[1] + r * 3.0, r * 0.75, r * 0.9, 0, 220, n=12), (60, 64, 72),
            max(1.5, r * 0.35), alpha=alpha, cam=cam)
    # ---- luz roja de aviso a aviones (punta de la cabeza y de la pluma) — parpadea lento
    if luz_roja:
        on = 0.55 + 0.45 * (0.5 + 0.5 * math.sin(t * 2 * math.pi / 1.6))
        for p in (cam3.pr(*cabeza), punta):
            K.circulo(L, p[0], p[1], max(3, cam3.escala(*cabeza) * 0.35), (255, 70, 60), alpha=on * alpha, cam=cam)
            K.brillo_suave(L, p[0], p[1], 40, 40, (255, 60, 50), 0.25 * on * alpha, 10, cam=cam)
    # ---- freno (energía) en el anillo
    if brillo_freno > 0:
        pf = cam3.pr(*_v(_v(top, n, -1.6), (0, 0, 0.5)))
        K.circulo(L, pf[0], pf[1], max(6, cam3.escala(*top) * 0.6), capa="energia", alpha=brillo_freno * alpha, cam=cam)
    return {"punta": punta, "cabina": pcab, "anillo": cam3.pr(*_v(top, (0, 0, 0.4))), "contrapeso": pcp,
            "mastil_pie": cam3.pr(*pie), "gancho": pg_s, "cabeza": cam3.pr(*cabeza), "carro": pc_s,
            "mitad_pluma": cam3.pr(*_v(b0, d, pluma * 0.55))}


# ================================================================================================== viento
def viento(L, t, ang=0.0, fuerza=1.0, zona=(0, 360, 1080, 1500), n=26, semilla=3, alpha=0.6, vel=900):
    """Rayas de viento que cruzan la pantalla (ang en grados, 0 = de izquierda a derecha). Sin cámara."""
    if fuerza <= 0:
        return
    rng = np.random.default_rng(semilla)
    x0, y0, x1, y1 = zona
    a = math.radians(ang)
    ux, uy = math.cos(a), math.sin(a)
    W = (x1 - x0) + 600
    for i in range(n):
        yb = rng.uniform(y0, y1)
        fase = rng.uniform(0, 1)
        lg = rng.uniform(90, 240) * (0.6 + 0.4 * fuerza)
        v = vel * rng.uniform(0.8, 1.25) * (0.5 + 0.5 * fuerza)
        s = ((t * v / W + fase) % 1) * W - 300
        cx, cy = x0 + s, yb
        # rotar alrededor del centro de la zona
        mx, my = (x0 + x1) / 2, (y0 + y1) / 2
        px, py = cx - mx, cy - my
        px, py = mx + px * ux - py * uy, my + px * uy + py * ux
        pts = [(px - ux * lg * (1 - k / 6), py - uy * lg * (1 - k / 6) + math.sin(k + i) * 3) for k in range(7)]
        K.linea(L, pts, (200, 214, 232), 3.2, alpha=alpha * fuerza * (0.4 + 0.6 * rng.uniform()), cam=False)


def flecha_giro(L, cx, cy, rx, ry, a0, a1, p, ancho=10, alpha=1.0, cam=False):
    """Flecha curva (en energía) que dibuja el giro, de a0 a a0+(a1-a0)*p grados."""
    if p <= 0.01:
        return
    a_fin = a0 + (a1 - a0) * p
    pts = K.elipse_pts(cx, cy, rx, ry, min(a0, a_fin), max(a0, a_fin), n=30)
    if a1 < a0:
        pts = pts[::-1]
    K.linea(L, pts, capa="energia", ancho=ancho, alpha=alpha, cam=cam)
    (x1, y1), (x2, y2) = pts[-2], pts[-1]
    ang = math.atan2(y2 - y1, x2 - x1)
    tam = ancho * 2.6
    cabeza = [(x2 + math.cos(ang) * tam, y2 + math.sin(ang) * tam),
              (x2 + math.cos(ang + 2.4) * tam, y2 + math.sin(ang + 2.4) * tam),
              (x2 + math.cos(ang - 2.4) * tam, y2 + math.sin(ang - 2.4) * tam)]
    K.poligono(L, cabeza, capa="energia", alpha=alpha, cam=cam)


# ================================================================================================== veleta
def veleta(L, cx, cy, tam, giro, alpha=1.0, cam=True, brillo=0.0):
    """Veleta de techo vista de frente-arriba: poste, cruz N-S-E-O fija y una flecha con cola que gira (giro en rad,
    0 = la cola a la derecha). La flecha se acorta en perspectiva cuando apunta hacia la cámara."""
    K.linea(L, [(cx, cy), (cx, cy + tam * 1.4)], (70, 74, 84), tam * 0.06, alpha=alpha, cam=cam)
    for a, letra in ((0, "E"), (180, "O"), (90, "S"), (270, "N")):
        r = tam * 0.55
        x, y = cx + r * math.cos(math.radians(a)), cy + tam * 0.45 + r * 0.32 * math.sin(math.radians(a))
        K.linea(L, [(cx, cy + tam * 0.45), (x, y)], (96, 100, 110), tam * 0.025, alpha=alpha, cam=cam)
    c, s = math.cos(giro), math.sin(giro) * 0.32
    def P(u, v):
        return (cx + u * c * tam - v * 0, cy + u * s * tam + v * tam)
    # cola (placa grande) a +u, punta de flecha a -u
    cola = [P(0.25, -0.02), P(0.78, -0.22), P(0.78, 0.16), P(0.25, 0.04)]
    K.relleno_gradiente(L, cola, ACERO, cola[1], cola[2], alpha=alpha, cam=cam)
    K.linea(L, [P(-0.7, 0.0), P(0.3, 0.0)], (190, 196, 206), tam * 0.05, alpha=alpha, cam=cam)
    pun = [P(-0.82, 0.0), P(-0.6, -0.1), P(-0.6, 0.1)]
    K.poligono(L, pun, (220, 224, 230), alpha=alpha, cam=cam)
    if brillo > 0:
        K.linea(L, cola + [cola[0]], capa="energia", ancho=tam * 0.03, alpha=brillo * alpha, cam=cam)
    K.circulo(L, cx, cy, tam * 0.05, (60, 64, 72), alpha=alpha, cam=cam)


def x_roja(L, cx, cy, tam, p, alpha=1.0):
    K.x_roja(L, cx, cy, tam, p)


def check(L, cx, cy, tam, p, alpha=1.0):
    if p <= 0:
        return
    pts = [(cx - tam * 0.45, cy), (cx - tam * 0.12, cy + tam * 0.32), (cx + tam * 0.5, cy - tam * 0.38)]
    k = K.clamp(p)
    for col, w in (((10, 14, 22), tam * 0.30), (VERDE, tam * 0.19)):
        seg = [(pts[0], pts[1]), (pts[1], pts[2])]
        lg = [math.dist(*s_) for s_ in seg]
        obj = sum(lg) * k
        tot, acc = [pts[0]], 0
        for (a, b), l_ in zip(seg, lg):
            if acc + l_ >= obj:
                q = (obj - acc) / l_
                tot.append((a[0] + (b[0] - a[0]) * q, a[1] + (b[1] - a[1]) * q))
                break
            tot.append(b)
            acc += l_
        K.linea(L, tot, col, w, alpha=alpha, cam=False)
