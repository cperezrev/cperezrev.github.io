"""Site content in every supported language.

Pure data: no markup and no logic. ``build.py`` turns it into HTML.
The default language (served at the site root) is ``DEFAULT_LANGUAGE``.
"""

from __future__ import annotations

from dataclasses import dataclass

SITE_URL = "https://cperezrev.dev/"
# Not published for now (see build.py / cv.py): the contact method is still undecided.
EMAIL = "carles.perez.revert@gmail.com"
GITHUB_URL = "https://github.com/cperezrev"
LINKEDIN_URL = "https://www.linkedin.com/in/cperezrevert"
THESIS_REPO_URL = "https://github.com/cperezrev/TFG"
THESIS_REPORT_URL = "https://riunet.upv.es/handle/10251/151246"
COPYRIGHT_YEAR = 2026
OWNER_NAME = "Carles Pérez Revert"

DEFAULT_LANGUAGE = "es"
# Order shown in the language switcher.
LANGUAGE_ORDER = ("ca", "es", "en")
# Directory of each language relative to the site root ("" = root).
LANGUAGE_PATHS = {"es": "", "ca": "ca/", "en": "en/"}


@dataclass(frozen=True)
class Project:
    name: str
    description: str
    tags: str


@dataclass(frozen=True)
class Thesis:
    title: str
    description: str
    code_label: str
    report_label: str


@dataclass(frozen=True)
class Card:
    title: str
    text: str


@dataclass(frozen=True)
class Shift:
    """A scheduled task on the home PC. ``time`` is València time, rounded to 10 minutes."""

    time: str
    title: str
    text: str


@dataclass(frozen=True)
class Job:
    period: str
    organisation: str
    role: str
    summary: str


@dataclass(frozen=True)
class Content:
    lang: str
    title: str
    description: str
    kicker: str
    lead: str
    origin: str
    skip_label: str
    contact_label: str
    cv_label: str
    experience_label: str
    projects_heading: str
    projects: tuple[Project, ...]
    thesis: Thesis
    home_heading: str
    home_subtitle: str
    shifts: tuple[Shift, ...]
    always_heading: str
    always: tuple[Card, ...]
    rule: Card
    dial_label: str
    dial_hint: str
    now_label: str
    idle_text: str
    next_label: str
    football_heading: str
    football_text: str
    cuenca_action_alt: str
    cuenca_kneeling_alt: str
    cuenca_credit: str
    team_caption: str
    team_alt: str
    cat_heading: str
    cat_caption: str
    cat_alt: str
    experience_heading: str
    jobs: tuple[Job, ...]
    education: str


