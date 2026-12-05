#!/usr/bin/env python3
"""Genera index.html (es), ca/index.html y en/index.html desde los textos de abajo."""
import os
EMAIL="carles.perez.revert@gmail.com"
T={
"es":dict(lang="es",name="Carles Pérez Revert",title="Carles Pérez Revert · Software developer",
 desc="Software developer en València. Angular, Node y automatización. Entrenador de fútbol base.",
 kicker="València · software developer",
 lead="Construyo cosas que se quedan funcionando: aplicaciones Angular y Node en el trabajo, y en casa todo lo que pueda automatizarse.",
 mail="Correo",exp="Experiencia",skip="Saltar al contenido",
 h_proj="Qué he construido",h_home="En casa",sub="Un PC siempre encendido que hace de nube y trabaja mientras duermo.",h_exp="Experiencia",
 p=[("Zapeo","App de IPTV para Android TV con perfiles por persona y comprobación de reproducción antes de cada instalación.","Android · Java"),
    ("Mando TV","Web app para controlar la tele desde el iPhone: pantalla táctil por scrcpy y modo mando cuando la imagen sale en negro.","Python · WebSocket"),
    ("Bots de Telegram y WhatsApp","Asistentes que responden en grupos y chats, con memoria propia, citas y stickers a partir de la biblioteca del grupo.","Python · systemd")],
 tfg_t="TFG: app Android",tfg_d="Matrícula de Honor en el trabajo de fin de grado de Ingeniería Informática (UPV).",code="Código",memo="Memoria",
 b=[("Gimnasio","Reserva sola las clases del martes y del jueves a las 19:00."),("Precios","Un script vigila cada mañana lo que quiero comprar y avisa por Telegram."),
    ("Red","Detecta cortes de Internet y distingue los reales de los falsos."),("Gasolina","Compara el precio del GLP por ruta con la API del Ministerio."),
    ("Cero IA cuando sobra","Lo que se repite va en un script con un timer, no en una conversación.")],
 cv=[("2020 – hoy","Display None Studio","Software developer","Full-stack en producto propio (Tracktor, Prisma, Display Money) y en software a medida para clientes. Angular (PWA e Ionic) en el frontend, NestJS y MySQL en el backend, integraciones de API y de pagos, y CI/CD con GitHub Actions."),
     ("2019 – 2020","Epigram Technologies","Junior developer","Angular, panel de administración y pantallas móviles, con Scrum."),
     ("2018 – 2021","Esport Base Moixent","Entrenador y directivo","Fútbol base en Infantil, Cadete y Benjamín."),
     ("2018","Stadler Rail","Beca","Estado del arte en validación y verificación de software ferroviario.")],
 h_fut="Fuera del código",fut="Juego al fútbol en el CD Cuenca Mestallistes 1925. Entre 2018 y 2021 entrené fútbol base en Moixent: me gusta enseñar el juego a los críos y que cada uno mejore a su ritmo. El siguiente paso es sacarme el título UEFA C.",
 h_gato="Y en casa",gato="Maulet manda.",galt="Maulet, mi gato, entre las plantas de la terraza",
 kalt="De rodillas en el campo durante un partido del CD Cuenca Mestallistes 1925",
 calt="Jugando con el CD Cuenca Mestallistes 1925",ccap="Foto: Arastell Fotografía",
 fcap="Moixent CF",falt="Equipo del Moixent CF posando en el campo antes de un partido",
 edu="Grado en Ingeniería Informática, UPV · mención en Ingeniería del Software (2014 – 2020)."),
"ca":dict(lang="ca",name="Carles Pérez Revert",title="Carles Pérez Revert · Desenvolupador de programari",
 desc="Desenvolupador de programari a València. Angular, Node i automatització. Entrenador de futbol base.",
 kicker="València · desenvolupador de programari",
 lead="Construïsc coses que es queden funcionant: aplicacions Angular i Node a la feina, i a casa tot el que es puga automatitzar.",
 mail="Correu",exp="Experiència",skip="Saltar al contingut",
 h_proj="Què he construït",h_home="A casa",sub="Un PC sempre encés que fa de núvol i treballa mentre dorm.",h_exp="Experiència",
 p=[("Zapeo","App d'IPTV per a Android TV amb perfils per persona i comprovació de reproducció abans de cada instal·lació.","Android · Java"),
    ("Mando TV","Web app per a controlar la tele des de l'iPhone: pantalla tàctil per scrcpy i mode comandament quan la imatge ix en negre.","Python · WebSocket"),
    ("Bots de Telegram i WhatsApp","Assistents que responen en grups i xats, amb memòria pròpia, cites i stickers a partir de la biblioteca del grup.","Python · systemd")],
 tfg_t="TFG: app Android",tfg_d="Matrícula d'Honor al treball de fi de grau d'Enginyeria Informàtica (UPV).",code="Codi",memo="Memòria",
 b=[("Gimnàs","Reserva soles les classes de dimarts i dijous a les 19:00."),("Preus","Un script vigila cada matí el que vull comprar i avisa per Telegram."),
    ("Xarxa","Detecta talls d'Internet i distingeix els reals dels falsos."),("Gasolina","Compara el preu del GLP per ruta amb l'API del Ministeri."),
    ("Zero IA quan sobra","El que es repeteix va en un script amb un timer, no en una conversa.")],
 cv=[("2020 – hui","Display None Studio","Desenvolupador de programari","Full-stack en producte propi (Tracktor, Prisma, Display Money) i en programari a mida per a clients. Angular (PWA i Ionic) al frontend, NestJS i MySQL al backend, integracions d'API i de pagaments, i CI/CD amb GitHub Actions."),
     ("2019 – 2020","Epigram Technologies","Desenvolupador junior","Angular, panell d'administració i pantalles mòbils, amb Scrum."),
     ("2018 – 2021","Esport Base Moixent","Entrenador i directiu","Futbol base a Infantil, Cadet i Benjamí."),
     ("2018","Stadler Rail","Beca","Estat de l'art en validació i verificació de programari ferroviari.")],
 h_fut="Fora del codi",fut="Jugue a futbol al CD Cuenca Mestallistes 1925. Entre 2018 i 2021 vaig entrenar futbol base a Moixent: m'agrada ensenyar el joc als xiquets i que cadascun millore al seu ritme. El següent pas és traure'm el títol UEFA C.",
 h_gato="I a casa",gato="Maulet mana.",galt="Maulet, el meu gat, entre les plantes de la terrassa",
 kalt="De genolls al camp durant un partit del CD Cuenca Mestallistes 1925",
 calt="Jugant amb el CD Cuenca Mestallistes 1925",ccap="Foto: Arastell Fotografía",
 fcap="Moixent CF",falt="Equip del Moixent CF posant al camp abans d'un partit",
 edu="Grau en Enginyeria Informàtica, UPV · menció en Enginyeria del Programari (2014 – 2020)."),
"en":dict(lang="en",name="Carles Pérez Revert",title="Carles Pérez Revert · Software developer",
 desc="Software developer in Valencia, Spain. Angular, Node and automation. Youth football coach.",
 kicker="Valencia · software developer",
 lead="I build things that keep working: Angular and Node apps at work, and at home anything that can be automated.",
 mail="Email",exp="Experience",skip="Skip to content",
 h_proj="What I've built",h_home="At home",sub="An always-on PC that acts as my cloud and works while I sleep.",h_exp="Experience",
 p=[("Zapeo","IPTV app for Android TV with per-person profiles and a playback check before every install.","Android · Java"),
    ("Mando TV","Web app to control my TV from an iPhone: touch screen over scrcpy, and a remote mode when the picture goes black.","Python · WebSocket"),
    ("Telegram and WhatsApp bots","Assistants that answer in groups and chats, with their own memory, quoted replies and stickers built from the group's library.","Python · systemd")],
 tfg_t="Thesis: Android app",tfg_d="Top mark (Matrícula de Honor) on my Computer Science degree thesis (UPV).",code="Code",memo="Thesis",
 b=[("Gym","Books the Tuesday and Thursday 19:00 classes by itself."),("Prices","A script checks what I want to buy every morning and pings me on Telegram."),
    ("Network","Detects Internet outages and tells real ones from false alarms."),("Fuel","Compares LPG prices along my route using the Ministry's API."),
    ("No AI when it's overkill","Anything that repeats goes in a script with a timer, not in a conversation.")],
 cv=[("2020 – now","Display None Studio","Software developer","Full-stack work on in-house products (Tracktor, Prisma, Display Money) and custom software for clients. Angular (PWA and Ionic) on the frontend, NestJS and MySQL on the backend, API and payment integrations, and CI/CD with GitHub Actions."),
     ("2019 – 2020","Epigram Technologies","Junior developer","Angular, an admin dashboard and mobile screens, working in Scrum."),
     ("2018 – 2021","Esport Base Moixent","Coach and board member","Youth football, under-12, under-16 and under-8 teams."),
     ("2018","Stadler Rail","Research grant","State of the art in software validation and verification for railways.")],
 h_fut="Beyond code",fut="I play football for CD Cuenca Mestallistes 1925. From 2018 to 2021 I coached youth football in Moixent: I enjoy teaching the game to kids and helping each one improve at their own pace. Next step: earning my UEFA C licence.",
 h_gato="And at home",gato="Maulet is in charge.",galt="Maulet, my cat, among the plants on the terrace",
 kalt="Kneeling on the pitch during a CD Cuenca Mestallistes 1925 match",
 calt="Playing for CD Cuenca Mestallistes 1925",ccap="Photo: Arastell Fotografía",
 fcap="Moixent CF",falt="Moixent CF squad posing on the pitch before a match",
 edu="BSc Computer Science, UPV · Software Engineering specialisation (2014 – 2020)."),
}

