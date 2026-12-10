#!/usr/bin/env python3
"""Flyer y reel de la charla del 10/12/2026: «Mindfulness en el consultorio.
Como guiar una practica breve (y que hacer si el paciente se angustia)».

Datos tomados del recordatorio que salio por mail el 09/12 y de la
presentacion: jueves 10/12, 20:00 (Argentina), online por Zoom, una hora,
gratuita, con inscripcion; a quien se inscribe le llega la grabacion.

Paleta de @chris.mind2 con el logo de Espacio Mindfulness, igual que el flyer
del Diplomado. Las piezas dicen HOY: en el calendario van con solo_ese_dia.

  flyer_charla_10dic.png        1080x1350, feed
  reel_charla_10dic_{1..4}.png  1080x1920, placas del reel
"""
from pathlib import Path

from PIL import Image, ImageDraw

from marca_chris import *

LOGO = Path(r"C:/Users/chris/OneDrive/Desktop/PROYECTO CLAUDE CODE/"
            r"MINDFULNESS EM IA/Web EM/logo_em_blanco_transparente.png")
CAJA = (40, 62, 62)
BORDE = (62, 88, 88)


def logo(alto):
    im = Image.open(LOGO).convert("RGBA")
    im = im.crop(im.getbbox())
    return im.resize((int(im.width * alto / im.height), alto), Image.LANCZOS)


