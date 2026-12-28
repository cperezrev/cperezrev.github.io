/* What follows the scroll: the face and the name dock into a bar at the top of the home
   page, and a button leads back to the top of any page.
   The browser does the scrolling (`position: sticky`); this script only adds the shrinking
   and a soft landing, so a late frame is never seen as a jump. Sizes live in styles.css. */
(function () {
  "use strict";

  // The bottom edge starts at the speed of the page and brakes until it docks.
  // 1 would be plain sticky (a dead stop); higher values brake for longer.
  var BRAKE = 1.7;
  var root = document.documentElement;
  var toTop = document.querySelector(".to-top");
  var home = document.querySelector(".home");
  var still = matchMedia("(prefers-reduced-motion: reduce)");
  var bar, face, name, role, barEnd, gone, parts, width;

  function rem(property) {
    return parseFloat(getComputedStyle(home).getPropertyValue(property)) * parseFloat(getComputedStyle(root).fontSize);
  }

  /* `size` and `docked` are heights; `shift` is how far the element moves sideways. */
  function part(el, docked, shift) {
    el.style.position = "static"; // a stuck element would report where it is stuck
    var natural = el.offsetTop;
    el.style.position = "";
    return {
      el: el,
      travel: natural - parseFloat(getComputedStyle(el).top),
      shrink: 1 - docked / el.offsetHeight,
      shift: shift,
    };
  }

  function measure() {
    var small = rem("--face-docked");
    width = innerWidth;
    parts = [
      part(face, small, 0),
      part(name, rem("--name-docked"), face.offsetLeft + small + rem("--dock-gap") - name.offsetLeft),
    ];
    gone = 2 * Math.max(parts[0].travel, parts[1].travel); // both have left the screen by then
    barEnd = home.querySelector(".lead").offsetTop - bar.offsetHeight;
  }

  function dock(y) {
    var rest; // of the last part, the name
    parts.forEach(function (p) {
      var left = Math.pow(1 - Math.min(y / (BRAKE * p.travel), 1), BRAKE); // 1 at rest, 0 docked
      var lift = p.travel * left - Math.max(p.travel - y, 0);
      if (still.matches) {
        // No journey: it leaves with the page and is simply there once it has gone.
        left = y < gone ? 1 : 0;
        lift = left * Math.min(p.travel - y, 0);
      }
      p.el.style.transform =
        "translate(" + p.shift * (1 - left) + "px," + lift + "px) scale(" + (1 - p.shrink * (1 - left)) + ")";
      rest = left;
    });
    // The role stays behind, so it fades before the name lands on it.
    role.style.opacity = Math.max(1 - 2.2 * (1 - rest), 0);
    var cover = Math.min(y / barEnd, 1);
    bar.style.opacity = still.matches ? Math.floor(cover) : cover * cover * cover;
  }

  function update() {
    var y = Math.max(scrollY, 0); // negative while iOS bounces
    toTop.classList.toggle("to-top--shown", y > innerHeight * 0.6);
    if (home) dock(y);
  }

  function remeasure() {
    if (home) measure();
    update();
  }

  if (home) {
    bar = document.querySelector(".bar");
    face = home.querySelector("picture");
    name = home.querySelector("h1");
    role = home.querySelector(".role");
    document.fonts.ready.then(remeasure);
    // Mobile browsers also resize when their toolbar hides: only the width matters.
    addEventListener("resize", function () {
      if (innerWidth !== width) remeasure();
    });
    still.addEventListener("change", update);
  }
  addEventListener("scroll", update, { passive: true });
  remeasure();
})();
