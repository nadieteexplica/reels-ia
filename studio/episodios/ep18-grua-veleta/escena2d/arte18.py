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
         anillo_energia=0.0, doblez=0.0, rojo=0.0, vibra=0.0, cabina_vacia=0.0):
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
    _cae = lambda u: -doblez * (u / pluma) ** 2 + vibra * (u / pluma) * math.sin(t * 23.0)
    _barra(L, cam3, cabeza, _v(_v(top, d, pluma * 0.62), (0, 0, zr - H + 1.6 + _cae(pluma * 0.62))), 0.12, ACERO_S, alpha, cam)
    _barra(L, cam3, cabeza, _v(_v(top, d, pluma * 0.30), (0, 0, zr - H + 1.6 + _cae(pluma * 0.30))), 0.12, ACERO_S, alpha, cam)
    # ---- pluma: celosía triangular (2 cordones abajo, 1 arriba)
    hp, wp = 1.7, 0.85
    col_c = _tono(d)
    col_d = K.mezcla(col_c, (40, 44, 54), 0.3)
    b0 = _v(top, (0, 0, zr - H))
    cordones = [(-wp, 0), (wp, 0), (0, hp)]
    tramos = max(4, int(pluma / (2.5 if detalle > 0.5 else 5)))
    def cae(u):                       # la pluma se dobla hacia abajo (doblez = metros que baja la punta) y vibra
        k = u / pluma
        return -doblez * k * k + vibra * k * math.sin(t * 23.0)

    col_c = K.mezcla(col_c, ROJO, rojo * 0.85)
    col_d = K.mezcla(col_d, ROJO, rojo * 0.7)
    for k in range(tramos):
        u0, u1 = pluma * k / tramos, pluma * (k + 1) / tramos
        P = [[_v(_v(_v(b0, d, u), n, a), (0, 0, z + cae(u))) for a, z in cordones] for u in (u0, u1)]
        # diagonales en las 3 caras
        for i, j in ((0, 2), (1, 2), (0, 1)):
            _barra(L, cam3, P[0][i], P[1][j], 0.08, col_d, alpha, cam)
            _barra(L, cam3, P[0][i], P[0][j], 0.08, col_d, alpha * 0.8, cam)
    for a, z in cordones:
        p0 = _v(_v(b0, n, a), (0, 0, z))
        pts = [cam3.pr(*_v(_v(p0, d, u), (0, 0, cae(u)))) for u in np.linspace(0, pluma, 9)]
        K.linea(L, pts, col_c, _ancho(cam3, p0, 0.22), alpha=alpha, cam=cam, puntas=False)
        if brillo_pluma > 0:
            K.linea(L, pts, capa="energia", ancho=_ancho(cam3, p0, 0.22), alpha=brillo_pluma * alpha, cam=cam, puntas=False)
    punta = cam3.pr(*_v(_v(b0, d, pluma), (0, 0, cae(pluma))))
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
    if cabina_vacia > 0:                              # vidrio iluminado por dentro: se ve que no hay nadie
        K.poligono(L, vid, (150, 170, 186), alpha=0.55 * cabina_vacia * alpha, cam=cam)
    pcab = cam3.pr(*_v(cab0, (0, 0, 1.2)))
    # ---- carro + gancho (subido: posición fuera de servicio)
    pc = _v(_v(b0, d, carro), (0, 0, cae(carro)))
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
            "mitad_pluma": cam3.pr(*_v(_v(b0, d, pluma * 0.55), (0, 0, cae(pluma * 0.55)))), "vidrio": vid}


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


# ================================================================================================== primer plano
MADERA = [(0.0, (46, 32, 24)), (0.4, (82, 58, 40)), (0.7, (66, 46, 32)), (1.0, (38, 26, 20))]
SABANA = [(0.0, (120, 124, 136)), (0.5, (168, 172, 182)), (1.0, (112, 116, 128))]


