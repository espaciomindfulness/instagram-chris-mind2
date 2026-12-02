#!/usr/bin/env python3
"""Programa en @chris.mind2 los dos recortes de la charla que solo habian
salido en Espacio Mindfulness (el mapa y «no alcanza un video»).

Por que estos y no mas carruseles: medido al 30/11/2026, en esta cuenta los
reels donde habla Christian alcanzan 150-175 cuentas y los carruseles de texto
sobre procesos, 60-90. El recorte del mapa fue ademas el mejor reel de EM
(287 de alcance, 5 guardadas).
"""
import json
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
RUTA = RAIZ / "contenido" / "calendario.json"

FIRMA = (
 "—\n"
 "Christian Arpa · Psicólogo (UBA) · MBSR Teacher (GMC)\n"
 "Dirijo el Diplomado en Psicoterapia Basada en Procesos.\n\n"
 "#psicologia #act #mindfulness #psicoterapia #clinica #saludmental #formacion"
)

POSTS = [
 dict(id="reel4-el-mapa", fecha="2026-12-03", hora="18:15",
      archivo="04_el_mapa.mp4", caption=(
 "Llega alguien con ansiedad, pero también con evitación y autocrítica. "
 "No entra en una sola casilla del manual. ¿Por dónde empezás?\n\n"
 "Un criterio simple: mirá qué proceso predomina.\n\n"
 "· Rumiación → empezá por la atención\n"
 "· Autocrítica → empezá por la compasión\n"
 "· Evitación → empezá por la flexibilidad psicológica\n\n"
 "Rara vez viene un proceso solo. Pero casi siempre hay uno que manda, y "
 "por ahí se empieza.\n\n" + FIRMA)),
 dict(id="reel5-no-alcanza-un-video", fecha="2026-12-07", hora="18:15",
      archivo="05_no_alcanza_un_video.mp4", caption=(
 "Un mapa lo entendés rápido. Dominarlo en la clínica es otra cosa.\n\n"
 "Leer en tiempo real lo que le pasa a quien tenés enfrente, elegir el "
 "proceso justo e integrarlo en la sesión sin que se vuelva una receta: "
 "eso no se aprende mirando un video.\n\n"
 "La teoría la podés estudiar por tu cuenta, a tu ritmo, frente a una "
 "pantalla. La clínica se entrena en vivo: casos, role-playing, "
 "supervisión, alguien que te devuelve lo que hiciste bien y lo que "
 "conviene ajustar.\n\n"
 "Las dos cosas hacen falta.\n\n" + FIRMA)),
]


def main():
    d = json.load(open(RUTA, encoding="utf-8"))
    ya = {p["id"] for p in d["posts"]}
    for p in POSTS:
        if p["id"] in ya:
            print("ya estaba:", p["id"])
            continue
        if not (RAIZ / "contenido" / "publicar" / p["archivo"]).exists():
            print("! falta", p["archivo"])
            continue
        d["posts"].append(dict(tipo="reel", estado="pendiente",
                               compartir_en_feed=True, **p))
        print("programado", p["id"], p["fecha"], p["hora"])
    d["posts"].sort(key=lambda p: (p["fecha"], p["hora"]))
    open(RUTA, "w", encoding="utf-8").write(
        json.dumps(d, ensure_ascii=False, indent=2) + "\n")


if __name__ == "__main__":
    main()
