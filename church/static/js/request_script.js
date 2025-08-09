


document.addEventListener("DOMContentLoaded", function () {
  const wrap = document.querySelector("#req_wrap");
  if (!wrap) return;

  const swipers = wrap.querySelectorAll(".change_bg");
  const form = wrap.querySelector("form");
  let currentIndex = 0;

  // true = chevrons ignore validation, false = chevrons validate
  const bypassValidationOnChevron = true;

  // Prevent multiple bindings (in case this script runs twice)
  if (wrap._chevronsBound) return;
  wrap._chevronsBound = true;

  // Navigation lock tied to real animation end
  let navLocked = false;
  function lockUntilAnimationEnds() {
    if (navLocked) return;
    navLocked = true;

    const active = swipers[currentIndex];
    let released = false;
    const release = () => {
      if (released) return;
      released = true;
      navLocked = false;
      active?.removeEventListener("animationend", release);
      active?.removeEventListener("transitionend", release);
    };

    // Release when the active slide finishes its enter animation/transition
    active?.addEventListener("animationend", release, { once: true });
    active?.addEventListener("transitionend", release, { once: true });
    // Fallback in case no events fire
    setTimeout(release, 800);
  }

  function updateChevronState() {
    // Disable back (up/left) at first slide
    const prevChevrons = wrap.querySelectorAll(".bi-chevron-up, .bi-chevron-left");
    prevChevrons.forEach(icon => {
      const ctrl = icon.closest("button, a") || icon;
      if (currentIndex === 0) {
        ctrl.classList.add("disabled");
        ctrl.setAttribute("aria-disabled", "true");
        ctrl.style.pointerEvents = "none";
        ctrl.style.opacity = "0.5";
      } else {
        ctrl.classList.remove("disabled");
        ctrl.removeAttribute("aria-disabled");
        ctrl.style.pointerEvents = "";
        ctrl.style.opacity = "";
      }
    });

    // Disable forward (down) at last slide
    const nextChevrons = wrap.querySelectorAll(".bi-chevron-down");
    nextChevrons.forEach(icon => {
      const ctrl = icon.closest("button, a") || icon;
      if (currentIndex === swipers.length - 1) {
        ctrl.classList.add("disabled");
        ctrl.setAttribute("aria-disabled", "true");
        ctrl.style.pointerEvents = "none";
        ctrl.style.opacity = "0.5";
      } else {
        ctrl.classList.remove("disabled");
        ctrl.removeAttribute("aria-disabled");
        ctrl.style.pointerEvents = "";
        ctrl.style.opacity = "";
      }
    });
  }

  function showSwiper(index, from = currentIndex) {
    index = Math.max(0, Math.min(index, swipers.length - 1));

    swipers.forEach((swiper, i) => {
      swiper.classList.remove(
        "active",
        "slide-in-right",
        "slide-out-left",
        "slide-in-left",
        "slide-out-right"
      );

      if (i === index) {
        swiper.classList.add("active", index > from ? "slide-in-right" : "slide-in-left");
      } else if (i < index) {
        swiper.classList.add("slide-out-left");
      } else {
        swiper.classList.add("slide-out-right");
      }
    });

    currentIndex = index;

    const firstField = swipers[currentIndex].querySelector("input, textarea, select");
    if (firstField) firstField.focus({ preventScroll: true });

    updateChevronState();
  }

  function isSlideValid(swiper) {
    const fields = swiper.querySelectorAll("input, textarea, select");
    if (fields.length === 0) return true;

    for (const el of fields) {
      if (typeof el.checkValidity === "function") {
        if (!el.checkValidity()) return false;
      } else {
        if (el.hasAttribute("required") && (el.value ?? "").trim() === "") return false;
      }
    }
    return true;
  }

  function showError(swiper) {
    const error = swiper.querySelector(".error-msg");
    if (error) error.style.display = "block";
  }

  function hideError(swiper) {
    const error = swiper.querySelector(".error-msg");
    if (error) error.style.display = "none";
  }

  function goToNext(force = false) {
    if (navLocked) return;
    const currentSwiper = swipers[currentIndex];
    if (force || isSlideValid(currentSwiper)) {
      hideError(currentSwiper);
      if (currentIndex < swipers.length - 1) {
        const from = currentIndex;
        showSwiper(currentIndex + 1, from);
        lockUntilAnimationEnds();
      }
    } else {
      showError(currentSwiper);
    }
  }

  function goToPrevious() {
    if (navLocked) return;
    const newIndex = Math.max(0, currentIndex - 1);
    if (newIndex !== currentIndex) {
      const from = currentIndex;
      showSwiper(newIndex, from);
      lockUntilAnimationEnds();
    }
  }

  // OK & Submit buttons (desktop & mobile) — enforce validation
  wrap.querySelectorAll(".btn_wrap button, .btn_wrap_small button").forEach((btn) => {
    btn.addEventListener("click", function (e) {
      const currentSwiper = swipers[currentIndex];

      if (this.type === "submit") {
        if (isSlideValid(currentSwiper)) {
          hideError(currentSwiper);
          if (form && typeof form.requestSubmit === "function") {
            form.requestSubmit();
          } else if (form) {
            form.submit();
          }
        } else {
          e.preventDefault();
          showError(currentSwiper);
        }
      } else {
        e.preventDefault();
        goToNext(false); // OK button respects validation
      }
    });
  });

  // Single delegated chevron listener (capture phase).
  // Up and left are identical: both go back one slide.
  wrap.addEventListener("click", function (e) {
    const down = e.target.closest(".bi-chevron-down");
    const up = e.target.closest(".bi-chevron-up");
    const left = e.target.closest(".bi-chevron-left");
    if (!down && !up && !left) return;

    // Stop other handlers (buttons/links wrapping the icons)
    e.preventDefault();
    e.stopPropagation();
    e.stopImmediatePropagation();

    if (down) {
      // Ignore if disabled at last slide
      const ctrl = down.closest("button, a") || down;
      if (ctrl.classList.contains("disabled") || ctrl.getAttribute("aria-disabled") === "true") return;
      goToNext(bypassValidationOnChevron);
      return;
    }

    // Handle back for both up and left identically
    const backIcon = up || left;
    const backCtrl = backIcon.closest("button, a") || backIcon;
    // Ignore if disabled at first slide
    if (backCtrl.classList.contains("disabled") || backCtrl.getAttribute("aria-disabled") === "true") return;
    goToPrevious();
  }, true); // capture = true

  // Small/large layout toggle
  function toggleButtonView() {
    const isSmallScreen = window.innerWidth < 768;
    wrap.querySelectorAll(".btn_wrap").forEach((el) => {
      el.style.display = isSmallScreen ? "none" : "block";
    });
    wrap.querySelectorAll(".btn_wrap_small").forEach((el) => {
      el.style.display = isSmallScreen ? "block" : "none";
    });
  }

  window.addEventListener("resize", toggleButtonView);
  toggleButtonView();

  // Initialize
  showSwiper(0);
  updateChevronState();
});