def ventana(L, x0=40, y0=330, x1=1040, y1=1560, alpha=1.0, medio=None):
    """Marco de ventana oscuro en primer plano (sin cámara), con travesaño y cortina a la izquierda. Se dibuja
    ENCIMA del exterior: el marco tapa los bordes."""
    m = 46
    oscuro = (14, 15, 20)
    for caja in ((0, 0, K.ANCHO, y0), (0, y1, K.ANCHO, K.ALTO), (0, 0, x0, K.ALTO), (x1, 0, K.ANCHO, K.ALTO)):
        a, b, c, d = caja
        K.poligono(L, [(a, b), (c, b), (c, d), (a, d)], (10, 11, 15), alpha=alpha, cam=False)
    for (a, b, c, d) in ((x0, y0, x1, y0 + m), (x0, y1 - m, x1, y1), (x0, y0, x0 + m, y1), (x1 - m, y0, x1, y1),
                         ((medio or (x0 + x1) / 2) - m / 2, y0, (medio or (x0 + x1) / 2) + m / 2, y1)):
        K.relleno_gradiente(L, [(a, b), (c, b), (c, d), (a, d)], MADERA, (a, b), (c, b), alpha=alpha, cam=False)
    K.linea(L, [(x0 + m, y0 + m), (x1 - m, y0 + m)], (120, 96, 70), 2, alpha=0.5 * alpha, cam=False)
    # cortina (pliegues) a la izquierda
    for i in range(5):
        xa = x0 - 30 + i * 34
        K.relleno_gradiente(L, [(xa, y0 - 20), (xa + 40, y0 - 20), (xa + 30, y1 + 30), (xa - 10, y1 + 30)],
                            [(0, (30, 34, 52)), (0.5, (52, 58, 84)), (1, (26, 30, 46))], (xa, 0), (xa + 40, 0),
                            alpha=alpha, cam=False)


def almohada(L, cx=540, cy=1760, w=860, h=300, alpha=1.0, respira=0.0):
    """Almohada y borde de la cama abajo, en primer plano (sin cámara): 'mientras duermes'. Rectángulo inflado
    (bordes que se abomban), degradado de arriba abajo, pliegue y sombra."""
    K.relleno_gradiente(L, [(0, cy - 20), (K.ANCHO, cy - 20), (K.ANCHO, K.ALTO), (0, K.ALTO)],
                        [(0, (44, 50, 72)), (0.4, (34, 38, 56)), (1, (20, 22, 34))], (0, cy - 20), (0, K.ALTO),
                        alpha=alpha, cam=False)
    pts = []
    n = 18
    x0, x1, y0, y1 = cx - w / 2, cx + w / 2, cy - h / 2 + respira, cy + h / 2
    for i in range(n + 1):                      # borde de arriba abombado
        u = i / n
        pts.append((x0 + (x1 - x0) * u, y0 - 26 * math.sin(math.pi * u)))
    for i in range(n + 1):                      # lado derecho
        u = i / n
        pts.append((x1 + 20 * math.sin(math.pi * u), y0 + (y1 - y0) * u))
    for i in range(n + 1):
        u = i / n
        pts.append((x1 - (x1 - x0) * u, y1 + 14 * math.sin(math.pi * u)))
    for i in range(n + 1):
        u = i / n
        pts.append((x0 - 20 * math.sin(math.pi * u), y1 - (y1 - y0) * u))
    K.sombra_contacto(L, cx, y1 + 10, w * 0.55, 40, 0.6 * alpha, cam=False)
    K.relleno_gradiente(L, pts, [(0, (214, 216, 224)), (0.35, (186, 190, 202)), (1, (104, 108, 124))],
                        (cx, y0 - 26), (cx, y1 + 14), alpha=alpha, cam=False)
    K.linea(L, pts[:n + 1], (236, 238, 244), 3, alpha=0.6 * alpha, cam=False)
    K.linea(L, [(cx - w * 0.3, y0 + h * 0.35), (cx - w * 0.05, y0 + h * 0.45), (cx + w * 0.2, y0 + h * 0.38)],
            (120, 124, 140), 4, alpha=0.7 * alpha, cam=False)


