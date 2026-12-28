"""Site content in every supported language.

Pure data: no markup and no logic. ``build.py`` turns it into HTML.
The default language (served at the site root) is ``DEFAULT_LANGUAGE``.
"""

from __future__ import annotations

from dataclasses import dataclass

SITE_URL = "https://cperezrev.dev/"
# Forwarded by Cloudflare Email Routing.
EMAIL = "hola@cperezrev.dev"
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
class Case:
    """Something built at the current job. Clients are never mentioned, not even by sector."""

    name: str
    text: str
    tags: str
    url: str = ""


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
    top_label: str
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
    cases: tuple[Case, ...]
    skills_heading: str
    education: str


ES = Content(
    lang="es",
    title="Carles Pérez Revert · Software developer",
    description="Desarrollador full-stack en València. Productos SaaS y software a medida con Angular, NestJS y MySQL, de la interfaz al despliegue.",
    kicker="València · desarrollador full-stack",
    lead="Desde 2020 construyo y mantengo productos SaaS y software a medida en Display None Studio: Angular, NestJS y MySQL, de la interfaz al despliegue. Y en casa, si algo se repite más de dos veces, acabo escribiendo un script que lo haga por mí.",
    origin="Nacido y criado en Moixent; ahora vivo en València.",
    skip_label="Saltar al contenido",
    top_label="Volver arriba",
    contact_label="Correo",
    cv_label="CV",
    experience_label="Experiencia",
    projects_heading="Qué he construido",
    projects=(
        Project("Zapeo", "App de IPTV para Android TV y televisores Samsung, con versión web para el iPhone. Cada persona tiene su perfil, y lo que deja a medias en una pantalla sigue en cualquier otra.", "Java · JavaScript · Python"),
        Project("Mando TV", "Web app para manejar la tele desde el iPhone como si fuera táctil. Si una app protege la imagen y la pantalla sale en negro, se convierte sola en un mando.", "Python · WebSocket"),
        Project("Bots de Telegram y WhatsApp", "Asistentes con IA para chats y grupos: recuerdan lo hablado, saben a qué mensaje contestan y responden con stickers. Los pruebo contra mensajes que intentan manipularlos.", "Python · Claude"),
        Project("Resultados de la FFCV", "Resultados, clasificación y plantillas de mis equipos, el Cuenca Mestallistes y el Moixent, en una app pensada para el móvil. En horas de partido se actualiza cada cinco minutos.", "Python · PWA"),
    ),
    thesis=Thesis("Control de asistencia por huella", "Los alumnos de la UPV firmaban la asistencia en papel. Este sistema de bajo coste y su app Android les permiten fichar con la huella, el carné o el móvil. Trabajo de fin de grado con Matrícula de Honor.", "Código", "Memoria"),
    home_heading="El taller",
    home_subtitle="Un PC siempre encendido que hace de nube y trabaja mientras duermo.",
    shifts=(
        Shift("04:20", "Stickers", "Recoge los stickers nuevos de mis chats, para que los bots puedan contestar con ellos."),
        Shift("05:10", "Copia de seguridad", "Guarda la base de datos de Zapeo y comprueba que la copia sirve."),
        Shift("05:40", "Zapeo", "Si he tocado el código, deja lista la versión nueva para instalarla en la tele."),
        Shift("10:30", "Precios", "Compara en varias tiendas lo que quiero comprar y me avisa cuando es buen momento."),
        Shift("16:20", "Stickers, segunda vuelta", "Recoge los que han llegado durante el día."),
        Shift("21:30", "Simulador", "Compara varios bots que invierten con dinero ficticio. El de memecoins acabó perdiendo el 81 %, así que ficticio se queda."),
    ),
    always_heading="A cualquier hora",
    always=(
        Card("Internet", "Apunta cada corte y si falla la línea, el DNS o el router. Así reclamo a la operadora con datos."),
        Card("Gimnasio", "Las plazas vuelan, así que reserva la mía en cuanto se abren."),
        Card("Repostar", "Busca el GLP o la gasolina más baratos del camino y dice cuántos minutos me desvío."),
        Card("Agua caliente", "Me avisa si queda poca, y también si el termo debería estar calentando y no lo hace."),
    ),
    rule=Card("Cero IA cuando sobra", "Lo que siempre se hace igual va en un script. La IA la dejo para lo que cambia cada vez."),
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
        Job("2020 – hoy", "Display None Studio", "Desarrollador full-stack", "Productos propios y software a medida, con trato directo con los clientes, desde los requisitos hasta que está en producción y después."),
        Job("2019 – 2020", "Epigram Technologies", "Junior developer", "Angular, panel de administración y pantallas móviles, con Scrum."),
        Job("2018 – 2021", "Esport Base Moixent", "Entrenador y directivo", "Fútbol base en Infantil, Cadete y Benjamín."),
        Job("2018", "Cátedra Stadler, UPV", "Prácticas con beca de la universidad", "Estado del arte en validación y verificación de software ferroviario."),
    ),
    cases=(
        Case("Producto propio", "Tracktor, un SaaS de control horario y gestión de tareas: registro abierto, vacaciones, calendario y una app que se instala desde el navegador.", "Angular · NestJS · Prisma · MySQL", "https://tracktor.es"),
        Case("Aplicaciones de gestión", "Paneles web y apps móviles para el trabajo diario de una empresa, con permisos, documentos privados y avisos.", "Angular · Ionic · NestJS"),
        Case("Integraciones", "Conectar sistemas que no se hicieron para entenderse, con reintentos y alertas cuando el otro lado no responde.", "API REST · MySQL · Cloudflare R2"),
        Case("Publicar sin miedo", "Cada cambio pasa sus pruebas y llega primero a un entorno de ensayo. Si algo falla en producción, se vuelve a la versión anterior.", "GitHub Actions · Docker · Nginx · Linux"),
    ),
    skills_heading="Con qué trabajo",
    education="Grado en Ingeniería Informática, UPV · mención en Ingeniería del Software (2014 – 2020).",
)