def cajas(d, y, datos, util, alto=104, sep=22):
    ancho_caja = (util - sep) // 2
    for i, (grande, chico) in enumerate(datos):
        x = MARGEN + (i % 2) * (ancho_caja + sep)
        yy = y + (i // 2) * (alto + sep)
        d.rounded_rectangle([x, yy, x + ancho_caja, yy + alto], radius=16,
                            fill=CAJA, outline=BORDE, width=2)
        d.text((x + 28, yy + 13), grande, font=fuente(SANS_B, 38), fill=CREMA)
        d.text((x + 28, yy + 63), chico, font=fuente(SANS, 24), fill=CREMA_SUAVE)
    filas = (len(datos) + 1) // 2
    return y + filas * alto + (filas - 1) * sep


def boton(d, y, texto, util, alto=84):
    d.rounded_rectangle([MARGEN, y, W - MARGEN, y + alto], radius=16, fill=DORADO)
    f = fuente(SANS_B, 32)
    d.text((MARGEN + (util - ancho(d, texto, f)) // 2, y + (alto - 46) // 2),
           texto, font=f, fill=TINTA)
    return y + alto


DATOS = [("Hoy, jueves 10/12", "20:00 hs (Argentina)"),
         ("Online por Zoom", "Una hora, en vivo"),
         ("Gratuita", "Con inscripción previa"),
         ("Práctica guiada", "Y preguntas al final")]


def flyer():
    img = Image.new("RGBA", (W, H), VERDE + (255,))
    d = ImageDraw.Draw(img)
    util = W - 2 * MARGEN
    img.alpha_composite(logo(140), (MARGEN, 84))

    y = 296
    espaciado(d, "CHARLA ABIERTA Y GRATUITA · HOY", fuente(SANS_B, 26),
              MARGEN, y, DORADO, sep=6)
    y += 62
    f_t = fuente(SERIF_B, 86)
    for linea in ("Mindfulness", "en el consultorio"):
        d.text((MARGEN, y), linea, font=f_t, fill=CREMA)
        y += 96
    y = parrafo(d, "Cómo guiar una práctica breve (y qué hacer si el "
                   "paciente se angustia).",
                fuente(SANS_L, 38), MARGEN, y + 22, util, CREMA_SUAVE,
                interlinea=1.40)
    y = cajas(d, y + 52, DATOS, util)
    y = boton(d, y + 36, "Pedí el enlace por mensaje privado", util)
    y = parrafo(d, "Si no podés estar en vivo, inscribite igual: después "
                   "mando la grabación.",
                fuente(SANS, 25), MARGEN, y + 22, util, CREMA_SUAVE,
                interlinea=1.4)

    y += 34
    d.line([(MARGEN, y), (W - MARGEN, y)], fill=BORDE, width=2)
    d.text((MARGEN, y + 20), "Lic. Christian D. Arpa", font=fuente(SANS_B, 30),
           fill=CREMA)
    d.text((MARGEN, y + 62), "Psicólogo (UBA) · MBSR Teacher (GMC) · "
           "Espacio Mindfulness", font=fuente(SANS, 23), fill=CREMA_SUAVE)
    print("  flyer termina en", y + 62 + 30, "de", H)
    return img.convert("RGB")


# --- reel: cuatro placas verticales ---------------------------------------
RW, RH = 1080, 1920
RM = 110


def placa_reel(etiqueta, lineas, cuerpo=None, acento=None, final=False):
    img = Image.new("RGBA", (RW, RH), VERDE + (255,))
    d = ImageDraw.Draw(img)
    util = RW - 2 * RM
    lg = logo(150)
    img.alpha_composite(lg, (RM, 210))
    y = 520
    espaciado(d, etiqueta, fuente(SANS_B, 30), RM, y, DORADO, sep=7)
    d.line([(RM, y + 62), (RM + 72, y + 62)], fill=DORADO, width=4)
    y += 120
    f_t = fuente(SERIF_B, 92)
    for linea in lineas:
        d.text((RM, y), linea, font=f_t, fill=CREMA)
        y += 108
    if cuerpo:
        y = parrafo(d, cuerpo, fuente(SANS_L, 46), RM, y + 34, util,
                    CREMA_SUAVE, interlinea=1.42)
    if acento:
        y = parrafo(d, acento, fuente(SANS_B, 46), RM, y + 44, util, DORADO,
                    interlinea=1.35)
    if final:
        y += 70
        d.rounded_rectangle([RM, y, RW - RM, y + 104], radius=18, fill=DORADO)
        f = fuente(SANS_B, 36)
        t = "Pedí el enlace por mensaje privado"
        d.text((RM + (util - ancho(d, t, f)) // 2, y + 28), t, font=f, fill=TINTA)
    espaciado(d, "LIC. CHRISTIAN D. ARPA", fuente(SANS_B, 26), 0, RH - 330,
              (160, 176, 172), sep=5, centrado_en=RW)
    return img.convert("RGB")


def placas_reel():
    return [
        placa_reel("PARA PSICÓLOGOS Y PSICÓLOGAS",
                   ["Guiás una práctica", "breve en sesión."],
                   "De pronto el paciente abre los ojos, llorando, y dice "
                   "que no puede seguir."),
        placa_reel("LA PREGUNTA",
                   ["¿Es el trabajo", "empezando", "a funcionar,", "o hay que parar?"],
                   "De esa distinción depende lo que hagas en los diez "
                   "segundos siguientes."),
        placa_reel("CHARLA ABIERTA Y GRATUITA",
                   ["Mindfulness", "en el consultorio"],
                   "Cómo guiar una práctica breve, y qué hacer si el paciente "
                   "se angustia."),
        placa_reel("HOY · JUEVES 10/12",
                   ["20:00 hs", "por Zoom"],
                   "Una hora, en vivo, con una práctica guiada. Si no podés "
                   "estar, inscribite igual y te llega la grabación.",
                   final=True),
    ]


if __name__ == "__main__":
    DESTINO.mkdir(parents=True, exist_ok=True)
    publicar = RAIZ / "contenido" / "publicar"
    f = flyer()
    f.save(DESTINO / "flyer_charla_10dic.png")
    f.save(publicar / "flyer_charla_10dic.jpg", quality=92)
    for i, p in enumerate(placas_reel(), 1):
        p.save(DESTINO / f"reel_charla_10dic_{i}.png")
    print("  listo")
