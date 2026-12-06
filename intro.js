/* Home-page intro: the page builds itself live.
   The real stylesheet is switched off, fetched, and typed back in with jokes
   between the sections, so the visitor watches the actual CSS style the actual page.
   Progressive enhancement: without JavaScript or with reduced motion, nothing happens. */
(function () {
  "use strict";

  var LANG = { es: "es", ca: "ca" }[document.documentElement.lang] || "en";
  var TEXT = {
    skip: { es: "Saltar", ca: "Salta", en: "Skip" },
    open: {
      es: [
        "/* Hola. Soy Carles y esta web aún no tiene estilo. */",
        "/* Ni contenido, de hecho: está en blanco. Dame un momento. */",
      ],
      ca: [
        "/* Hola. Sóc Carles i aquesta web encara no té estil. */",
        "/* Ni contingut, de fet: està en blanc. Dona'm un moment. */",
      ],
      en: [
        "/* Hi. I'm Carles and this site has no style yet. */",
        "/* No content either, actually: it's blank. Give me a sec. */",
      ],
    },
    sections: {
      "Design tokens": {
        es: "Primero los colores. Un beige cálido, porque el blanco puro cansa y el negro puro da miedo.",
        ca: "Primer els colors. Un beix càlid, perquè el blanc pur cansa i el negre pur fa por.",
        en: "Colours first. A warm beige, because pure white is tiring and pure black is scary.",
      },
      Base: {
        es: "Ahora lo básico: tipografía con serifa, que queda de persona seria (no lo soy).",
        ca: "Ara el bàsic: tipografia amb serif, que fa de persona seriosa (no ho sóc).",
        en: "Now the basics: a serif font, so I look like a serious person (I'm not).",
      },
      Hero: {
        es: "La cabecera. Mi cara, mi nombre y la sensación de que sé lo que hago.",
        ca: "La capçalera. La meva cara, el meu nom i la sensació que sé què faig.",
        en: "The header. My face, my name and the feeling that I know what I'm doing.",
      },
      Projects: {
        es: "Los proyectos. Funcionan, o al menos funcionaban cuando hice la captura.",
        ca: "Els projectes. Funcionen, o almenys funcionaven quan vaig fer la captura.",
        en: "The projects. They work, or at least they did when I took the screenshot.",
      },
      "Home cards": {
        es: "Tarjetas. Porque en 2026 todo tiene que ser una tarjeta.",
        ca: "Targetes. Perquè el 2026 tot ha de ser una targeta.",
        en: "Cards. Because in 2026 everything has to be a card.",
      },
      "Football gallery": {
        es: "La galería de fútbol, donde se nota que entreno más de lo que programo.",
        ca: "La galeria de futbol, on es nota que entreno més del que programo.",
        en: "The football gallery, where it shows that I coach more than I code.",
      },
      Cat: {
        es: "El gato. Imprescindible. Sin gato no hay web personal que valga.",
        ca: "El gat. Imprescindible. Sense gat no hi ha web personal que valgui.",
        en: "The cat. Essential. No cat, no personal website.",
      },
      Experience: {
        es: "La experiencia. Aquí uno finge que todo fue un plan desde el principio.",
        ca: "L'experiència. Aquí un fingeix que tot va ser un pla des del principi.",
        en: "The experience. Where one pretends it was all part of the plan.",
      },
      Footer: {
        es: "El pie de página, que nadie lee pero todo el mundo exige.",
        ca: "El peu de pàgina, que ningú llegeix però tothom exigeix.",
        en: "The footer, which nobody reads but everybody demands.",
      },
      "Small screens": {
        es: "Y por último el móvil: si se ve mal ahí, desde luego no ha pasado por mis manos.",
        ca: "I finalment el mòbil: si es veu malament aquí, evidentment no ha passat per les meves mans.",
        en: "Finally, phones: if it looks bad there, it definitely never passed through my hands.",
      },
    },
    close: {
      es: "Listo. Ahora sí es una web. Pasa, que hay gato.",
      ca: "Fet. Ara sí que és una web. Passa, que hi ha gat.",
      en: "Done. Now it's a website. Come in, there's a cat.",
    },
  };

  /* Which part of the page appears when its CSS section starts being typed. */
  var REVEAL = {
    Base: ["a.skip", ".lang"],
    Hero: [".hero"],
    Projects: ["#projects"],
    "Home cards": ["#home"],
    "Football gallery": ["#football"],
    Cat: ["#cat"],
    Experience: ["#experience"],
    Footer: ["footer"],
  };

  var SEEN_KEY = "intro-seen";
  var html = document.documentElement;
  var link = document.querySelector('link[rel="stylesheet"][href$="styles.css"]');

  function reveal() {
    html.classList.remove("intro-pending");
  }

  function storage(action) {
    try {
      if (action === "set") {
        sessionStorage.setItem(SEEN_KEY, "1");
      }
      return sessionStorage.getItem(SEEN_KEY) === "1";
    } catch (error) {
      return false;
    }
  }

  if (!link || window.matchMedia("(prefers-reduced-motion: reduce)").matches || storage("get")) {
    reveal();
    return;
  }

  /** Turn the stylesheet into the sequence of lines to type, jokes included. */
  function buildScript(css) {
    var lines = TEXT.open[LANG].concat([""]);
    css.split("\n").forEach(function (line) {
      var heading = line.match(/^\/\* ---- (.+?) -+ \*\/$/);
      if (heading && TEXT.sections[heading[1]]) {
        lines.push("/* " + TEXT.sections[heading[1]][LANG] + " */");
      }
      lines.push(line);
    });
    lines.push("", "/* " + TEXT.close[LANG] + " */", "");
    return lines;
  }

  function start(css) {
    var lines = buildScript(css);
    var live = document.createElement("style");
    var panel = document.createElement("div");
    var code = document.createElement("pre");
    var skip = document.createElement("button");
    var typedText = "";
    var index = 0;
    var timer = null;

    panel.id = "intro";
    panel.setAttribute("role", "presentation");
    code.setAttribute("aria-hidden", "true");
    skip.type = "button";
    skip.textContent = TEXT.skip[LANG];
    panel.appendChild(code);
    panel.appendChild(skip);

    var hidden = [];
    Object.keys(REVEAL).forEach(function (name) {
      REVEAL[name].forEach(function (selector) {
        document.querySelectorAll(selector).forEach(function (element) {
          element.classList.add("intro-hidden");
          hidden.push(element);
        });
      });
    });

    function revealSection(name) {
      var first = null;
      (REVEAL[name] || []).forEach(function (selector) {
        document.querySelectorAll(selector).forEach(function (element) {
          element.classList.remove("intro-hidden");
          first = first || element;
        });
      });
      /* Follow the action: bring the part being written to the top of the visible area. */
      if (first && name !== "Base") {
        window.setTimeout(function () {
          first.scrollIntoView({ behavior: "smooth", block: "start" });
        }, 50);
      }
    }

    link.disabled = true;
    document.head.appendChild(live);
    document.body.appendChild(panel);
    document.body.classList.add("intro-active");
    reveal();

    function finish() {
      window.clearTimeout(timer);
      storage("set");
      document.removeEventListener("keydown", onKey);
      link.disabled = false;
      live.remove();
      window.scrollTo({ top: 0, behavior: "smooth" });
      hidden.forEach(function (element) {
        element.classList.remove("intro-hidden");
      });
      panel.classList.add("intro-done");
      window.setTimeout(function () {
        panel.remove();
        document.body.classList.remove("intro-active", "intro-avatar-ready");
      }, 700);
    }

    function onKey(event) {
      if (event.key === "Escape") {
        finish();
      }
    }

    function render() {
      live.textContent = typedText;
      code.textContent = typedText;
      code.scrollTop = code.scrollHeight;
      if (/\.avatar \{[^}]*\}/.test(typedText)) {
        document.body.classList.add("intro-avatar-ready");
      }
    }

    function typeLine() {
      if (index >= lines.length) {
        timer = window.setTimeout(finish, 1200);
        return;
      }
      var line = lines[index] + "\n";
      var isJoke = /^\/\* [A-ZÀ-Úa-zà-ú]/.test(lines[index]) && lines[index].indexOf("----") === -1;
      var offset = 0;
      var heading = lines[index].match(/^\/\* ---- (.+?) -+ \*\/$/);
      if (heading) {
        revealSection(heading[1]);
      }
      index += 1;

      var base = typedText;
      offset = 0;
      (function typeChars() {
        offset = Math.min(line.length, offset + 3);
        typedText = base + line.slice(0, offset);
        render();
        if (offset < line.length) {
          timer = window.setTimeout(typeChars, 18);
        } else {
          timer = window.setTimeout(typeLine, isJoke ? 700 : 30);
        }
      })();
    }

    skip.addEventListener("click", finish);
    document.addEventListener("keydown", onKey);
    window.scrollTo(0, 0);
    typeLine();
  }

  fetch(link.href)
    .then(function (response) {
      return response.ok ? response.text() : Promise.reject(new Error(response.status));
    })
    .then(start)
    .catch(reveal);
})();
