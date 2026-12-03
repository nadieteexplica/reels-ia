# -*- coding: utf-8 -*-
"""Ep. 18 — La grúa que gira sola de noche (guion C v2b). Laboratorio nocturno, kit_explica (vuelta 3).

Ritmo de la vuelta 3 (beat v5 aprobado): el cambio pasa DENTRO del plano; se corta sólo cuando cambia la idea;
sin barridos con texto; nada quieto > ~1 s. Subtítulos arriba; nada importante sobre y≈430 ni bajo 1580.

Uso:
  .venv/bin/python video.py salida.mp4                 render local con mezcla.wav (o la voz) — ESCALA=0.5 para borrador
  .venv/bin/python video.py --cuadros 0,1.5 carpeta/   cuadros sueltos
  .venv/bin/python video.py carpeta A B                (render-2d.yml) cuadros A..B (1-indexados) en PNG
"""
import json
import math
import os
import subprocess
import sys
import time
from multiprocessing import Pool

AQUI = os.path.dirname(os.path.abspath(__file__))
EP = os.path.dirname(AQUI)
RAIZ = os.path.abspath(os.path.join(EP, "..", "..", ".."))
sys.path.insert(0, AQUI)
sys.path.insert(0, os.path.join(RAIZ, "studio", "plantilla"))
import kit_explica as K  # noqa: E402
import arte18 as A  # noqa: E402

WORDS = json.load(open(os.path.join(EP, "words.json")))
FPS = 30
DUR_VOZ = 44.7
DUR = round(DUR_VOZ + 0.6, 2)
FIN = int(round(DUR * FPS))
VOZ = os.path.join(RAIZ, "out/voz-libre/ep18-grua-veleta/ep18-grua-veleta.wav")
MEZCLA = os.path.join(EP, "mezcla.wav")
EST = A.EST
TINTA, ORO, VERDE, ROJO = A.TINTA, A.ORO, A.VERDE, A.ROJO
CLAVES = ["gira sola", "Nadie", "a propósito", "brazo largo", "detrás de la torre", "veleta", "la punta", "cartel",
          "bandera", "freno", "puesto", "costado", "doblar", "caer", "grúas", "quieta", "obra"]
ee, es, eo, tr = K.ease_entrada, K.ease_salida, K.ease_estado, K.tramo


def w(i):
    return WORDS[i]["s"]


def wp(palabra, desde=0.0):
    """Inicio de la primera palabra que empieza con 'palabra' después de 'desde' (s)."""
    p = palabra.lower().strip("¿?¡!.,:;")
    for x in WORDS:
        if x["s"] >= desde - 1e-6 and x["w"].lower().strip("¿?¡!.,:;").startswith(p):
            return x["s"]
    raise KeyError(palabra)


# ------------------------------------------------------------------ cortes (cada uno = cambio de idea)
C_CORONA = wp("No", 5.0)              # 5,24 no está rota
C_ABAJO = wp("Porque")                # 9,15 el viento empuja el brazo largo
C_PLANTA = wp("Y", 12.0)              # 12,10 lo lleva hasta dejarlo detrás
C_CARTEL = wp("Por", 21.0)            # 21,18 por eso no le puedes colgar…
C_FRENO2 = wp("¿Y", 26.5)             # 26,93 ¿y si el freno se queda puesto?
C_COSTADO = wp("Entonces")            # 28,79
C_DOBLA = wp("Se", 31.4)              # 31,53
C_FICHAS = wp("Y", 34.5)              # 34,74 y ha pasado
C_REMATE = wp("Con", 38.5)            # 38,76
C_LOOP = wp("Mándaselo")              # 42,54
CORTES = [0.0, C_CORONA, C_ABAJO, C_PLANTA, C_CARTEL, C_FRENO2, C_COSTADO, C_DOBLA, C_FICHAS, C_REMATE, C_LOOP, DUR]
_T = [0.0]


def empuje(t):
    """Respiración de cámara por plano (zoom que se frena a la mitad + paneo lento): nunca quieto (qa.py marca
    congelado > 0,5 s) y empieza y termina en 1,0 (sin salto en cortes ni en el loop)."""
    for a, b in zip(CORTES, CORTES[1:]):
        if a <= t < b:
            break
    else:
        a, b = CORTES[-2], CORTES[-1]
    u = (t - a) / max(0.01, b - a)
    amp = min(0.03, 0.006 * (b - a))
    return 1.0 + amp * math.sin(math.pi * u), 10.0 * math.sin(2 * math.pi * u)


