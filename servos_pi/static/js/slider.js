// Bind a noUiSlider to the hidden "angle" input of the form.
(function () {
  "use strict";

  const slider = document.getElementById("slider");
  const input = document.getElementById("angle");

  noUiSlider.create(slider, {
    start: Number(input.value),
    connect: [true, false],
    step: Number(slider.dataset.step),
    range: { min: Number(slider.dataset.min), max: Number(slider.dataset.max) },
    tooltips: { to: (value) => `${Math.round(value)}°` },
  });

  slider.noUiSlider.on("update", (values, handle) => {
    input.value = Math.round(values[handle]);
  });
})();