CA = Content(
    lang="ca",
    title="Carles Pérez Revert · Desenvolupador de programari",
    description="Desenvolupador full-stack a València. Productes SaaS i programari a mida amb Angular, NestJS i MySQL, de la interfície al desplegament.",
    kicker="València · desenvolupador full-stack",
    lead="Des de 2020 construïsc i mantinc productes SaaS i programari a mida en Display None Studio: Angular, NestJS i MySQL, de la interfície al desplegament. I a casa, si alguna cosa es repeteix més de dues vegades, acabe escrivint un script que ho faça per mi.",
    origin="Nascut i criat a Moixent; ara visc a València.",
    skip_label="Saltar al contingut",
    top_label="Tornar a dalt",
    contact_label="Correu",
    cv_label="CV",
    experience_label="Experiència",
    projects_heading="Què he construït",
    projects=(
        Project("Zapeo", "App d'IPTV per a Android TV i televisors Samsung, amb versió web per a l'iPhone. Cada persona té el seu perfil, i el que deixa a mitges en una pantalla continua en qualsevol altra.", "Java · JavaScript · Python"),
        Project("Mando TV", "Web app per a manejar la tele des de l'iPhone com si fora tàctil. Si una app protegeix la imatge i la pantalla ix en negre, es converteix sola en un comandament.", "Python · WebSocket"),
        Project("Bots de Telegram i WhatsApp", "Assistents amb IA per a xats i grups: recorden el que s'ha parlat, saben a quin missatge contesten i responen amb stickers. Els prove contra missatges que intenten manipular-los.", "Python · Claude"),
        Project("Resultats de la FFCV", "Resultats, classificació i plantilles dels meus equips, el Cuenca Mestallistes i el Moixent, en una app pensada per al mòbil. En hores de partit s'actualitza cada cinc minuts.", "Python · PWA"),
    ),
    thesis=Thesis("Control d'assistència per empremta", "Els alumnes de la UPV firmaven l'assistència en paper. Este sistema de baix cost i la seua app Android els permeten fitxar amb l'empremta, el carnet o el mòbil. Treball de fi de grau amb Matrícula d'Honor.", "Codi", "Memòria"),
    home_heading="El taller",
    home_subtitle="Un PC sempre encés que fa de núvol i treballa mentre dorm.",
    shifts=(
        Shift("04:20", "Stickers", "Arreplega els stickers nous dels meus xats, perquè els bots puguen contestar amb ells."),
        Shift("05:10", "Còpia de seguretat", "Guarda la base de dades de Zapeo i comprova que la còpia serveix."),
        Shift("05:40", "Zapeo", "Si he tocat el codi, deixa preparada la versió nova per a instal·lar-la en la tele."),
        Shift("10:30", "Preus", "Compara en diverses botigues el que vull comprar i m'avisa quan és bon moment."),
        Shift("16:20", "Stickers, segona volta", "Arreplega els que han arribat durant el dia."),
        Shift("21:30", "Simulador", "Compara diversos bots que inverteixen amb diners ficticis. El de memecoins va acabar perdent el 81 %, així que ficticis es queden."),
    ),
    always_heading="A qualsevol hora",
    always=(
        Card("Internet", "Apunta cada tall i si falla la línia, el DNS o el router. Així reclame a l'operadora amb dades."),
        Card("Gimnàs", "Les places volen, així que reserva la meua tan prompte com s'obrin."),
        Card("Repostar", "Busca el GLP o la gasolina més barats del camí i diu quants minuts em desvie."),
        Card("Aigua calenta", "M'avisa si en queda poca, i també si el termo hauria d'estar calfant i no ho fa."),
    ),
    rule=Card("Zero IA quan sobra", "El que sempre es fa igual va en un script. La IA la deixe per al que canvia cada vegada."),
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
        Job("2020 – hui", "Display None Studio", "Desenvolupador full-stack", "Productes propis i programari a mida, amb tracte directe amb els clients, des dels requisits fins que està en producció i després."),
        Job("2019 – 2020", "Epigram Technologies", "Desenvolupador junior", "Angular, panell d'administració i pantalles mòbils, amb Scrum."),
        Job("2018 – 2021", "Esport Base Moixent", "Entrenador i directiu", "Futbol base a Infantil, Cadet i Benjamí."),
        Job("2018", "Càtedra Stadler, UPV", "Pràctiques amb beca de la universitat", "Estat de l'art en validació i verificació de programari ferroviari."),
    ),
    cases=(
        Case("Producte propi", "Tracktor, un SaaS de control horari i gestió de tasques: registre obert, vacances, calendari i una app que s'instal·la des del navegador.", "Angular · NestJS · Prisma · MySQL", "https://tracktor.es"),
        Case("Aplicacions de gestió", "Panells web i apps mòbils per al treball diari d'una empresa, amb permisos, documents privats i avisos.", "Angular · Ionic · NestJS"),
        Case("Integracions", "Connectar sistemes que no es van fer per a entendre's, amb reintents i alertes quan l'altre costat no respon.", "API REST · MySQL · Cloudflare R2"),
        Case("Publicar sense por", "Cada canvi passa les seues proves i arriba primer a un entorn d'assaig. Si alguna cosa falla en producció, es torna a la versió anterior.", "GitHub Actions · Docker · Nginx · Linux"),
    ),
    skills_heading="Amb què treballe",
    education="Grau en Enginyeria Informàtica, UPV · menció en Enginyeria del Programari (2014 – 2020).",
)