class Lienzo(K.Lienzo):
    def camara(self, s=1.0, ancla=(0, 0), destino=None, temblor=(0, 0)):
        f, px = empuje(_T[0])
        b = destino if destino is not None else ancla
        c = (540, 960)
        super().camara(s * f, ancla, ((b[0] - c[0]) * f + c[0] + px, (b[1] - c[1]) * f + c[1]), temblor)


def lienzo(sem, fondo):
    L = Lienzo(EST, semilla=sem, fondo_img=fondo)
    L.camara()
    return L


def sub(L, t, ocultar=()):
    K.subtitulos(L, WORDS, t, CLAVES, ocultar=ocultar)


def pild(L, s, cx, cy, t, t0, t1=None, tam=48):
    if t < t0:
        return
    p = ee(tr(t, t0, 0.3))
    a = min(1, p * 2) * (1 - es(tr(t, t1, 0.25)) if t1 is not None else 1)
    K.pildora_energia(L, s, cx, cy, tam, alpha=a, pop=0.8 + 0.2 * p)


def rotulo(L, x, y, s, tam=50, color=TINTA, alpha=1.0, anchor="ms"):
    K.texto(L, x, y, s, tam, color, "black", anchor=anchor, alpha=alpha, trazo=6)


def aparece(t, t0, dur=0.3, t1=None, sal=0.25):
    if t < t0:
        return 0.0
    a = ee(tr(t, t0, dur))
    if t1 is not None:
        a *= 1 - es(tr(t, t1, sal))
    return a


def marca_x(L, cx, cy, tam, t, t0):
    if t >= t0:
        K.x_roja(L, cx, cy, tam, tr(t, t0, 0.3))


def marca_ok(L, cx, cy, tam, t, t0, alpha=1.0):
    if t >= t0:
        A.check(L, cx, cy, tam, tr(t, t0, 0.3), alpha=alpha)


# ================================================================================================== E1/E11 ventana
CAM_VENT = dict(Y=-46, Z=14, pitch=24, F=1750, cx=430, cy=1080, X=-2)
VEL = 0.55                               # rad/s de giro con viento (vara relativa: en 0–3 s tiene que pasar algo)
G0 = -0.95                               # giro del cuadro 0: la pluma barre de costado (nunca apunta a cámara)


def giro_ventana(t):
    """Giro de la pluma vista por la ventana. Gira desde el cuadro 0; en 'Nadie' frena y vuelve (el viento cambió);
    en el loop vuelve a girar y en el último cuadro calza con el cuadro 0."""
    t_n = wp("Nadie")
    if t < C_CORONA:
        if t < t_n:
            return G0 + VEL * t
        # frena y vuelve: la velocidad pasa de +VEL a −0,5·VEL en 0,8 s (el viento cambió)
        g0 = G0 + VEL * t_n
        d = t - t_n
        if d <= 0.8:
            return g0 + VEL * d - 1.5 * VEL * d * d / 1.6
        return g0 + VEL * 0.8 - 1.5 * VEL * 0.4 - 0.5 * VEL * (d - 0.8)
    # loop: termina en el mismo ángulo y la misma velocidad que el cuadro 0
    return G0 + VEL * (t - DUR)


def plano_ventana(t, sem, loop=False):
    cam3 = K.Cam3D(**CAM_VENT)
    L = lienzo(sem, A.cielo_noche(cam3.horizonte()))
    # empuje lento hacia la grúa (el marco de la ventana y la almohada van sin cámara: parallax)
    k = ee(tr(t, 0, C_CORONA)) if not loop else 0.0
    L.camara(s=1.0 + 0.10 * k, ancla=(470, 820), destino=(470, 820))
    A.ciudad_noche(L, cam3)
    vacia = aparece(t, wp("gira"), 0.4) if not loop else 1.0
    pts = A.grua(L, cam3, 0, 0, giro_ventana(t), t=t, cabina_vacia=vacia)
    A.viento(L, t, 0, 1.0, zona=(0, 450, 1080, 1450), n=26, alpha=0.75)
    A.ventana(L, x0=36, y0=210, x1=1044, y1=1520, medio=940)
    A.almohada(L, cy=1720, respira=6 * math.sin(t * 1.4))
    # cabina vacía: etiqueta que sale del vidrio
    if not loop and t >= wp("gira"):
        vx = sum(p[0] for p in pts["vidrio"]) / 4
        vy = sum(p[1] for p in pts["vidrio"]) / 4
        K.etiqueta(L, "CABINA: VACÍA", (vx, vy), (420, 1250), t, wp("gira"), C_CORONA - 0.2, tam=52, lado="izq")
    # flecha curva de giro alrededor de la cabeza desde el cuadro 0 (se ve que GIRA aunque el cuadro esté quieto);
    # sin píldora: el "nadie la maneja" lo dice la voz (vara relativa: la píldora soltaba el remate antes)
    cb = pts["cabeza"]
    sentido = 1 if (loop or t < wp("Nadie") + 0.4) else -1
    fase = (t * 0.9) % 1.0
    a0 = 200 if sentido > 0 else 340
    A.flecha_giro(L, cb[0], cb[1] + 40, 230, 60, a0, a0 + sentido * 140, 0.55 + 0.45 * fase, ancho=9,
                  alpha=0.9 if not loop else 1.0, cam=True)
    sub(L, t)
    return L


