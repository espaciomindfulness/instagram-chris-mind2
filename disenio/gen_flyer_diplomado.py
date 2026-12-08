#!/usr/bin/env python3
"""Flyer del Diplomado en Psicoterapia Basada en Procesos 2027 para
@chris.mind2, con el logo de Espacio Mindfulness.

Va con la paleta de la cuenta personal (verde y dorado) para que no rompa la
grilla, y con el logo de EM arriba porque la formacion es de Espacio.

Datos: los del flyer que se armo el 02/10/2026 en la carpeta Web EM (13 de
abril, un martes por mes de 10 a 14, 9 encuentros en vivo por Zoom, 200
horas). El 07/12/2026 la web devolvio "demasiadas consultas" y no se pudieron
volver a chequear contra la landing.

Lo que NO lleva, a proposito: montos (regla fija), "matricula bonificada"
(el flyer de octubre decia "hasta diciembre" y los posteos de noviembre
"hasta el 30/11": sin confirmar cual vale no se publica) y MBCT.
"""
from pathlib import Path

from PIL import Image, ImageDraw

from marca_chris import *

LOGO = Path(r"C:/Users/chris/OneDrive/Desktop/PROYECTO CLAUDE CODE/"
            r"MINDFULNESS EM IA/Web EM/logo_em_blanco_transparente.png")

CAJA = (40, 62, 62)          # un punto mas claro que el fondo
BORDE = (62, 88, 88)


def logo(alto):
    im = Image.open(LOGO).convert("RGBA")
    im = im.crop(im.getbbox())
    return im.resize((int(im.width * alto / im.height), alto), Image.LANCZOS)


def flyer():
    img = Image.new("RGBA", (W, H), VERDE + (255,))
    d = ImageDraw.Draw(img)
    util = W - 2 * MARGEN

    lg = logo(132)
    img.alpha_composite(lg, (MARGEN, 64))

    y = 250
    espaciado(d, "FORMACIÓN PROFESIONAL · COHORTE 2027", fuente(SANS_B, 26),
              MARGEN, y, DORADO, sep=6)

    y += 62
    f_t = fuente(SERIF_B, 78)
    for linea in ("Diplomado en", "Psicoterapia", "Basada en Procesos"):
        d.text((MARGEN, y), linea, font=f_t, fill=CREMA)
        y += 86

    y = parrafo(d, "Para psicólogos y profesionales de la salud mental. "
                   "Mindfulness clínico, ACT y Compasión bajo un mismo "
                   "criterio de trabajo.",
                fuente(SANS_L, 35), MARGEN, y + 26, util, CREMA_SUAVE,
                interlinea=1.42)

    datos = [("13 de abril", "Comienza · martes, 2027"),
             ("10 a 14 h", "Un martes por mes"),
             ("9 encuentros", "En vivo por Zoom"),
             ("200 horas", "Certificadas")]
    sep, alto = 22, 104
    ancho_caja = (util - sep) // 2
    y += 44
    for i, (grande, chico) in enumerate(datos):
        x = MARGEN + (i % 2) * (ancho_caja + sep)
        yy = y + (i // 2) * (alto + sep)
        d.rounded_rectangle([x, yy, x + ancho_caja, yy + alto], radius=16,
                            fill=CAJA, outline=BORDE, width=2)
        d.text((x + 28, yy + 13), grande, font=fuente(SANS_B, 38), fill=CREMA)
        d.text((x + 28, yy + 63), chico, font=fuente(SANS, 24), fill=CREMA_SUAVE)
    y += 2 * alto + sep

    y += 36
    d.rounded_rectangle([MARGEN, y, W - MARGEN, y + 84], radius=16, fill=DORADO)
    f_b = fuente(SANS_B, 32)
    txt = "Consultas e inscripción por WhatsApp"
    d.text((MARGEN + (util - ancho(d, txt, f_b)) // 2, y + 19), txt,
           font=f_b, fill=TINTA)
    y += 84

    y += 34
    d.line([(MARGEN, y), (W - MARGEN, y)], fill=BORDE, width=2)
    d.text((MARGEN, y + 22), "Lic. Christian D. Arpa", font=fuente(SANS_B, 30),
           fill=CREMA)
    d.text((MARGEN, y + 66), "Psicólogo (UBA) · MBSR Teacher (GMC)",
           font=fuente(SANS, 23), fill=CREMA_SUAVE)
    d.text((MARGEN, y + 98), "Dirección académica · Espacio Mindfulness",
           font=fuente(SANS, 23), fill=CREMA_SUAVE)
    web = "espaciomindfulness.com"
    f_w = fuente(SANS_B, 25)
    d.text((W - MARGEN - ancho(d, web, f_w), y + 96), web, font=f_w, fill=DORADO)
    print("  ultimo renglon termina en", y + 98 + 30, "de", H)
    return img.convert("RGB")


if __name__ == "__main__":
    DESTINO.mkdir(parents=True, exist_ok=True)
    im = flyer()
    im.save(DESTINO / "flyer_diplomado_2027.png")
    publicar = RAIZ / "contenido" / "publicar"
    im.save(publicar / "flyer_diplomado_2027.jpg", quality=92)
    print("  +", DESTINO / "flyer_diplomado_2027.png")
    print("  +", publicar / "flyer_diplomado_2027.jpg")