EN = Content(
    lang="en",
    title="Carles Pérez Revert · Software developer",
    description="Full-stack developer in Valencia, Spain. SaaS products and custom software with Angular, NestJS and MySQL, from interface to deployment.",
    kicker="Full-stack developer in Valencia, Spain",
    lead="Since 2020 I've been building and maintaining SaaS products and custom software at Display None Studio: Angular, NestJS and MySQL, from interface to deployment. And at home, if something happens more than twice, I end up writing a script to do it for me.",
    origin="Born and raised in Moixent; now living in València.",
    skip_label="Skip to content",
    top_label="Back to top",
    contact_label="Email",
    cv_label="Résumé (in Spanish)",
    experience_label="Experience",
    projects_heading="What I've built",
    projects=(
        Project("Zapeo", "IPTV app for Android TV and Samsung TVs, with a web version for the iPhone. Everyone has their own profile, and what you leave half-watched on one screen picks up on any other.", "Java · JavaScript · Python"),
        Project("Mando TV", "Web app that lets me use the TV from my iPhone as if it were a touch screen. If an app protects its picture and the screen goes black, it turns into a remote by itself.", "Python · WebSocket"),
        Project("Telegram and WhatsApp bots", "AI assistants for chats and groups: they remember what was said, know which message they are answering and reply with stickers. I test them against messages that try to manipulate them.", "Python · Claude"),
        Project("Valencian league results", "Results, tables and squads for my teams, Cuenca Mestallistes and Moixent, in an app designed for the phone. During match hours it updates every five minutes.", "Python · PWA"),
    ),
    thesis=Thesis("Fingerprint attendance system", "UPV students used to sign in to class on paper. This low-cost system and its Android app let them check in with a fingerprint, their student card or their phone. Degree thesis, awarded top marks (Matrícula de Honor).", "Code", "Thesis"),
    home_heading="The workshop",
    home_subtitle="An always-on PC that acts as my cloud and works while I sleep.",
    shifts=(
        Shift("04:20", "Stickers", "Collects the new stickers from my chats, so the bots can reply with them."),
        Shift("05:10", "Backup", "Saves the Zapeo database and checks that the copy works."),
        Shift("05:40", "Zapeo", "If I have touched the code, gets the new version ready to install on the TV."),
        Shift("10:30", "Prices", "Compares what I want to buy across several shops and tells me when it's a good time."),
        Shift("16:20", "Stickers, second round", "Collects the ones that arrived during the day."),
        Shift("21:30", "Simulator", "Compares several bots that invest pretend money. The memecoin one ended up losing 81%, so pretend it stays."),
    ),
    always_heading="At any time",
    always=(
        Card("Internet", "Logs every outage and whether the line, the DNS or the router failed, so I can complain to the provider with data."),
        Card("Gym", "Places go fast, so it books mine as soon as they open."),
        Card("Refuelling", "Finds the cheapest LPG or petrol on my route and tells me how many minutes it adds."),
        Card("Hot water", "Warns me when there isn't much left, and also when the heater should be running and isn't."),
    ),
    rule=Card("No AI when it's overkill", "Anything that is always done the same way goes in a script. I save AI for what changes every time."),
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
        Job("2020 – now", "Display None Studio", "Full-stack developer", "In-house products and custom software, working directly with clients, from requirements to production and beyond."),
        Job("2019 – 2020", "Epigram Technologies", "Junior developer", "Angular, an admin dashboard and mobile screens, working in Scrum."),
        Job("2018 – 2021", "Esport Base Moixent", "Coach and board member", "Youth football: under-14, under-16 and under-10 teams."),
        Job("2018", "Stadler Chair, UPV", "Internship on a university grant", "State of the art in software validation and verification for railways."),
    ),
    cases=(
        Case("Our own product", "Tracktor, a time-tracking and task management SaaS: open sign-up, holidays, calendar and an app that installs from the browser.", "Angular · NestJS · Prisma · MySQL", "https://tracktor.es"),
        Case("Business applications", "Web dashboards and mobile apps for a company's daily work, with permissions, private documents and notifications.", "Angular · Ionic · NestJS"),
        Case("Integrations", "Connecting systems that were never meant to talk to each other, with retries and alerts when the other side doesn't answer.", "REST APIs · MySQL · Cloudflare R2"),
        Case("Releasing without fear", "Every change passes its tests and reaches a staging environment first. If something breaks in production, we go back to the previous version.", "GitHub Actions · Docker · Nginx · Linux"),
    ),
    skills_heading="What I work with",
    education="BSc Computer Science, UPV · Software Engineering specialisation (2014 – 2020).",
)

CONTENT: dict[str, Content] = {content.lang: content for content in (ES, CA, EN)}