# ================================================================================================== E2/E6 la corona
def cam_corona(t, t0):
    k = eo(tr(t, t0, 1.6))
    return K.Cam3D(Y=-40 + 3 * k, Z=30, pitch=16, F=1500 + 120 * k, cx=520, cy=1000, X=-2)


def plano_corona(t, sem, segunda=False):
    t0 = C_FRENO2 if segunda else C_CORONA
    cam3 = cam_corona(t, t0)
    L = lienzo(sem, A.cielo_noche(cam3.horizonte()))
    if segunda:
        g = 0.12 + 0.12 * math.sin((t - t0) * 1.2) * (1 - eo(tr(t, wp("puesto", 27), 0.3)))
    else:
        g = 0.12 - 0.30 * eo(tr(t, wp("freno"), 1.6)) - 0.12 * max(0, t - wp("¿Por")) if t >= wp("freno") else 0.12 + 0.03 * math.sin(t * 2)
    pts = A.grua(L, cam3, 0, 0, g, t=t, anillo_energia=(aparece(t, wp("freno"), 0.3) if not segunda else 0.0),
                 rojo=(0.0 if not segunda else 0.0))
    A.viento(L, t, 0, 0.6, zona=(0, 450, 1080, 1500), n=14, alpha=0.45)
    ax, ay = pts["anillo"]
    cx, cy = 300, 1260
    if not segunda:
        # ¿ROTA? → ✗ ; candado que se abre en 'freno' ; ✓ a propósito
        a_r = aparece(t, wp("rota"), 0.25, wp("freno") - 0.1)
        if a_r > 0:
            rotulo(L, 740, 1300, "¿ROTA?", 64, alpha=a_r)
            marca_x(L, 740, 1278, 120, t, wp("soltaron"))
        abierto = eo(tr(t, wp("freno"), 0.35))
        a_c = aparece(t, wp("No", 5.0) + 0.1, 0.3)
        K.linea(L, [(cx, cy - 70), (ax, ay)], ORO, 3, alpha=0.6 * a_c, cam=False)
        A.candado(L, cx, cy, 150, abierto, alpha=a_c)
        if t >= wp("freno"):
            rotulo(L, cx, cy + 150, "FRENO DE GIRO", 46, alpha=aparece(t, wp("freno"), 0.3))
            pild(L, "SUELTO", cx, cy + 215, t, wp("freno") + 0.15, tam=46)
        marca_ok(L, 740, 1290, 110, t, wp("propósito"))
        if t >= wp("propósito"):
            rotulo(L, 740, 1420, "A PROPÓSITO", 50, alpha=aparece(t, wp("propósito"), 0.3))
        if t >= wp("¿Por"):
            A.flecha_giro(L, ax, ay + 10, 260, 70, 200, 340, ee(tr(t, wp("¿Por"), 0.6)), ancho=9)
    else:
        cerrado = eo(tr(t, wp("freno", 27), 0.3))
        T_ROJO = 28.42                                 # hueco tras "puesto?" (el golpe suena ahí)
        rojo = eo(tr(t, T_ROJO, 0.2))
        a_c = 1.0
        K.linea(L, [(cx, cy - 70), (ax, ay)], ROJO if rojo > 0.5 else ORO, 3, alpha=0.6, cam=False)
        A.candado(L, cx, cy, 150, 1 - cerrado, alpha=a_c, rojo=rojo)
        if t >= T_ROJO:
            K.texto(L, cx, cy + 160, "FRENO PUESTO", 54, ROJO, "black", anchor="ms", alpha=aparece(t, T_ROJO, 0.2),
                    trazo=6)
            K.brillo_golpe(L, ax, ay, t - T_ROJO, 140, 60, 6)
    sub(L, t)
    return L