# ================================================================================================== vista desde arriba
def grua_planta(L, cx, cy, esc, giro, alpha=1.0, pluma=50.0, contra=16.0, rojo=0.0, cam=True, brillo_pluma=0.0,
                ancho=2.6):
    """La grúa vista desde arriba (planta): torre cuadrada al centro, pluma larga (giro en rad, 0 = a la derecha),
    contrapluma corta con el contrapeso. esc = px por metro; ancho = ancho de la pluma en m (exagerado para el
    celular). La pluma es una banda de acero con celosía, sombra y brillo."""
    c, s = math.cos(giro), math.sin(giro)

    def P(u, v):
        return (cx + (u * c - v * s) * esc, cy + (u * s + v * c) * esc)
    w = ancho / 2
    sx, sy = 10, 16                                   # sombra proyectada sobre el suelo (luz arriba a la izquierda)
    banda = [P(0, -w), P(pluma, -w * 0.55), P(pluma, w * 0.55), P(0, w)]
    contra_b = [P(0, -w), P(-contra, -w), P(-contra, w), P(0, w)]
    for pol in (banda, contra_b):
        K.poligono(L, [(x + sx, y + sy) for x, y in pol], (0, 0, 0), alpha=0.35 * alpha, cam=cam)
    col = K.mezcla(ACERO_C, ROJO, rojo * 0.85)
    stops = [(0, K.mezcla(col, (40, 44, 54), 0.55)), (0.35, col), (0.6, K.mezcla(col, (255, 255, 255), 0.2)),
             (1, K.mezcla(col, (40, 44, 54), 0.6))]
    for pol in (banda, contra_b):
        K.relleno_gradiente(L, pol, stops, P(0, -w), P(0, w), alpha=alpha, cam=cam)
    # celosía (diagonales oscuras) encima
    osc = K.mezcla(col, (30, 32, 40), 0.65)
    paso = 2.5
    for k in range(int(pluma / paso)):
        u0, u1 = k * paso, (k + 1) * paso
        a0, a1 = w * (1 - 0.45 * u0 / pluma), w * (1 - 0.45 * u1 / pluma)
        K.linea(L, [P(u0, -a0 * 0.8), P(u1, a1 * 0.8)], osc, max(2, esc * 0.14), alpha=alpha, cam=cam)
    for k in range(int(contra / paso)):
        u0 = -k * paso
        K.linea(L, [P(u0, -w * 0.8), P(u0 - paso, w * 0.8)], osc, max(2, esc * 0.14), alpha=alpha, cam=cam)
    for v in (-1, 1):
        K.linea(L, [P(0, v * w), P(pluma, v * w * 0.55)], K.mezcla(col, (20, 22, 30), 0.5), max(2, esc * 0.12),
                alpha=alpha, cam=cam)
    caja = [P(-contra + 0.2, -w * 1.2), P(-contra + 4.2, -w * 1.2), P(-contra + 4.2, w * 1.2), P(-contra + 0.2, w * 1.2)]
    K.poligono(L, [(x + sx, y + sy) for x, y in caja], (0, 0, 0), alpha=0.4 * alpha, cam=cam)
    K.relleno_gradiente(L, caja, CONCRETO, caja[0], caja[2], alpha=alpha, cam=cam)
    K.linea(L, caja + [caja[0]], (60, 62, 70), max(2, esc * 0.1), alpha=alpha, cam=cam)
    K.circulo(L, cx, cy, 2.2 * esc, (50, 54, 64), alpha=alpha, cam=cam)
    K.linea(L, K.elipse_pts(cx, cy, 2.2 * esc, 2.2 * esc, n=28), (170, 176, 188), max(2, esc * 0.16), alpha=alpha, cam=cam)
    K.circulo(L, cx, cy, 0.7 * esc, (200, 204, 212), alpha=alpha, cam=cam)
    pp = P(pluma, 0)
    K.circulo(L, pp[0], pp[1], max(4, esc * 0.4), (255, 70, 60), alpha=alpha, cam=cam)
    if brillo_pluma > 0:
        K.linea(L, banda + [banda[0]], capa="energia", ancho=max(3, esc * 0.18), alpha=brillo_pluma * alpha, cam=cam)
    return {"punta": pp, "contrapeso": P(-contra + 2.2, 0), "centro": (cx, cy), "lado": P(pluma * 0.5, w),
            "banda": banda}


# ================================================================================================== utilidades de escena
class CamInclinada:
    """Envuelve una Cam3D e inclina el mundo alrededor del pie de la grúa (ang en rad, + = cae hacia +X):
    'caer la grúa entera' sin reescribir la grúa."""

    def __init__(self, cam3, pivote=(0.0, 0.0, 0.0), ang=0.0, eje="y"):
        self.c, self.p, self.a, self.eje = cam3, pivote, ang, eje
        self.F, self.cx, self.cy = cam3.F, cam3.cx, cam3.cy

    def _rot(self, X, Y, Z):
        px, py, pz = self.p
        x, z = X - px, Z - pz
        ca, sa = math.cos(self.a), math.sin(self.a)
        return (px + x * ca + z * sa, Y, pz - x * sa + z * ca)

    def pr(self, X, Y, Z):
        return self.c.pr(*self._rot(X, Y, Z))

    def escala(self, X, Y, Z):
        return self.c.escala(*self._rot(X, Y, Z))

    def horizonte(self):
        return self.c.horizonte()


