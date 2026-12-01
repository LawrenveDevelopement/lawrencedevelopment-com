/* Lawrence Development Corporation — small enhancements.
   Shows today's hours in the top bar, read from the footer hours list (#hours),
   so the schedule only needs editing in one place (index.html). */
(function () {
  "use strict";

  var DAY_NAMES = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"];
  var TIME_ZONE = "America/New_York"; // business hours are Washington, DC local time

  // Day of week (0=Sun) in DC time, falling back to the visitor's clock.
  function todayInDC() {
    try {
      var short = new Intl.DateTimeFormat("en-US", { weekday: "short", timeZone: TIME_ZONE }).format(new Date());
      var idx = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"].indexOf(short);
      if (idx !== -1) return idx;
    } catch (e) { /* older browsers: use local day */ }
    return new Date().getDay();
  }

  // "08:30" -> "8:30 AM"
  function formatTime(hhmm) {
    var parts = hhmm.split(":");
    var h = parseInt(parts[0], 10);
    var m = parts[1] || "00";
    var suffix = h >= 12 ? "PM" : "AM";
    h = h % 12 || 12;
    return h + ":" + m + " " + suffix;
  }

  function showTodaysHours() {
    var target = document.querySelector("#today-hours .today-hours__text");
    var rows = document.querySelectorAll("#hours .hours__row");
    if (!target || !rows.length) return;

    var today = todayInDC();
    var line = "Closed today";

    for (var i = 0; i < rows.length; i++) {
      var days = (rows[i].getAttribute("data-days") || "").split(",");
      if (days.indexOf(String(today)) === -1) continue;

      rows[i].classList.add("is-today");
      var open = rows[i].getAttribute("data-open");
      var close = rows[i].getAttribute("data-close");
      if (open && close) line = formatTime(open) + " – " + formatTime(close);
      break;
    }

    target.innerHTML = "";
    var label = document.createElement("strong");
    label.textContent = "Today (" + DAY_NAMES[today] + "): ";
    target.appendChild(label);
    target.appendChild(document.createTextNode(line));
  }

  function setYear() {
    var el = document.getElementById("year");
    if (el) el.textContent = String(new Date().getFullYear());
  }

  function initMenu() {
    var btn = document.getElementById("menu-btn");
    var panel = document.getElementById("site-menu");
    if (!btn || !panel) return;

    function close() {
      panel.hidden = true;
      btn.setAttribute("aria-expanded", "false");
    }
    function toggle() {
      var willOpen = panel.hidden;
      panel.hidden = !willOpen;
      btn.setAttribute("aria-expanded", String(willOpen));
    }

    btn.addEventListener("click", function (e) {
      e.stopPropagation();
      toggle();
    });
    panel.addEventListener("click", function (e) {
      if (e.target.closest("a")) close();
    });
    document.addEventListener("click", function (e) {
      if (!panel.hidden && !panel.contains(e.target)) close();
    });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && !panel.hidden) {
        close();
        btn.focus();
      }
    });
  }

  document.addEventListener("DOMContentLoaded", function () {
    showTodaysHours();
    setYear();
    initMenu();
  });
})();
