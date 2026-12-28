"""Résumé text, in Spanish and Valencian. The web tells stories; the résumé lists what a recruiter looks for."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Entry:
    period: str
    title: str
    place: str
    points: tuple[str, ...]


@dataclass(frozen=True)
class CvProject:
    slug: str
    name: str
    text: str


@dataclass(frozen=True)
class Cv:
    role: str
    location: str
    summary: str
    experience_heading: str
    experience: tuple[Entry, ...]
    projects_heading: str
    projects: tuple[CvProject, ...]
    skills_heading: str
    education_heading: str
    education: tuple[Entry, ...]
    languages_heading: str
    languages: str
    other_heading: str
    other: str


# Technologies by group, shown on the web (every language) and in the résumé.
SKILLS: dict[str, tuple[tuple[str, str], ...]] = {
    "es": (
        ("Interfaz", "Angular (con SSR), Ionic, TypeScript, JavaScript, HTML, CSS, PWA, accesibilidad (WCAG AA)"),
        ("Servidor", "NestJS, Node, Express, Python, FastAPI, Prisma, Sequelize, MySQL, MariaDB, PostgreSQL"),
        ("Móvil y tele", "Android (Java y Kotlin), Samsung Tizen"),
        ("Despliegue", "GitHub Actions, Docker, Nginx, Linux, systemd, Cloudflare R2"),
        ("IA", "Agentes con Claude: permisos, límites y evaluaciones"),
    ),
    "ca": (
        ("Interfície", "Angular (amb SSR), Ionic, TypeScript, JavaScript, HTML, CSS, PWA, accessibilitat (WCAG AA)"),
        ("Servidor", "NestJS, Node, Express, Python, FastAPI, Prisma, Sequelize, MySQL, MariaDB, PostgreSQL"),
        ("Mòbil i tele", "Android (Java i Kotlin), Samsung Tizen"),
        ("Desplegament", "GitHub Actions, Docker, Nginx, Linux, systemd, Cloudflare R2"),
        ("IA", "Agents amb Claude: permisos, límits i avaluacions"),
    ),
    "en": (
        ("Front end", "Angular (with SSR), Ionic, TypeScript, JavaScript, HTML, CSS, PWA, accessibility (WCAG AA)"),
        ("Back end", "NestJS, Node, Express, Python, FastAPI, Prisma, Sequelize, MySQL, MariaDB, PostgreSQL"),
        ("Mobile and TV", "Android (Java and Kotlin), Samsung Tizen"),
        ("Deployment", "GitHub Actions, Docker, Nginx, Linux, systemd, Cloudflare R2"),
        ("AI", "Agents with Claude: permissions, limits and evaluations"),
    ),
}

# No English résumé on purpose: he works in Spanish and Valencian.
CV: dict[str, Cv] = {
    "es": Cv(
        role="Desarrollador full-stack · Angular, Node y Python",
        location="València",
        summary="Desarrollador full-stack con más de seis años de experiencia en productos SaaS y software a medida con Angular, NestJS y MySQL, de la interfaz al despliegue. En mi tiempo libre construyo y mantengo mis propios productos, en uso diario en dos televisores y un iPhone.",
        experience_heading="Experiencia",
        experience=(
            Entry("2020 – hoy", "Desarrollador full-stack", "Display None Studio, València", (
                "Tracktor (tracktor.es): SaaS propio de control horario y tareas, con registro abierto, PWA, vacaciones y calendario.",
                "Aplicaciones de gestión a medida: paneles web en Angular, apps móviles con Ionic y servidores en NestJS.",
                "Integraciones con sistemas externos, con reintentos y alertas, y documentos privados en Cloudflare R2.",
                "Despliegues a pruebas y producción con GitHub Actions, Docker y Nginx, con migraciones automáticas y vuelta atrás.",
                "Toma de requisitos y trato directo con clientes y proveedores.",
            )),
            Entry("2019 – 2020", "Desarrollador junior", "Epigram Technologies", (
                "Panel de administración y pantallas móviles con Angular, en un equipo Scrum.",
            )),
            Entry("2018", "Prácticas con beca de la universidad", "Cátedra Stadler, UPV", (
                "Estudio del estado del arte en validación y verificación de software ferroviario.",
            )),
        ),
        projects_heading="Proyectos propios",
        projects=(
            CvProject("zapeo", "Zapeo", "App de IPTV para Android TV (Java), Samsung Tizen (JavaScript) y iPhone (PWA), sincronizadas por un servidor propio con FastAPI y PostgreSQL."),
            CvProject("bots", "Bots con IA para Telegram y WhatsApp", "Asistentes con memoria por grupo, permisos acotados fuera del modelo y pruebas contra mensajes que intentan manipularlos."),
            CvProject("ffcv", "Resultados de la FFCV", "PWA de resultados, clasificación y alineaciones de fútbol regional. Adapta la frecuencia de actualización al calendario."),
            CvProject("mando-tv", "Mando TV", "Control táctil de la tele desde el iPhone, con vídeo por WebSocket. De 7 a 20 imágenes por segundo en pruebas tras rehacer la compresión."),
        ),
        skills_heading="Tecnologías",
        education_heading="Formación",
        education=(
            Entry("2014 – 2020", "Grado en Ingeniería Informática, mención en Ingeniería del Software", "Universitat Politècnica de València", (
                "Trabajo de fin de grado con Matrícula de Honor (10): sistema de bajo coste y app Android para fichar en clase con huella, carné o móvil.",
            )),
        ),
        languages_heading="Idiomas",
        languages="Castellano y valenciano.",
        other_heading="Además",
        other="Entrenador y directivo de fútbol base en Moixent (2018 – 2021), con equipos infantil, cadete y benjamín.",
    ),
    "ca": Cv(
        role="Desenvolupador full-stack · Angular, Node i Python",
        location="València",
        summary="Desenvolupador full-stack amb més de sis anys d'experiència en productes SaaS i programari a mida amb Angular, NestJS i MySQL, de la interfície al desplegament. En el temps lliure construïsc i mantinc els meus propis productes, en ús diari en dos televisors i un iPhone.",
        experience_heading="Experiència",
        experience=(
            Entry("2020 – hui", "Desenvolupador full-stack", "Display None Studio, València", (
                "Tracktor (tracktor.es): SaaS propi de control horari i tasques, amb registre obert, PWA, vacances i calendari.",
                "Aplicacions de gestió a mida: panells web en Angular, apps mòbils amb Ionic i servidors en NestJS.",
                "Integracions amb sistemes externs, amb reintents i alertes, i documents privats en Cloudflare R2.",
                "Desplegaments a proves i producció amb GitHub Actions, Docker i Nginx, amb migracions automàtiques i tornada arrere.",
                "Presa de requisits i tracte directe amb clients i proveïdors.",
            )),
            Entry("2019 – 2020", "Desenvolupador junior", "Epigram Technologies", (
                "Panell d'administració i pantalles mòbils amb Angular, en un equip Scrum.",
            )),
            Entry("2018", "Pràctiques amb beca de la universitat", "Càtedra Stadler, UPV", (
                "Estudi de l'estat de l'art en validació i verificació de programari ferroviari.",
            )),
        ),
        projects_heading="Projectes propis",
        projects=(
            CvProject("zapeo", "Zapeo", "App d'IPTV per a Android TV (Java), Samsung Tizen (JavaScript) i iPhone (PWA), sincronitzades per un servidor propi amb FastAPI i PostgreSQL."),
            CvProject("bots", "Bots amb IA per a Telegram i WhatsApp", "Assistents amb memòria per grup, permisos acotats fora del model i proves contra missatges que intenten manipular-los."),
            CvProject("ffcv", "Resultats de la FFCV", "PWA de resultats, classificació i alineacions de futbol regional. Adapta la freqüència d'actualització al calendari."),
            CvProject("mando-tv", "Mando TV", "Control tàctil de la tele des de l'iPhone, amb vídeo per WebSocket. De 7 a 20 imatges per segon en proves després de refer la compressió."),
        ),
        skills_heading="Tecnologies",
        education_heading="Formació",
        education=(
            Entry("2014 – 2020", "Grau en Enginyeria Informàtica, menció en Enginyeria del Programari", "Universitat Politècnica de València", (
                "Treball de fi de grau amb Matrícula d'Honor (10): sistema de baix cost i app Android per a fitxar en classe amb empremta, carnet o mòbil.",
            )),
        ),
        languages_heading="Idiomes",
        languages="Valencià i castellà.",
        other_heading="A més",
        other="Entrenador i directiu de futbol base a Moixent (2018 – 2021), amb equips infantil, cadet i benjamí.",
    ),
}