# ================================================================================================== E3/E5/E8 desde abajo
CAM_ABAJO = dict(Y=-62, Z=3, pitch=26, F=1900, cx=380, cy=1000)


def flechas_viento(L, pts_lista, t, t0, largo=150, ancho=12, alpha=1.0, rojo=False):
    """Flechas de fuerza del viento que empujan (desde abajo-izquierda) a los puntos dados."""
    for i, (x, y) in enumerate(pts_lista):
        p = ee(tr(t, t0 + 0.06 * i, 0.35))
        if p <= 0:
            continue
        lat = 8 * math.sin(t * 6 + i)
        x0, y0 = x - largo * 0.75 + lat, y + largo * 0.75
        xe, ye = x0 + (x - x0) * p * 0.88, y0 + (y - y0) * p * 0.88
        if rojo:
            K.linea(L, [(x0, y0), (xe, ye)], ROJO, ancho, alpha=alpha, cam=False)
        else:
            K.linea(L, [(x0, y0), (xe, ye)], capa="energia", ancho=ancho, alpha=alpha, cam=False)
        ang = math.atan2(ye - y0, xe - x0)
        tam = ancho * 2.4
        cab = [(xe + math.cos(ang) * tam, ye + math.sin(ang) * tam), (xe + math.cos(ang + 2.4) * tam, ye + math.sin(ang + 2.4) * tam),
               (xe + math.cos(ang - 2.4) * tam, ye + math.sin(ang - 2.4) * tam)]
        if rojo:
            K.poligono(L, cab, ROJO, alpha=alpha, cam=False)
        else:
            K.poligono(L, cab, capa="energia", alpha=alpha, cam=False)


def puntos_pluma(cam3, giro, desde, hasta, n, z=44.2, pluma=50.0):
    c, s = math.cos(giro), math.sin(giro)
    return [cam3.pr(c * u, s * u, z) for u in [desde + (hasta - desde) * k / max(1, n - 1) for k in range(n)]]


def plano_abajo(t, sem):
    """E3: el viento empuja más el brazo largo que el corto (9,15–12,10)."""
    cam3 = K.Cam3D(**CAM_ABAJO)
    L = lienzo(sem, A.cielo_noche(cam3.horizonte()))
    A.ciudad_noche(L, cam3)
    g = 0.0 + 0.10 * eo(tr(t, wp("corto"), 0.7))                     # empieza a ceder hacia el final
    A.grua(L, cam3, 0, 0, g, t=t)
    A.viento(L, t, -30, 1.0, zona=(0, 450, 1080, 1500), n=22, alpha=0.55)
    largo = puntos_pluma(cam3, g, 12, 48, 5)
    corto = puntos_pluma(cam3, g + math.pi, 6, 14, 2)
    flechas_viento(L, largo, t, wp("largo"), largo=260, ancho=17)
    flechas_viento(L, corto, t, wp("corto"), largo=130, ancho=9)
    if t >= wp("brazo"):
        K.etiqueta(L, "BRAZO LARGO", largo[2], (470, 1200), t, wp("brazo"), C_PLANTA - 0.2, tam=52, lado="der")
    if t >= wp("corto"):
        K.etiqueta(L, "CORTO", corto[0], (70, 920), t, wp("corto"), C_PLANTA - 0.2, tam=50, lado="izq")
    a_c = aparece(t, wp("viento") + 0.1, 0.3, C_PLANTA - 0.25)
    if a_c > 0:
        p0 = cam3.pr(0, 0, 44.2)
        p1 = cam3.pr(50, 0, 44.2)
        K.linea(L, [(p0[0], p0[1] - 110), (1080, p1[1] - 110)], (200, 206, 216), 3, alpha=0.8 * a_c, cam=False)
        rotulo(L, 760, p0[1] - 135, "PLUMA DE 40–50 M →", 44, alpha=a_c)
    sub(L, t)
    return L