def candado(L, cx, cy, tam, abierto, alpha=1.0, rojo=0.0, cam=False):
    """Candado (el freno de giro): cuerpo oro con brillo, arco que sube y gira al abrirse (abierto∈[0,1]).
    rojo>0 lo tiñe de peligro (freno puesto)."""
    if alpha <= 0.003:
        return
    a = K.ease_estado(K.clamp(abierto))
    w, h = tam, tam * 0.78
    # arco
    sube = tam * 0.28 * a
    gira = a * 0.0
    arco = K.elipse_pts(cx, cy - h * 0.5 - sube, w * 0.32, w * 0.42, 180, 360, n=24)
    base_d = (cx + w * 0.32, cy - h * 0.5 - sube)
    arco = arco + [(base_d[0], base_d[1] + tam * 0.18 * (1 - a))]
    col_arco = K.mezcla((196, 200, 210), ROJO, rojo)
    K.linea(L, [(cx - w * 0.32, cy - h * 0.45)] + arco, (20, 22, 30), tam * 0.16, alpha=alpha, cam=cam)
    K.linea(L, [(cx - w * 0.32, cy - h * 0.45)] + arco, col_arco, tam * 0.1, alpha=alpha, cam=cam)
    cuerpo = [(cx - w / 2, cy - h / 2), (cx + w / 2, cy - h / 2), (cx + w / 2, cy + h / 2), (cx - w / 2, cy + h / 2)]
    if rojo > 0.5:
        K.relleno_gradiente(L, cuerpo, [(0, (120, 30, 34)), (0.4, (229, 72, 77)), (1, (110, 26, 30))],
                            cuerpo[0], cuerpo[1], alpha=alpha, cam=cam)
    else:
        K.poligono(L, cuerpo, capa="energia", alpha=alpha, cam=cam)
    K.circulo(L, cx, cy - h * 0.05, tam * 0.09, (30, 24, 16), alpha=alpha, cam=cam)
    K.poligono(L, [(cx - tam * 0.035, cy), (cx + tam * 0.035, cy), (cx + tam * 0.05, cy + h * 0.25),
                   (cx - tam * 0.05, cy + h * 0.25)], (30, 24, 16), alpha=alpha, cam=cam)


def barra_fuerza(L, x, y, alto, valor, t_txt="FUERZA DEL VIENTO", alpha=1.0, rojo=None):
    """Barra vertical HUD (sin cámara) que se llena hasta 'valor'∈[0,1]; roja si valor > 0.75 o rojo=True."""
    if alpha <= 0.003:
        return
    ancho = 70
    K.poligono(L, [(x, y - alto), (x + ancho, y - alto), (x + ancho, y), (x, y)], (16, 18, 24), alpha=0.85 * alpha, cam=False)
    K.linea(L, [(x, y - alto), (x + ancho, y - alto), (x + ancho, y), (x, y), (x, y - alto)], (150, 156, 168), 3,
            alpha=alpha, cam=False)
    v = K.clamp(valor)
    es_rojo = (v > 0.75) if rojo is None else rojo
    lleno = [(x + 8, y - 8 - (alto - 16) * v), (x + ancho - 8, y - 8 - (alto - 16) * v), (x + ancho - 8, y - 8), (x + 8, y - 8)]
    if es_rojo:
        K.poligono(L, lleno, ROJO, alpha=alpha, cam=False)
    else:
        K.poligono(L, lleno, capa="energia", alpha=alpha, cam=False)
    for i, ln in enumerate(t_txt.split()):
        K.texto(L, x + ancho / 2, y + 56 + i * 50, ln, 44, TINTA, "black", anchor="ms", alpha=alpha, trazo=6)


def cartel_en(L, cam3, p0, p1, alto, alpha=1.0, texto_="ARRIENDO", cam=True):
    """Cartel (lona) colgado entre dos puntos 3D, que baja 'alto' metros: más superficie al viento."""
    if alpha <= 0.003:
        return
    a, b = cam3.pr(*p0), cam3.pr(*p1)
    c_, d_ = cam3.pr(p1[0], p1[1], p1[2] - alto), cam3.pr(p0[0], p0[1], p0[2] - alto)
    K.relleno_gradiente(L, [a, b, c_, d_], [(0, (40, 70, 140)), (1, (24, 44, 96))], a, d_, alpha=alpha, cam=cam)
    K.linea(L, [a, b, c_, d_, a], (200, 210, 230), 2, alpha=alpha, cam=cam)
    cx, cy = (a[0] + c_[0]) / 2, (a[1] + c_[1]) / 2
    tam = max(14, abs(c_[1] - a[1]) * 0.35)
    K.texto(L, cx, cy + tam * 0.35, texto_, tam, (236, 240, 248), "black", anchor="ms", alpha=alpha, cam=cam)


