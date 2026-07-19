(function () {
  var arrowKeys = ["ArrowLeft", "ArrowRight", "ArrowUp", "ArrowDown"];
  var legIds = ["leg_a", "leg_b"];

  function shinySet(name, value) {
    if (typeof Shiny !== "undefined" && Shiny.setInputValue) {
      Shiny.setInputValue(name, value, { priority: "event" });
    }
  }

  function isLegInput(el) {
    return el && el.classList && el.classList.contains("leg-input");
  }

  function setInputValue(input, value, force) {
    if (!input) {
      return;
    }
    if (force || document.activeElement !== input) {
      input.value = String(value);
    }
  }

  function applySync(msg) {
    var aInput = document.getElementById("leg_a");
    var bInput = document.getElementById("leg_b");
    var row = document.getElementById("triplet-row");
    if (!aInput || !bInput || !row) {
      return;
    }

    setInputValue(aInput, msg.a, !!msg.focus);
    setInputValue(bInput, msg.b, !!msg.focus);

    aInput.classList.toggle("value-box-selected", msg.selected === 0);
    bInput.classList.toggle("value-box-selected", msg.selected === 1);
    row.classList.toggle("triplet-win", !!msg.win);

    if (msg.focus) {
      var target = legIds[msg.selected] || "leg_a";
      var el = document.getElementById(target);
      if (el) {
        el.focus();
        el.select();
      }
    }
  }

  function commitLeg(input) {
    if (!isLegInput(input)) {
      return;
    }
    var name = input.id === "leg_a" ? "leg_a_commit" : "leg_b_commit";
    shinySet(name, input.value);
  }

  function handleKeydown(event) {
    if (arrowKeys.indexOf(event.key) === -1) {
      return;
    }

    // Digits / Backspace / Tab are never intercepted (arrows only).
    event.preventDefault();

    shinySet("key_event", { key: event.key, nonce: Date.now() });
  }

  function handleFocusIn(event) {
    if (!isLegInput(event.target)) {
      return;
    }
    var sel = event.target.id === "leg_b" ? 1 : 0;
    shinySet("leg_select", sel);
  }

  function handleChange(event) {
    commitLeg(event.target);
  }

  function handleLegKeydown(event) {
    if (!isLegInput(event.target)) {
      return;
    }
    if (event.key === "Enter") {
      event.preventDefault();
      commitLeg(event.target);
      event.target.blur();
    }
  }

  document.addEventListener("keydown", handleKeydown);
  document.addEventListener("focusin", handleFocusIn);
  document.addEventListener("change", handleChange);
  document.addEventListener("keydown", handleLegKeydown, true);

  function registerHandler() {
    Shiny.addCustomMessageHandler("pe9_sync", applySync);
  }

  if (typeof Shiny !== "undefined" && Shiny.addCustomMessageHandler) {
    registerHandler();
  } else {
    document.addEventListener("shiny:connected", registerHandler);
  }
})();