def pic(name,widths,sizes,w,h,alt,cls="",eager=False):
    """<picture> con WebP + JPG en varios anchos; w/h = proporción real (evita saltos de maquetación)."""
    ss=lambda ext:", ".join(f"{{root}}assets/{name}-{x}.{ext} {x}w" for x in widths)
    mid=widths[len(widths)//2]
    load='fetchpriority="high" decoding="async"' if eager else 'loading="lazy" decoding="async"'
    return (f'<picture><source type="image/webp" srcset="{ss("webp")}" sizes="{sizes}">'
            f'<img{cls} src="{{root}}assets/{name}-{mid}.jpg" srcset="{ss("jpg")}" sizes="{sizes}" width="{w}" height="{h}" alt="{alt}" {load}></picture>')
SZ="(max-width: 43.99rem) calc(100vw - 3rem), (max-width: 46rem) calc((100vw - 3.75rem) / 2), 338px"
PATH={"es":"","ca":"ca/","en":"en/"}
def page(k):
    t=T[k];root="" if k=="es" else "../"
    sw=" · ".join(f'<a href="{root}{PATH[x]}"{" aria-current=\"page\"" if x==k else ""} hreflang="{x}" lang="{x}">{x.upper()}</a>' for x in("ca","es","en"))
    alts="".join(f'<link rel="alternate" hreflang="{x}" href="{root}{PATH[x]}">' for x in T)
    rows="".join(f'<li><h3>{a}</h3><p>{b}</p><span class="tag">{c}</span></li>' for a,b,c in t["p"])
    rows+=f'<li><h3>{t["tfg_t"]}</h3><p>{t["tfg_d"]}</p><span class="tag"><a href="https://github.com/cperezrev/TFG">{t["code"]}</a> · <a href="https://riunet.upv.es/handle/10251/151246">{t["memo"]}</a></span></li>'
    cards="".join(f'<article><b>{a}</b><span>{b}</span></article>' for a,b in t["b"])
    cv="".join(f'<div><dt>{d}</dt><dd><b>{o}</b> · {r}<br>{x}</dd></div>' for d,o,r,x in t["cv"])
    return f'''<!DOCTYPE html>
<html lang="{t["lang"]}"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t["title"]}</title><meta name="description" content="{t["desc"]}">
<meta property="og:title" content="{t["name"]}"><meta property="og:description" content="{t["desc"]}">
<meta name="theme-color" content="#f6f1e7" media="(prefers-color-scheme: light)"><meta name="theme-color" content="#16150f" media="(prefers-color-scheme: dark)">
<link rel="icon" href="{root}assets/favicon.png">{alts}<link rel="stylesheet" href="{root}styles.css"></head>
<body><a class="skip" href="#proyectos">{t["skip"]}</a>
<main>
<header class="hero"><div class="lang" aria-label="Idioma / Idioma / Language">{sw}</div>
{pic("foto",[240,480],"120px",480,480,t["name"],' class="foto"',True).replace("{root}",root)}<p class="kicker">{t["kicker"]}</p><h1>{t["name"]}</h1><p class="lead">{t["lead"]}</p>
<nav class="links"><a href="mailto:{EMAIL}">{t["mail"]}</a><a href="https://github.com/cperezrev">GitHub</a><a href="#experiencia">{t["exp"]}</a></nav></header>
<section id="proyectos"><h2>{t["h_proj"]}</h2><ol class="rows">{rows}</ol></section>
<section id="casa"><h2>{t["h_home"]}</h2><p class="sub">{t["sub"]}</p><div class="bento">{cards}</div></section>
<section id="futbol"><h2>{t["h_fut"]}</h2><p class="edu" style="margin:0 0 1.5rem">{t["fut"]}</p><div class="fotos"><figure>{pic("cuenca",[400,700,1000],SZ,1000,667,t["calt"]).replace("{root}",root)}<figcaption>CD Cuenca Mestallistes 1925 · {t["ccap"]}</figcaption></figure><figure class="alto">{pic("arrodillado",[300,450,700],SZ,700,1050,t["kalt"]).replace("{root}",root)}<figcaption>CD Cuenca Mestallistes 1925 · {t["ccap"]}</figcaption></figure><figure>{pic("equipo",[400,700,1000],SZ,1000,667,t["falt"]).replace("{root}",root)}<figcaption>{t["fcap"]}</figcaption></figure></div></section>
<section id="gato"><h2>{t["h_gato"]}</h2><figure class="gato">{pic("gato",[300,450,700],"224px",700,875,t["galt"]).replace("{root}",root)}<figcaption>{t["gato"]}</figcaption></figure></section>
<section id="experiencia"><h2>{t["h_exp"]}</h2><dl class="cv">{cv}</dl><p class="edu">{t["edu"]}</p></section>
</main><footer><p>© {2026} Carles Pérez Revert · <a href="mailto:{EMAIL}">{EMAIL}</a></p></footer></body></html>'''
for k in T:
    d=PATH[k] or "."; os.makedirs(d,exist_ok=True); open(os.path.join(d,"index.html"),"w").write(page(k))