def plano_cartel(t, sem):
    """E5: cartel y bandera → podría dejar de girar (21,18–26,93)."""
    cam3 = K.Cam3D(Y=-66, Z=4, pitch=25, F=1800, cx=420, cy=1000)
    L = lienzo(sem, A.cielo_noche(cam3.horizonte()))
    A.ciudad_noche(L, cam3)
    t_tr = wp("dejar", 25)
    # gira suave con el viento hasta que se traba en 'dejar' (para en seco con un rebote)
    if t < t_tr:
        g = -0.25 + 0.16 * (t - C_CARTEL)
    else:
        g = -0.25 + 0.16 * (t_tr - C_CARTEL) + 0.02 * math.sin((t - t_tr) * 30) * math.exp(-(t - t_tr) * 6)
    pts = A.grua(L, cam3, 0, 0, g, t=t, rojo=0.6 * eo(tr(t, wp("girar", 25), 0.3)))
    A.viento(L, t, 0, 1.0, zona=(0, 450, 1080, 1500), n=20, alpha=0.5)
    c, s = math.cos(g), math.sin(g)
    # cartel en la contrapluma
    a_ca = aparece(t, wp("cartel") - 0.1, 0.35)
    if a_ca > 0:
        z = 44.2 - 0.2
        caida = 4.5 * ee(tr(t, wp("cartel") - 0.1, 0.45))
        p0, p1 = (-c * 4, -s * 4, z), (-c * 14, -s * 14, z)
        A.cartel_en(L, cam3, p0, p1, caida, alpha=a_ca, texto_="SE ARRIENDA")
        q = cam3.pr(-c * 9, -s * 9, z - caida - 1)
        marca_x(L, q[0], q[1] + 70, 110, t, wp("cartel") + 0.35)
    # bandera arriba
    if t >= wp("bandera"):
        cb = pts["cabeza"]
        A.bandera(L, cb[0], cb[1] - 6, 110 * ee(tr(t, wp("bandera"), 0.35)), t)
        marca_x(L, cb[0] + 160, cb[1] - 90, 100, t, wp("arriba"))
    if t >= t_tr:
        K.texto(L, 760, 1320, "TRABADA", 64, ROJO, "black", anchor="ms", alpha=aparece(t, t_tr, 0.25), trazo=6)
        K.brillo_golpe(L, pts["anillo"][0], pts["anillo"][1], t - t_tr, 120, 50, 6)
    sub(L, t)
    return L


def plano_dobla(t, sem):
    """E8: se le puede doblar el brazo, o caer la grúa entera (31,53–34,74)."""
    base = K.Cam3D(Y=-62, Z=3, pitch=26, F=1900, cx=380, cy=1000)
    t_c = wp("caer")
    inc = 0.42 * (tr(t, t_c, 1.25) ** 2) if t >= t_c else 0.0      # cae cada vez más rápido
    cam3 = A.CamInclinada(base, (0, 0, 0), inc)
    L = lienzo(sem, A.cielo_noche(base.horizonte()))
    A.ciudad_noche(L, base)
    T_CRACK = 32.92                                    # hueco tras "brazo," (el golpe suena ahí)
    d = 4.0 * K.ease_aterriza(tr(t, wp("doblar"), 0.6)) + 4.5 * K.ease_aterriza(tr(t, T_CRACK, 0.35)) if t >= wp("doblar") else 0.0
    pts = A.grua(L, cam3, 0, 0, math.radians(55), t=t, doblez=d, rojo=eo(tr(t, wp("doblar"), 0.3)),
                 vibra=0.5 if t >= wp("doblar") else 0.15)
    A.viento(L, t, 0, 1.0, zona=(0, 450, 1080, 1500), n=24, alpha=0.6, vel=1300)
    if t >= T_CRACK:
        K.brillo_golpe(L, pts["mitad_pluma"][0], pts["mitad_pluma"][1], t - T_CRACK, 160, 90, 6)
    if t >= wp("doblar"):
        K.etiqueta(L, "SE DOBLA", pts["mitad_pluma"], (600, 1200), t, wp("doblar"), t_c - 0.1, tam=54, lado="der")
    if t >= t_c:
        marca_x(L, 660, 1250, 140, t, wp("entera"))
        K.texto(L, 660, 1420, "SE CAE ENTERA", 54, ROJO, "black", anchor="ms", alpha=aparece(t, t_c, 0.25), trazo=6)
    sub(L, t)
    return L


# ================================================================================================== E4/E7 desde arriba
PX, PY, PESC = 290, 900, 11.5


def fondo_suelo():
    return K.fondo_estudio(EST)


