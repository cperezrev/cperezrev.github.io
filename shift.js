/* The time dial: sets the light of the page and shows which task is on duty.
   Progressive enhancement: without JavaScript the schedule is a plain list.
   `phaseOf` and the starting time come from the inline script in <head>. */
(function () {
  "use strict";

  var ON_DUTY = 30; // minutes a task stays highlighted after its start
  var DAY = 1440;
  // Browser toolbar colour: same values as --bg in styles.css.
  var LIGHT = { night: "#2a1b3d", dawn: "#f6b79b", day: "#ffe9a8", dusk: "#b79ac8" };
  var root = document.documentElement;
  var range = document.getElementById("time");
  var now = document.getElementById("now");
  var clock = document.querySelector(".clock");
  var shifts = Array.prototype.map.call(document.querySelectorAll(".shift"), function (el) {
    return {
      el: el,
      start: Number(el.dataset.start),
      time: el.querySelector("time").textContent,
      title: el.querySelector("h3").textContent,
      text: el.querySelector("p").textContent,
    };
  });
  var small = document.createElement("span");
  small.className = "dial__time";
  small.setAttribute("aria-hidden", "true");
  range.closest(".dial").prepend(small);

  function format(minute) {
    return String(Math.floor(minute / 60)).padStart(2, "0") + ":" + String(minute % 60).padStart(2, "0");
  }

  function valenciaMinute() {
    var parts = new Date().toLocaleTimeString("en-GB", { timeZone: "Europe/Madrid" }).split(":");
    return (parts[0] % 24) * 60 + Number(parts[1]);
  }

  function show(minute, live) {
    var time = format(minute);
    var current = shifts.find(function (s) {
      return minute >= s.start && minute < s.start + ON_DUTY;
    });
    var next = shifts.find(function (s) {
      return s.start > minute;
    }) || shifts[0];
    var doing = current ? current.title + ". " + current.text : clock.dataset.idle;

    root.dataset.phase = phaseOf(minute);
    document.querySelectorAll('meta[name="theme-color"]').forEach(function (meta) {
      meta.content = LIGHT[root.dataset.phase];
    });
    range.value = Math.min(Math.floor(minute / 10) * 10, DAY - 10);
    range.setAttribute("aria-valuetext", time + ". " + doing);
    now.setAttribute("aria-pressed", String(live));
    small.textContent = time;
    document.getElementById("clock").textContent = time;
    document.getElementById("doing").textContent = doing;
    document.getElementById("next").textContent = clock.dataset.next + ": " + next.time + ", " + next.title;
    shifts.forEach(function (s) {
      if (s === current) s.el.setAttribute("aria-current", "time");
      else s.el.removeAttribute("aria-current");
    });
  }

  var live = false;

  function goLive() {
    live = true;
    show(valenciaMinute(), true);
  }

  range.addEventListener("input", function () {
    live = false;
    show(Number(range.value), false);
  });

  // On the vertical axis midnight is at the top, so "down" has to mean "later".
  var vertical = matchMedia("(min-width: 64rem)");
  function orient() {
    range.setAttribute("aria-orientation", vertical.matches ? "vertical" : "horizontal");
  }
  vertical.addEventListener("change", orient);
  orient();
  range.addEventListener("keydown", function (event) {
    var step = { ArrowDown: 10, ArrowUp: -10 }[event.key];
    if (!step || !vertical.matches) return;
    event.preventDefault();
    live = false;
    show(Math.max(0, Math.min(DAY - 10, Number(range.value) + step)), false);
  });

  now.addEventListener("click", goLive);
  setInterval(function () {
    if (live) goLive();
  }, 20000);

  var start = Number(root.dataset.minute);
  if (Math.abs(start - valenciaMinute()) < 2) goLive();
  else show(start, false);
  // After the first paint, so that only later changes of light fade.
  requestAnimationFrame(function () {
    root.classList.add("ready");
  });
})();