def bandera(L, x, y, tam, t, alpha=1.0, cam=True):
    """Bandera que flamea (asta + paño ondulado) en (x, y) de pantalla = punta del asta abajo."""
    if alpha <= 0.003:
        return
    K.linea(L, [(x, y), (x, y - tam * 1.4)], (190, 196, 206), max(2, tam * 0.05), alpha=alpha, cam=cam)
    pts_a, pts_b = [], []
    for i in range(9):
        u = i / 8
        ola = math.sin(u * 5 - t * 9) * tam * 0.08 * u
        pts_a.append((x + u * tam, y - tam * 1.4 + ola))
        pts_b.append((x + u * tam, y - tam * 0.85 + ola))
    K.poligono(L, pts_a + pts_b[::-1], (229, 72, 77), alpha=alpha, cam=cam)


def ficha_incidente(L, x, y, w, h, t, t0, titulo, sello="FRENO SIN SOLTAR", icono="pluma", alpha=1.0):
    """Ficha HUD de un incidente (sin cámara): entra desde abajo, ícono de grúa (pluma doblada o grúa caída) y
    sello rojo que golpea 0,35 s después."""
    if t < t0 or alpha <= 0.003:
        return
    p = K.ease_entrada(K.tramo(t, t0, 0.35))
    yy = y + (1 - p) * 120
    a = alpha * min(1, p * 1.6)
    caja = [(x, yy), (x + w, yy), (x + w, yy + h), (x, yy + h)]
    K.poligono(L, caja, (22, 24, 32), alpha=0.92 * a, cam=False)
    K.linea(L, caja + [caja[0]], ORO, 3, alpha=a, cam=False)
    K.texto(L, x + 26, yy + 64, titulo, 40, TINTA, "black", alpha=a, trazo=4)
    # ícono: la misma grúa en silueta gruesa (torre + pluma doblada / caída / volcada)
    bx, by = x + w * 0.42, yy + h - 78
    col = (214, 218, 226)
    if icono == "pluma":
        K.linea(L, [(bx - 40, by), (bx - 40, by - 140)], col, 16, alpha=a, cam=False)
        K.linea(L, [(bx - 120, by - 140), (bx - 40, by - 140), (bx + 60, by - 120), (bx + 120, by - 50)], col, 13,
                alpha=a, cam=False)
    elif icono == "caida":
        K.linea(L, [(bx - 40, by), (bx - 40, by - 140)], col, 16, alpha=a, cam=False)
        K.linea(L, [(bx - 120, by - 140), (bx - 40, by - 140), (bx - 10, by - 105), (bx + 30, by)], col, 13,
                alpha=a, cam=False)
    else:
        K.linea(L, [(bx - 140, by), (bx + 60, by - 50)], col, 16, alpha=a, cam=False)
        K.linea(L, [(bx + 20, by - 80), (bx + 150, by - 20)], col, 13, alpha=a, cam=False)
    K.linea(L, [(x + 20, by + 8), (x + w - 20, by + 8)], (90, 94, 104), 4, alpha=a, cam=False)
    if t >= t0 + 0.35:
        k = K.ease_aterriza(K.tramo(t, t0 + 0.35, 0.25))
        sx, sy = x + w * 0.5, yy + h - 34
        sz = 38 * (1.6 - 0.6 * k)
        ancho_s = K.medir(sello, sz) + 30
        K.poligono(L, [(sx - ancho_s / 2, sy - sz * 0.9), (sx + ancho_s / 2, sy - sz * 0.9), (sx + ancho_s / 2, sy + sz * 0.45),
                       (sx - ancho_s / 2, sy + sz * 0.45)], (229, 72, 77), alpha=a * 0.9 * min(1, k * 2), cam=False)
        K.texto(L, sx, sy + sz * 0.2, sello, sz, (255, 255, 255), "black", anchor="ms", alpha=a * min(1, k * 2), cam=False)