def viento_planta(L, t, ang, fuerza=1.0, alpha=0.85):
    A.viento(L, t, ang, fuerza, zona=(-100, 520, 1180, 1500), n=30, alpha=alpha, vel=700)


def pill_viento(L, ang, t, t0, x=850, y=520):
    """Rosa del viento HUD: flecha oro con 'VIENTO' (ang en grados, 0 = hacia la derecha)."""
    a = aparece(t, t0, 0.3)
    if a <= 0:
        return
    r = 70
    c, s = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    p0, p1 = (x - c * r, y - s * r), (x + c * r, y + s * r)
    K.linea(L, [p0, p1], capa="energia", ancho=12, alpha=a, cam=False)
    tam = 30
    an = math.radians(ang)
    K.poligono(L, [(p1[0] + c * tam, p1[1] + s * tam), (p1[0] + math.cos(an + 2.4) * tam, p1[1] + math.sin(an + 2.4) * tam),
                   (p1[0] + math.cos(an - 2.4) * tam, p1[1] + math.sin(an - 2.4) * tam)], capa="energia", alpha=a, cam=False)
    rotulo(L, x, y + 110, "VIENTO", 44, alpha=a)


def desde_arriba(L, t, t0, y=640, x=70):
    """Rótulo de orientación al pasar a la vista cenital (auditor: el salto lateral → planta no se entendía)."""
    a = aparece(t, t0, 0.25, t0 + 1.9, 0.3)
    if a > 0:
        K.texto(L, x, y, "VISTA DESDE ARRIBA", 46, TINTA, "black", anchor="ls", alpha=a, trazo=6)
        K.linea(L, [(x, y + 20), (x + 450, y + 20)], ORO, 4, alpha=a, cam=False)


def plano_planta(t, sem):
    """E4: lo lleva detrás de la torre · gira como veleta · le ve la punta (12,10–21,18)."""
    L = lienzo(sem, fondo_suelo())
    desde_arriba(L, t, C_PLANTA, y=1500, x=330)
    t_lleva, t_det = wp("lleva"), wp("detrás")
    t_cam = wp("cambia")
    # viento de izquierda a derecha (0°); en 'cambia' gira a de arriba hacia abajo (90°)
    v_ang = 90 * eo(tr(t, t_cam, 0.7))
    # la pluma parte perpendicular al viento (apunta arriba, −90°) y se va a favor del viento
    g = -90 + 90 * K.ease_aterriza(tr(t, t_lleva, max(0.6, t_det + 0.3 - t_lleva)))
    g += 90 * K.ease_aterriza(tr(t, t_cam + 0.15, 1.1))
    g += 3.0 * math.sin(t * 1.3)                       # la pluma nunca queda quieta: cabecea con el viento
    gr = math.radians(g)
    viento_planta(L, t, v_ang, 1.0)
    # fuerza del viento = cuánto costado le ve: 0,2 de punta, 0,9 de costado (baja mientras se alinea)
    rel = math.radians(g - v_ang)
    v = 0.2 + 0.7 * abs(math.sin(rel))
    A.barra_fuerza(L, 70, 1380, 340, v, alpha=aparece(t, C_PLANTA + 0.1, 0.3))
    if t >= wp("menos"):
        K.brillo_golpe(L, 105, 1380 - 340 * v, t - wp("menos"), 80, 40, 6)
    pts = A.grua_planta(L, PX, PY, PESC, gr, brillo_pluma=aparece(t, wp("punta") - 0.1, 0.3) * 0.0)
    # la torre
    if t >= t_det:
        K.etiqueta(L, "TORRE", (PX, PY), (150, 1180), t, t_det, wp("Y", 14.4) + 1.0, tam=48, lado="izq")
    pill_viento(L, v_ang, t, C_PLANTA)
    # la veleta al lado: entra en 'veleta' y gira igual (la cola = el lado largo, a favor del viento)
    a_v = aparece(t, wp("veleta") - 0.15, 0.35)
    if a_v > 0:
        A.veleta(L, 730, 1200, 200, gr, alpha=a_v, brillo=aparece(t, wp("veleta"), 0.3, wp("cada"), 0.4))
        rotulo(L, 730, 1500, "VELETA", 46, alpha=a_v)
    # le ve la punta: corchete oro en la punta que mira al viento + barra de fuerza que baja en 'menos'
    if t >= wp("Así"):
        a_p = aparece(t, wp("punta") - 0.05, 0.3)
        c_, s_ = math.cos(gr), math.sin(gr)
        cpx, cpy = pts["contrapeso"]
        # lado que mira al viento (contrapeso): corchete perpendicular
        nx, ny = -s_, c_
        ext = 36
        K.linea(L, [(cpx - c_ * 40 + nx * ext, cpy - s_ * 40 + ny * ext), (cpx - c_ * 40 - nx * ext, cpy - s_ * 40 - ny * ext)],
                capa="energia", ancho=12, alpha=a_p, cam=False)
        if a_p > 0:
            rotulo(L, cpx, cpy + 160, "SÓLO VE LA PUNTA", 48, alpha=a_p)

    sub(L, t)
    return L


