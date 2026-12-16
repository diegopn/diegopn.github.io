document.querySelectorAll(".context-nav").forEach((nav) => {
  let pointerId = null;
  let startX = 0;
  let startScroll = 0;
  let dragging = false;
  let suppressClick = false;

  const updateDragAvailability = () => {
    nav.classList.toggle("is-draggable", nav.scrollWidth > nav.clientWidth);
  };

  nav.addEventListener("pointerdown", (event) => {
    suppressClick = false;
    if (event.pointerType !== "mouse" || event.button !== 0 || nav.scrollWidth <= nav.clientWidth) return;
    pointerId = event.pointerId;
    startX = event.clientX;
    startScroll = nav.scrollLeft;
  });

  window.addEventListener("pointermove", (event) => {
    if (event.pointerId !== pointerId) return;
    const distance = event.clientX - startX;
    if (!dragging && Math.abs(distance) < 5) return;
    if (!dragging) {
      dragging = true;
      suppressClick = true;
      nav.classList.add("is-dragging");
      nav.setPointerCapture(pointerId);
    }
    event.preventDefault();
    nav.scrollLeft = startScroll - distance;
  }, { passive: false });

  const finishDrag = (event) => {
    if (event.pointerId !== pointerId) return;
    if (nav.hasPointerCapture(pointerId)) nav.releasePointerCapture(pointerId);
    pointerId = null;
    dragging = false;
    nav.classList.remove("is-dragging");
  };

  window.addEventListener("pointerup", finishDrag);
  window.addEventListener("pointercancel", finishDrag);
  nav.addEventListener("lostpointercapture", finishDrag);
  nav.addEventListener("click", (event) => {
    if (!suppressClick || event.detail === 0) return;
    event.preventDefault();
    event.stopPropagation();
    suppressClick = false;
  }, true);
  nav.addEventListener("dragstart", (event) => event.preventDefault());

  updateDragAvailability();
  if ("ResizeObserver" in window) {
    new ResizeObserver(updateDragAvailability).observe(nav);
  } else {
    window.addEventListener("resize", updateDragAvailability, { passive: true });
  }
});