ES = Content(
    lang="es",
    title="Carles Pérez Revert · Software developer",
    description="Software developer en València. Angular, Node y automatización. Entrenador de fútbol base.",
    kicker="València · software developer",
    lead="Desarrollo aplicaciones Angular y Node que siguen funcionando mucho después de entregarlas. Y en casa, si algo se repite más de dos veces, acabo escribiendo un script que lo haga por mí.",
    origin="Nacido y criado en Moixent; ahora vivo en València.",
    skip_label="Saltar al contenido",
    contact_label="Correo",
    cv_label="CV",
    experience_label="Experiencia",
    projects_heading="Qué he construido",
    projects=(
        Project("Zapeo", "App de IPTV para Android TV con perfiles por persona y comprobación de reproducción antes de cada instalación.", "Android · Java"),
        Project("Mando TV", "Web app para controlar la tele desde el iPhone: pantalla táctil por scrcpy y modo mando cuando la imagen sale en negro.", "Python · WebSocket"),
        Project("Bots de Telegram y WhatsApp", "Asistentes que responden en grupos y chats, con memoria propia, citas y stickers a partir de la biblioteca del grupo.", "Python · systemd"),
        Project("Resultados de la FFCV", "Web app con los partidos del Cuenca Mestallistes y del Moixent, que se actualiza cada cinco minutos.", "Python · PWA"),
    ),
    thesis=Thesis("Control de asistencia por huella", "Sistema electrónico de bajo coste con app Android. Matrícula de Honor en el trabajo de fin de grado de Ingeniería Informática (UPV).", "Código", "Memoria"),
    home_heading="El taller",
    home_subtitle="Un PC siempre encendido que hace de nube y trabaja mientras duermo.",
    shifts=(
        Shift("04:20", "Stickers", "Pone al día la biblioteca de stickers que usan los bots."),
        Shift("05:10", "Copia de seguridad", "Guarda la base de datos de Zapeo y comprueba que la copia sirve."),
        Shift("05:40", "Zapeo", "Si el código ha cambiado, publica la versión nueva de la app para la tele."),
        Shift("10:30", "Precios", "Mira cuánto cuesta lo que quiero comprar y me avisa por Telegram."),
        Shift("16:20", "Stickers, segunda vuelta", "Repasa la biblioteca otra vez, por si el grupo ha estado activo."),
        Shift("21:30", "Simulador", "Compara varios bots que invierten con dinero ficticio. El de memecoins acabó perdiendo el 81 %, así que ficticio se queda."),
    ),
    always_heading="A cualquier hora",
    always=(
        Card("Red", "Detecta cortes de Internet y distingue los reales de los falsos."),
        Card("Gimnasio", "Reserva las clases a las que quiero ir, para no tener que acordarme."),
        Card("Gasolina", "Compara el precio del GLP por ruta con la API del Ministerio."),
        Card("Termo", "Mira la aerotermia cada diez minutos y me avisa por Telegram."),
    ),
    rule=Card("Cero IA cuando sobra", "Lo que se repite va en un script con un timer, no en una conversación."),
    dial_label="Hora del día",
    dial_hint="Mueve la hora y mira qué hace mi PC.",
    now_label="Ahora",
    idle_text="Nada programado: vigila la red y contesta mensajes.",
    next_label="Lo siguiente",
    football_heading="Fuera del código",
    football_text="Me gusta el deporte, y el que más, el fútbol: juego en el CD Cuenca Mestallistes 1925. Entre 2018 y 2021 entrené fútbol base en Moixent: me gusta enseñar el juego a los críos y que cada uno mejore a su ritmo. El siguiente paso es sacarme el título UEFA C. También fui a clases de vóley playa. De pequeño jugué al ajedrez y algún día me gustaría retomarlo.",
    cuenca_action_alt="Jugando con el CD Cuenca Mestallistes 1925",
    cuenca_kneeling_alt="De rodillas en el campo durante un partido del CD Cuenca Mestallistes 1925",
    cuenca_credit="Foto: Arastell Fotografía",
    team_caption="Moixent CF",
    team_alt="Equipo del Moixent CF posando en el campo antes de un partido",
    cat_heading="El jefe",
    cat_caption="Maulet manda.",
    cat_alt="Maulet, mi gato, entre las plantas de la terraza",
    experience_heading="Experiencia",
    jobs=(
        Job("2020 – hoy", "Display None Studio", "Software developer", "Full-stack en producto propio y en software a medida para clientes. Angular (PWA e Ionic) en el frontend, NestJS y MySQL en el backend, integraciones de API y de pagos, y CI/CD con GitHub Actions."),
        Job("2019 – 2020", "Epigram Technologies", "Junior developer", "Angular, panel de administración y pantallas móviles, con Scrum."),
        Job("2018 – 2021", "Esport Base Moixent", "Entrenador y directivo", "Fútbol base en Infantil, Cadete y Benjamín."),
        Job("2018", "Stadler Rail", "Beca", "Estado del arte en validación y verificación de software ferroviario."),
    ),
    education="Grado en Ingeniería Informática, UPV · mención en Ingeniería del Software (2014 – 2020).",
)