def plano_costado(t, sem):
    """E7: trabada, el viento le pega de costado a todo el brazo (28,79–31,53)."""
    L = lienzo(sem, fondo_suelo())
    desde_arriba(L, t, C_COSTADO)
    viento_planta(L, t, 0, 1.2, alpha=0.6)
    gr = math.radians(-90)                      # quieta, perpendicular al viento
    rojo = eo(tr(t, wp("costado"), 0.35))
    pts = A.grua_planta(L, PX + 150, PY + 520, PESC, gr, rojo=rojo)
    # flechas que pegan a lo largo de TODO el brazo (desde la izquierda)
    if t >= wp("pega"):
        for i in range(7):
            u = 6 + i * 7
            x, y = PX + 150 - 22, PY + 520 - u * PESC
            p = ee(tr(t, wp("pega") + 0.05 * i, 0.35))
            x0 = x - 200
            xe = x0 + (x - x0) * p
            col_r = rojo > 0.5
            if col_r:
                K.linea(L, [(x0, y), (xe, y)], ROJO, 12, alpha=0.95, cam=False)
                K.poligono(L, [(xe + 28, y), (xe - 6, y - 22), (xe - 6, y + 22)], ROJO, alpha=0.95, cam=False)
            else:
                K.linea(L, [(x0, y), (xe, y)], capa="energia", ancho=12, cam=False)
                K.poligono(L, [(xe + 28, y), (xe - 6, y - 22), (xe - 6, y + 22)], capa="energia", cam=False)
    if t >= wp("todo"):
        K.texto(L, 680, 1120, "DE COSTADO", 60, ROJO, "black", anchor="ms", alpha=aparece(t, wp("costado"), 0.25), trazo=6)
    v = 0.25 + 0.7 * eo(tr(t, wp("costado"), 0.5))
    A.barra_fuerza(L, 70, 1380, 340, v, alpha=1.0, rojo=v > 0.6)
    pill_viento(L, 0, t, -1, x=820, y=560)
    # el candado rojo chico en la torre (sigue trabada)
    A.candado(L, PX + 150 + 80, PY + 520 + 80, 60, 0.0, rojo=1.0)
    sub(L, t)
    return L


# ================================================================================================== E9 fichas
def plano_fichas(t, sem):
    """E9: y ha pasado: hay grúas que se doblaron o se cayeron así (34,74–38,76)."""
    cam3 = K.Cam3D(Y=-90, Z=4, pitch=20, F=1500, cx=540, cy=1150)
    L = lienzo(sem, A.cielo_noche(cam3.horizonte()))
    A.ciudad_noche(L, cam3, alpha=0.6)
    A.grua(L, cam3, 8, 0, math.radians(40), t=t, alpha=0.35, detalle=0.4, doblez=6, rojo=0.4)
    pild(L, "INVESTIGADO EN EL REINO UNIDO", 520, 600, t, wp("pasado") - 0.1, tam=42)
    A.ficha_incidente(L, 70, 690, 440, 340, t, wp("pasado") + 0.15, "PLUMA DOBLADA", icono="pluma")
    A.ficha_incidente(L, 520, 740, 400, 340, t, wp("doblaron"), "PLUMA CAÍDA", icono="caida")
    A.ficha_incidente(L, 260, 1110, 440, 340, t, wp("cayeron"), "GRÚA VOLCADA", icono="volcada")
    if t >= wp("así", 37.9):
        rotulo(L, 500, 1545, "5 CASOS CON EL FRENO PUESTO", 46, alpha=aparece(t, wp("así", 37.9), 0.3))
    sub(L, t)
    return L


