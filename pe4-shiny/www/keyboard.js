(function () {
  var arrowKeys = ["ArrowLeft", "ArrowRight", "ArrowUp", "ArrowDown"];

  function handleKeydown(event) {
    if (arrowKeys.indexOf(event.key) === -1) {
      return;
    }

    event.preventDefault();

    if (typeof Shiny !== "undefined" && Shiny.setInputValue) {
      Shiny.setInputValue(
        "key_event",
        { key: event.key, nonce: Date.now() },
        { priority: "event" }
      );
    }
  }

  document.addEventListener("keydown", handleKeydown);
})();