CA = Content(
    lang="ca",
    title="Carles Pérez Revert · Desenvolupador de programari",
    description="Desenvolupador de programari a València. Angular, Node i automatització. Entrenador de futbol base.",
    kicker="València · desenvolupador de programari",
    lead="Desenvolupe aplicacions Angular i Node que continuen funcionant molt després d'entregar-les. I a casa, si alguna cosa es repeteix més de dues vegades, acabe escrivint un script que ho faça per mi.",
    origin="Nascut i criat a Moixent; ara visc a València.",
    skip_label="Saltar al contingut",
    contact_label="Correu",
    cv_label="CV",
    experience_label="Experiència",
    projects_heading="Què he construït",
    projects=(
        Project("Zapeo", "App d'IPTV per a Android TV amb perfils per persona i comprovació de reproducció abans de cada instal·lació.", "Android · Java"),
        Project("Mando TV", "Web app per a controlar la tele des de l'iPhone: pantalla tàctil per scrcpy i mode comandament quan la imatge ix en negre.", "Python · WebSocket"),
        Project("Bots de Telegram i WhatsApp", "Assistents que responen en grups i xats, amb memòria pròpia, cites i stickers a partir de la biblioteca del grup.", "Python · systemd"),
        Project("Resultats de la FFCV", "Web app amb els partits del Cuenca Mestallistes i del Moixent, que s'actualitza cada cinc minuts.", "Python · PWA"),
    ),
    thesis=Thesis("Control d'assistència per empremta", "Sistema electrònic de baix cost amb app Android. Matrícula d'Honor al treball de fi de grau d'Enginyeria Informàtica (UPV).", "Codi", "Memòria"),
    home_heading="El taller",
    home_subtitle="Un PC sempre encés que fa de núvol i treballa mentre dorm.",
    shifts=(
        Shift("04:20", "Stickers", "Posa al dia la biblioteca de stickers que usen els bots."),
        Shift("05:10", "Còpia de seguretat", "Guarda la base de dades de Zapeo i comprova que la còpia serveix."),
        Shift("05:40", "Zapeo", "Si el codi ha canviat, publica la versió nova de l'app per a la tele."),
        Shift("10:30", "Preus", "Mira quant costa el que vull comprar i m'avisa per Telegram."),
        Shift("16:20", "Stickers, segona volta", "Repassa la biblioteca una altra vegada, per si el grup ha estat actiu."),
        Shift("21:30", "Simulador", "Compara diversos bots que inverteixen amb diners ficticis. El de memecoins va acabar perdent el 81 %, així que ficticis es queden."),
    ),
    always_heading="A qualsevol hora",
    always=(
        Card("Xarxa", "Detecta talls d'Internet i distingeix els reals dels falsos."),
        Card("Gimnàs", "Reserva les classes a què vull anar, per no haver de recordar-ho."),
        Card("Gasolina", "Compara el preu del GLP per ruta amb l'API del Ministeri."),
        Card("Termo", "Mira l'aerotèrmia cada deu minuts i m'avisa per Telegram."),
    ),
    rule=Card("Zero IA quan sobra", "El que es repeteix va en un script amb un timer, no en una conversa."),
    dial_label="Hora del dia",
    dial_hint="Mou l'hora i mira què fa el meu PC.",
    now_label="Ara",
    idle_text="Res programat: vigila la xarxa i contesta missatges.",
    next_label="El següent",
    football_heading="Fora del codi",
    football_text="M'agrada l'esport, i el que més, el futbol: jugue al CD Cuenca Mestallistes 1925. Entre 2018 i 2021 vaig entrenar futbol base a Moixent: m'agrada ensenyar el joc als xiquets i que cadascun millore al seu ritme. El següent pas és traure'm el títol UEFA C. També he anat a classes de vòlei platja. De xicotet jugava als escacs i algun dia m'agradaria tornar-hi.",
    cuenca_action_alt="Jugant amb el CD Cuenca Mestallistes 1925",
    cuenca_kneeling_alt="De genolls al camp durant un partit del CD Cuenca Mestallistes 1925",
    cuenca_credit="Foto: Arastell Fotografía",
    team_caption="Moixent CF",
    team_alt="Equip del Moixent CF posant al camp abans d'un partit",
    cat_heading="El cap",
    cat_caption="Maulet mana.",
    cat_alt="Maulet, el meu gat, entre les plantes de la terrassa",
    experience_heading="Experiència",
    jobs=(
        Job("2020 – hui", "Display None Studio", "Desenvolupador de programari", "Full-stack en producte propi i en programari a mida per a clients. Angular (PWA i Ionic) al frontend, NestJS i MySQL al backend, integracions d'API i de pagaments, i CI/CD amb GitHub Actions."),
        Job("2019 – 2020", "Epigram Technologies", "Desenvolupador junior", "Angular, panell d'administració i pantalles mòbils, amb Scrum."),
        Job("2018 – 2021", "Esport Base Moixent", "Entrenador i directiu", "Futbol base a Infantil, Cadet i Benjamí."),
        Job("2018", "Stadler Rail", "Beca", "Estat de l'art en validació i verificació de programari ferroviari."),
    ),
    education="Grau en Enginyeria Informàtica, UPV · menció en Enginyeria del Programari (2014 – 2020).",
)

