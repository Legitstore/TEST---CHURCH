window.addEventListener('scroll', function () {
    const navbar = document.querySelector('.navbar');
    const scrollTrigger = 340; // px from top when navbar should change

    if (window.scrollY >= scrollTrigger) {
        navbar.classList.add('scrolled');
    } else {
        navbar.classList.remove('scrolled');
    }
});