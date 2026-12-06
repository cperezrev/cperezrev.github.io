/* Home-page intro: the page builds itself live.
   The real stylesheet is switched off, fetched, and typed back in with jokes
   between the sections, so the visitor watches the actual CSS style the actual page.
   Page text is typed in character by character as each part appears.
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
    /* Phase 0: a bare terminal on the blank page, where the stylesheet gets created. */
    boot: [
      "mkdir cperezrev.dev && cd cperezrev.dev",
      "touch index.html styles.css",
      "ls",
      "nano styles.css",
    ],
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
    /* Phase 1: the content gets written, unstyled. Each step reveals part(s) of the page. */
    content: [
      {
        reveal: ["Base", "Hero"],
        es: ["A ver, lo primero: mi nombre. Eso lo tengo claro.", "mmm... ¿cómo me describiría? Algo serio, pero sin pasarme."],
        ca: ["A vore, el primer: el meu nom. Això ho tinc clar.", "mmm... com em descriuria? Alguna cosa seriosa, però sense passar-me."],
        en: ["Right, first thing: my name. That one I know.", "hmm... how would I describe myself? Serious, but not too serious."],
      },
      {
        reveal: ["Projects"],
        es: ["Ahora lo que he construido. Ojo, que no parezca que presumo."],
        ca: ["Ara el que he construït. Ull, que no semble que presumisc."],
        en: ["Now what I've built. Careful not to sound like I'm bragging."],
      },
      {
        reveal: ["Home cards"],
        es: ["Mis cacharros de casa. Aquí ya no puedo disimular."],
        ca: ["Els meus trastos de casa. Aquí ja no puc dissimular."],
        en: ["My gadgets at home. No point pretending here."],
      },
      {
        reveal: ["Football gallery"],
        es: ["Repasemos mi vida: fútbol, ajedrez, vóley playa... vale, soy más de deporte que de sofá."],
        ca: ["Repassem la meua vida: futbol, escacs, vòlei platja... vaja, sóc més d'esport que de sofà."],
        en: ["Let's go over my life: football, chess, beach volleyball... fine, I'm more sport than sofa."],
      },
      {
        reveal: ["Cat"],
        es: ["Y el gato. Sin Maulet esto no sería una web personal."],
        ca: ["I el gat. Sense Maulet això no seria una web personal."],
        en: ["And the cat. Without Maulet this wouldn't be a personal website."],
      },
      {
        reveal: ["Experience", "Footer"],
        es: ["Y la experiencia. Repasemos el currículum sin inventarme nada."],
        ca: ["I l'experiència. Repassem el currículum sense inventar-me res."],
        en: ["And the experience. Let's go through the résumé without making anything up."],
      },
    ],
    ugly: {
      es: ["Vale. Esto queda feo.", "Parece un documento de Word de 1997.", "Vamos a darle forma."],
      ca: ["Bé. Això queda lleig.", "Sembla un document de Word de 1997.", "Anem a donar-li forma."],
      en: ["Okay. This looks ugly.", "It looks like a Word document from 1997.", "Let's give it some shape."],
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

  var REVEAL_MARK = "\u0001reveal:"; /* control line: reveal page parts, nothing is typed */
  var PROMPT_USER = "carles@valencia";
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
    TEXT.content.forEach(function (step) {
      step[LANG].forEach(function (text) {
        lines.push("/* " + text + " */");
      });
      lines.push(REVEAL_MARK + step.reveal.join("|"), "");
    });
    lines.push(REVEAL_MARK + "Hero"); /* back to the top to look at the damage */
    TEXT.ugly[LANG].forEach(function (text) {
      lines.push("/* " + text + " */");
    });
    lines.push("");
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
    var bar = document.createElement("div");
    var title = document.createElement("span");
    var cursor = document.createElement("span");
    var typedText = "";
    var index = 0;
    var timer = null;

    panel.id = "intro";
    panel.setAttribute("role", "presentation");
    code.setAttribute("aria-hidden", "true");
    skip.type = "button";
    skip.textContent = TEXT.skip[LANG];
    bar.className = "intro-bar";
    bar.setAttribute("aria-hidden", "true");
    bar.innerHTML = "<i></i><i></i><i></i>";
    title.textContent = PROMPT_USER + ": ~";
    bar.appendChild(title);
    cursor.className = "intro-cursor";
    panel.classList.add("intro-boot");
    panel.appendChild(bar);
    panel.appendChild(code);
    panel.appendChild(skip);

    var hidden = [];
    var pending = []; /* page text still to be typed: {node, full, owner} */
    var seenNodes = [];
    Object.keys(REVEAL).forEach(function (name) {
      REVEAL[name].forEach(function (selector) {
        document.querySelectorAll(selector).forEach(function (element) {
          element.classList.add("intro-hidden");
          hidden.push(element);
        });
      });
    });
    /* Blank every text node of the hidden parts; each is typed back when its part is revealed. */
    hidden.forEach(function (element) {
      var walker = document.createTreeWalker(element, NodeFilter.SHOW_TEXT);
      while (walker.nextNode()) {
        var node = walker.currentNode;
        if (node.data.trim() && seenNodes.indexOf(node) === -1) {
          seenNodes.push(node);
          pending.push({ node: node, full: node.data, owner: element });
        }
      }
    });
    pending.forEach(function (item) {
      item.node.data = "";
    });

    function firstOf(name) {
      var first = null;
      (REVEAL[name] || []).forEach(function (selector) {
        document.querySelectorAll(selector).forEach(function (element) {
          first = first || element;
        });
      });
      return first;
    }

    /* Follow the action: bring the part being written to the top of the visible area. */
    function focusSection(name) {
      var first = name === "Base" ? null : firstOf(name);
      if (first) {
        window.setTimeout(function () {
          first.scrollIntoView({ behavior: "smooth", block: "start" });
        }, 50);
      }
    }

    function revealSection(name) {
      (REVEAL[name] || []).forEach(function (selector) {
        document.querySelectorAll(selector).forEach(function (element) {
          element.classList.remove("intro-hidden");
        });
      });
      focusSection(name);
    }

    /* Type the page's own text, as if someone were writing it, for the parts now visible. */
    function typePage(done) {
      var queue = pending.filter(function (item) {
        return !item.owner.classList.contains("intro-hidden") && item.node.data !== item.full;
      });
      var total = queue.reduce(function (sum, item) {
        return sum + item.full.length;
      }, 0);
      var step = Math.max(1, Math.ceil(total / 140)); /* long parts speed up: ~3 s at most */
      var current = 0;
      var offset = 0;
      (function tick() {
        if (current >= queue.length) {
          typing = null;
          done();
          return;
        }
        var item = queue[current];
        offset = Math.min(item.full.length, offset + step);
        item.node.data = item.full.slice(0, offset);
        if (offset >= item.full.length) {
          current += 1;
          offset = 0;
        }
        typing = window.setTimeout(tick, total ? 22 : 0);
      })();
    }
    var typing = null;

    link.disabled = true;
    document.head.appendChild(live);
    document.body.appendChild(panel);
    document.body.classList.add("intro-active");
    reveal();

    function finish() {
      window.clearTimeout(timer);
      window.clearTimeout(typing);
      pending.forEach(function (item) {
        item.node.data = item.full;
      });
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

    function show(text) {
      code.textContent = text;
      code.appendChild(cursor);
    }

    function render() {
      live.textContent = typedText;
      show(typedText);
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
      if (lines[index].indexOf(REVEAL_MARK) === 0) {
        lines[index].slice(REVEAL_MARK.length).split("|").forEach(revealSection);
        index += 1;
        typePage(function () {
          timer = window.setTimeout(typeLine, 700);
        });
        return;
      }
      var line = lines[index] + "\n";
      var isJoke = /^\/\* [A-ZÀ-Úa-zà-ú]/.test(lines[index]) && lines[index].indexOf("----") === -1;
      var offset = 0;
      var heading = lines[index].match(/^\/\* ---- (.+?) -+ \*\/$/);
      if (heading) {
        focusSection(heading[1]);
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

    /* Phase 0: type shell commands into the terminal, then "open" the editor and dock. */
    function boot(done) {
      var dir = "~";
      var screen = "";
      var command = 0;
      function prompt() {
        return PROMPT_USER + ":" + dir + "$ ";
      }
      function nextCommand() {
        if (command >= TEXT.boot.length) {
          timer = window.setTimeout(done, 500);
          return;
        }
        var text = TEXT.boot[command];
        var offset = 0;
        command += 1;
        var base = screen + prompt();
        (function typeChars() {
          offset += 1;
          show(base + text.slice(0, offset));
          if (offset < text.length) {
            timer = window.setTimeout(typeChars, 45 + Math.random() * 50);
            return;
          }
          timer = window.setTimeout(function () {
            if (text.indexOf("cd ") !== -1) {
              dir = "~/cperezrev.dev";
              title.textContent = PROMPT_USER + ": " + dir;
            }
            screen = base + text + "\n";
            if (text === "ls") {
              screen += "index.html  styles.css\n";
            }
            show(screen);
            timer = window.setTimeout(nextCommand, 450);
          }, 350);
        })();
      }
      nextCommand();
    }

    function dock() {
      title.textContent = "GNU nano \u00b7 styles.css";
      show("");
      panel.classList.remove("intro-boot");
      panel.classList.add("intro-dock");
      timer = window.setTimeout(function () {
        panel.classList.remove("intro-dock");
        typeLine();
      }, 700);
    }

    skip.addEventListener("click", finish);
    document.addEventListener("keydown", onKey);
    window.scrollTo(0, 0);
    show("");
    boot(dock);
  }

  fetch(link.href)
    .then(function (response) {
      return response.ok ? response.text() : Promise.reject(new Error(response.status));
    })
    .then(start)
    .catch(reveal);
})();