# ================================================================================================== E10 remate: dos grúas
def plano_remate(t, sem):
    """E10: con viento, la que debería asustarte es la grúa quieta (38,76–42,54)."""
    cam3 = K.Cam3D(Y=-82, Z=5, pitch=20, F=1500, cx=540, cy=1080)
    L = lienzo(sem, A.cielo_noche(cam3.horizonte()))
    A.ciudad_noche(L, cam3)
    A.viento(L, t, 0, 1.0, zona=(0, 450, 1080, 1500), n=22, alpha=0.55)
    t_q = 42.06                                        # hueco tras "quieta." (golpe del remate)
    g1 = math.pi - 0.35 + 0.5 * (t - C_REMATE)
    A.grua(L, cam3, -14, 0, g1, t=t, pluma=26, contra=9, H=38, detalle=0.6)
    rojo = eo(tr(t, wp("asustarte"), 0.4))
    pts = A.grua(L, cam3, 14, 0, math.radians(125), t=t, pluma=26, contra=9, H=38, detalle=0.6, rojo=rojo)
    marca_ok(L, 300, 1260, 120, t, wp("viento", 38.8))
    rotulo(L, 300, 1400, "GIRA", 52, alpha=aparece(t, wp("viento", 38.8), 0.3))
    if t >= wp("asustarte"):
        K.brillo_suave(L, pts["anillo"][0], pts["anillo"][1], 200, 260, ROJO, 0.18 * rojo, 14)
    A.candado(L, pts["anillo"][0] + 70, pts["anillo"][1] + 60, 70, 0.0, rojo=rojo, alpha=aparece(t, C_REMATE + 0.2, 0.3))
    rotulo(L, 760, 1400, "QUIETA", 56, color=(ROJO if t >= t_q else TINTA), alpha=aparece(t, C_REMATE + 0.2, 0.3))
    marca_x(L, 760, 1260, 120, t, t_q)
    sub(L, t)
    return L


# ================================================================================================== montaje
def cuadro(t, semilla=0):
    _T[0] = t
    if t < C_CORONA:
        L = plano_ventana(t, semilla)
    elif t < C_ABAJO:
        L = plano_corona(t, semilla)
    elif t < C_PLANTA:
        L = plano_abajo(t, semilla)
    elif t < C_CARTEL:
        L = plano_planta(t, semilla)
    elif t < C_FRENO2:
        L = plano_cartel(t, semilla)
    elif t < C_COSTADO:
        L = plano_corona(t, semilla, segunda=True)
    elif t < C_DOBLA:
        L = plano_costado(t, semilla)
    elif t < C_FICHAS:
        L = plano_dobla(t, semilla)
    elif t < C_REMATE:
        L = plano_fichas(t, semilla)
    elif t < C_LOOP:
        L = plano_remate(t, semilla)
    else:
        L = plano_ventana(t, semilla, loop=True)
    return L.salida()


ESCALA = float(os.environ.get("ESCALA", "1.0"))


def _trabajo(i):
    im = cuadro(i / FPS, i)
    if ESCALA != 1.0:
        im = im.resize((int(1080 * ESCALA), int(1920 * ESCALA)))
    return im.tobytes()


def render(salida):
    t0 = time.time()
    wv, hv = int(1080 * ESCALA), int(1920 * ESCALA)
    audio = MEZCLA if os.path.exists(MEZCLA) else VOZ
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{wv}x{hv}",
           "-r", str(FPS), "-i", "-", "-i", audio, "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "medium",
           "-crf", "19", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart",
           "-t", f"{DUR:.2f}", salida]
    ff = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    with Pool(int(os.environ.get("PROCESOS", "7"))) as pool:
        for k, b in enumerate(pool.imap(_trabajo, range(FIN), chunksize=3)):
            ff.stdin.write(b)
    ff.stdin.close()
    ff.wait()
    print(f"listo: {salida}  {FIN} cuadros, render {time.time() - t0:.0f}s")


if __name__ == "__main__":
    if len(sys.argv) > 2 and sys.argv[1] == "--cuadros":
        os.makedirs(sys.argv[3], exist_ok=True)
        for s in sys.argv[2].split(","):
            tt = float(s)
            cuadro(tt, int(tt * FPS)).save(os.path.join(sys.argv[3], f"t{tt:05.2f}.png"))
    elif len(sys.argv) == 4 and sys.argv[2].isdigit():
        out, a, b = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
        os.makedirs(out, exist_ok=True)
        for i in range(a, b + 1):
            cuadro((i - 1) / FPS, i - 1).save(os.path.join(out, f"{i:05d}.png"))
    else:
        render(sys.argv[1])
