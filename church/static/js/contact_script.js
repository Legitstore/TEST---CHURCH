
window.addEventListener("scroll", function () {
    const header = document.querySelector(".contact_header");
    const navbar = document.querySelector(".contact_navbar");

    if (window.scrollY > 50) {
        header.classList.add("header-hidden");
        navbar.classList.add("navbar-fixed", "navbar-visible");
    } else {
        header.classList.remove("header-hidden");
        navbar.classList.remove("navbar-fixed", "navbar-visible");
    }
});