// let sidebar = document.querySelector("#sidebar");
// let toggleBtn = document.querySelector("#sidebarToggle");
// let closeBtn = document.querySelector("#closeToggle");

// // Toggle open
// toggleBtn.onclick = function () {
//     sidebar.classList.toggle("active");
// };

// // Close on 'X' icon (only on mobile)
// closeBtn.onclick = function () {
//     if (window.innerWidth <= 576) {
//         sidebar.classList.remove("active");
//     }
// };

// // Auto close sidebar when resizing to small screen
// window.addEventListener("resize", function () {
//     if (window.innerWidth <= 576) {
//         sidebar.classList.remove("active");
//     }
// });

// document.addEventListener("DOMContentLoaded", function () {
//     let sidebar = document.querySelector("#sidebar");
//     let toggleBtn = document.querySelector("#sidebarToggle");
//     let iconOpen = document.querySelector("#iconOpen");
//     let iconClose = document.querySelector("#iconClose");
//     let closeBtn = document.querySelector("#closeToggle");

//     // Toggle sidebar and switch icons
//     toggleBtn.onclick = function () {
//         sidebar.classList.toggle("active");

//         if (sidebar.classList.contains("active")) {
//             iconOpen.classList.add("d-none");
//             iconClose.classList.remove("d-none");
//         } else {
//             iconOpen.classList.remove("d-none");
//             iconClose.classList.add("d-none");
//         }
//     };

//     // Close on 'X' icon for small screens
//     if (closeBtn) {
//         closeBtn.onclick = function () {
//             if (window.innerWidth <= 576) {
//                 sidebar.classList.remove("active");
//                 iconOpen.classList.remove("d-none");
//                 iconClose.classList.add("d-none");
//             }
//         };
//     }

//     // Auto-close on resize for small screens
//     window.addEventListener("resize", function () {
//         if (window.innerWidth <= 576) {
//             sidebar.classList.remove("active");
//             iconOpen.classList.remove("d-none");
//             iconClose.classList.add("d-none");
//         }
//     });
// });



document.addEventListener("DOMContentLoaded", function () {
    let sidebar = document.querySelector("#sidebar");
    let toggleBtn = document.querySelector("#sidebarToggle");
    let iconOpen = document.querySelector("#iconOpen");
    let iconClose = document.querySelector("#iconClose");
    let closeBtn = document.querySelector("#closeToggle");

    // Function to update tooltip based on icon
    function updateTooltip() {
        if (sidebar.classList.contains("active")) {
            toggleBtn.setAttribute("title", "Close Sidebar");
        } else {
            toggleBtn.setAttribute("title", "Open Sidebar");
        }
    }

    // Initial tooltip state
    updateTooltip();

    // Toggle sidebar and icons
    toggleBtn.onclick = function () {
        sidebar.classList.toggle("active");

        iconOpen.classList.toggle("d-none");
        iconClose.classList.toggle("d-none");

        updateTooltip();
    };

    // Optional: Close on 'X' icon for mobile
    if (closeBtn) {
        closeBtn.onclick = function () {
            if (window.innerWidth <= 576) {
                sidebar.classList.remove("active");
                iconOpen.classList.remove("d-none");
                iconClose.classList.add("d-none");
                updateTooltip();
            }
        };
    }

    // Auto-close on resize
    window.addEventListener("resize", function () {
        if (window.innerWidth <= 576) {
            sidebar.classList.remove("active");
            iconOpen.classList.remove("d-none");
            iconClose.classList.add("d-none");
            updateTooltip();
        }
    });
});




document.addEventListener("DOMContentLoaded", function () {
    const buttons = document.querySelectorAll('.form_card a[data-target]');
    const cards = document.querySelectorAll('.card_content');

    buttons.forEach(function (button) {
        button.addEventListener('click', function (e) {
            e.preventDefault();

            const targetId = this.getAttribute('data-target');

            // Show the selected card and hide others
            cards.forEach(function (card) {
                card.style.display = (card.id === targetId) ? 'block' : 'none';
            });

            // Remove 'active' from all buttons
            buttons.forEach(btn => btn.classList.remove('active'));

            // Add 'active' to clicked button
            this.classList.add('active');
        });
    });
});