EN = Content(
    lang="en",
    title="Carles Pérez Revert · Software developer",
    description="Software developer in Valencia, Spain. Angular, Node and automation. Youth football coach.",
    kicker="Valencia · software developer",
    lead="I build Angular and Node apps that keep working long after they're delivered. And at home, if something happens more than twice, I end up writing a script to do it for me.",
    origin="Born and raised in Moixent; now living in València.",
    skip_label="Skip to content",
    contact_label="Email",
    cv_label="Résumé",
    experience_label="Experience",
    projects_heading="What I've built",
    projects=(
        Project("Zapeo", "IPTV app for Android TV with per-person profiles and a playback check before every install.", "Android · Java"),
        Project("Mando TV", "Web app to control my TV from an iPhone: touch screen over scrcpy, and a remote mode when the picture goes black.", "Python · WebSocket"),
        Project("Telegram and WhatsApp bots", "Assistants that answer in groups and chats, with their own memory, quoted replies and stickers built from the group's library.", "Python · systemd"),
        Project("Valencian league results", "Web app with the matches of Cuenca Mestallistes and Moixent, updated every five minutes.", "Python · PWA"),
    ),
    thesis=Thesis("Fingerprint attendance system", "Low-cost electronic system with an Android app. Top mark (Matrícula de Honor) on my Computer Science degree thesis (UPV).", "Code", "Thesis"),
    home_heading="The workshop",
    home_subtitle="An always-on PC that acts as my cloud and works while I sleep.",
    shifts=(
        Shift("04:20", "Stickers", "Refreshes the sticker library the bots use."),
        Shift("05:10", "Backup", "Saves the Zapeo database and checks that the copy works."),
        Shift("05:40", "Zapeo", "If the code has changed, publishes the new version of the TV app."),
        Shift("10:30", "Prices", "Checks the price of what I want to buy and pings me on Telegram."),
        Shift("16:20", "Stickers, second round", "Goes over the library again, in case the group has been busy."),
        Shift("21:30", "Simulator", "Compares several bots that invest pretend money. The memecoin one ended up losing 81%, so pretend it stays."),
    ),
    always_heading="At any time",
    always=(
        Card("Network", "Detects Internet outages and tells real ones from false alarms."),
        Card("Gym", "Books the classes I want, so I never have to remember."),
        Card("Fuel", "Compares LPG prices along my route using the Ministry's API."),
        Card("Water heater", "Checks the heat pump every ten minutes and pings me on Telegram."),
    ),
    rule=Card("No AI when it's overkill", "Anything that repeats goes in a script with a timer, not in a conversation."),
    dial_label="Time of day",
    dial_hint="Move the time and see what my PC is doing.",
    now_label="Now",
    idle_text="Nothing scheduled: watching the network and answering messages.",
    next_label="Up next",
    football_heading="Beyond code",
    football_text="I love sport, football above all: I play for CD Cuenca Mestallistes 1925. From 2018 to 2021 I coached youth football in Moixent: I enjoy teaching the game to kids and helping each one improve at their own pace. Next step: earning my UEFA C licence. I've also taken beach volleyball classes. As a kid I played chess, and I'd like to pick it up again someday.",
    cuenca_action_alt="Playing for CD Cuenca Mestallistes 1925",
    cuenca_kneeling_alt="Kneeling on the pitch during a CD Cuenca Mestallistes 1925 match",
    cuenca_credit="Photo: Arastell Fotografía",
    team_caption="Moixent CF",
    team_alt="Moixent CF squad posing on the pitch before a match",
    cat_heading="The boss",
    cat_caption="Maulet is in charge.",
    cat_alt="Maulet, my cat, among the plants on the terrace",
    experience_heading="Experience",
    jobs=(
        Job("2020 – now", "Display None Studio", "Software developer", "Full-stack work on in-house products and custom software for clients. Angular (PWA and Ionic) on the frontend, NestJS and MySQL on the backend, API and payment integrations, and CI/CD with GitHub Actions."),
        Job("2019 – 2020", "Epigram Technologies", "Junior developer", "Angular, an admin dashboard and mobile screens, working in Scrum."),
        Job("2018 – 2021", "Esport Base Moixent", "Coach and board member", "Youth football, under-12, under-16 and under-8 teams."),
        Job("2018", "Stadler Rail", "Research grant", "State of the art in software validation and verification for railways."),
    ),
    education="BSc Computer Science, UPV · Software Engineering specialisation (2014 – 2020).",
)

CONTENT: dict[str, Content] = {content.lang: content for content in (ES, CA, EN)}
