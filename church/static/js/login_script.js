

// ============== ORIGINAL ============== 
// Wait until the DOM is fully loaded
// document.addEventListener('DOMContentLoaded', function () {
//     // 🔹 Get the login button that opens the modal
//     const btn = document.getElementById('btnOpenLoginForm');

//     // 🔹 If the button exists, set up a click event
//     if (btn) {
//         btn.addEventListener('click', function (e) {
//             e.preventDefault(); // Prevent default link behavior
//             const url = this.dataset.url; // Get the data-url attribute (should point to login form HTML)

//             // 🔸 If no URL is found, log an error and stop
//             if (!url) {
//                 console.error('Login modal data-url is missing');
//                 return;
//             }

//             // 🔹 Fetch the login/signup modal HTML via AJAX
//             fetch(url, {
//                 headers: { 'X-Requested-With': 'XMLHttpRequest' } // Inform server it's AJAX
//             })
//             .then(response => response.text()) // Parse the response as HTML
//             .then(html => {
//                 document.getElementById('modalContainer').innerHTML = html; // Inject modal HTML
//                 setupModalBehavior(); // Setup modal UI toggling
//                 setupAjaxForms(); // Setup AJAX form logic for login/signup
//             });
//         });
//     }

//     // 🔷 Handles modal UI behavior (switching between login and signup)
//     function setupModalBehavior() {
//         const modal = document.getElementById('loginModal'); // Get modal element
//         const loginCard = modal.querySelector('.login-card'); // Login form section
//         const signupCard = modal.querySelector('.signup-card'); // Signup form section

//         modal.style.display = 'flex'; // Show modal
//         document.body.classList.add('modal-open'); // Optional: prevent background scroll
//         loginCard.style.display = 'block'; // Show login by default
//         signupCard.style.display = 'none'; // Hide signup initially

//         // 🔸 Close modal when clicking close buttons
//         modal.querySelectorAll('.close-modal').forEach(btn => {
//             btn.addEventListener('click', (e) => {
//                 e.preventDefault();
//                 modal.style.display = 'none';
//                 document.body.classList.remove('modal-open');
//             });
//         });

//         // 🔸 Switch to signup form
//         modal.querySelector('#switchToSignup')?.addEventListener('click', (e) => {
//             e.preventDefault();
//             loginCard.style.display = 'none';
//             signupCard.style.display = 'block';
//         });

//         // 🔸 Switch back to login form
//         modal.querySelector('#switchToLogin')?.addEventListener('click', (e) => {
//             e.preventDefault();
//             signupCard.style.display = 'none';
//             loginCard.style.display = 'block';
//         });
//     }

//     // 🔷 Handles AJAX submission for both forms
//     function setupAjaxForms() {
//         const modal = document.getElementById('loginModal');
//         const loginForm = modal.querySelector('form[action$="login"]:not(#signup-form)'); // Login form
//         const signupForm = modal.querySelector('#signup-form'); // Signup form
//         const modalContainer = document.getElementById('modalContainer');

//         // 🟢 AJAX SIGNUP SUBMISSION
//         if (signupForm) {
//             signupForm.addEventListener('submit', function (e) {
//                 e.preventDefault();
//                 const formData = new FormData(this);
//                 formData.append('submit_reg', 'true'); // Needed to differentiate logic in the Django view

//                 fetch(this.action, {
//                     method: 'POST',
//                     headers: { 'X-Requested-With': 'XMLHttpRequest' },
//                     body: formData
//                 })
//                 .then(res => res.json()) // Parse JSON response
//                 .then(data => {
//                     if (data.status === 'success') {
//                         // ✅ Show success message and switch to login form
//                         alertify.success(data.message || "Account created successfully!");
//                         modal.querySelector('.login-card').style.display = 'block';
//                         modal.querySelector('.signup-card').style.display = 'none';
//                     } else {
//                         // ❌ Show error message
//                         alertify.error(data.message || "Signup failed.");
//                     }
//                 })
//                 .catch(() => {
//                     alertify.error("Something went wrong during signup.");
//                 });
//             });
//         }

//         // 🟢 AJAX LOGIN SUBMISSION
//         if (loginForm) {
//             loginForm.addEventListener('submit', function (e) {
//                 e.preventDefault();
//                 const formData = new FormData(this);
//                 formData.append('submit_login', 'true'); // Needed to differentiate logic in Django view

//                 fetch(this.action, {
//                     method: 'POST',
//                     headers: { 'X-Requested-With': 'XMLHttpRequest' },
//                     body: formData
//                 })
//                 .then(response => response.json()) // Parse JSON response
//                 .then(data => {
//                     if (data.status === 'success') {
//                         // ✅ Login was successful
//                         alertify.success(data.message || "Login successful!");
//                         // 🔸 Open dashboard in new tab (if URL was sent)
//                         if (data.new_tab && data.redirect_url) {
//                             window.open(data.redirect_url, '_blank');
//                         }
//                         // 🔸 Refresh current page to reflect login state
//                         window.location.reload();
//                     } else {
//                         // ❌ Login failed
//                         alertify.error(data.message || "Login failed.");
//                     }
//                 })
//                 .catch(error => {
//                     console.error('Login error:', error);
//                     alertify.error("An unexpected error occurred.");
//                 });
//             });
//         }
//     }
// });




document.addEventListener('DOMContentLoaded', function () {
    // 🔹 Get the login button that opens the modal
    const btn = document.getElementById('btnOpenLoginForm');

    // 🔹 If the button exists, set up a click event
    if (btn) {
        btn.addEventListener('click', function (e) {
            e.preventDefault(); // Prevent default link behavior
            const url = this.dataset.url; // Get the data-url attribute (should point to login form HTML)

            // 🔸 If no URL is found, log an error and stop
            if (!url) {
                console.error('Login modal data-url is missing');
                return;
            }

            // 🔹 Fetch the login/signup modal HTML via AJAX
            fetch(url, {
                headers: { 'X-Requested-With': 'XMLHttpRequest' } // Inform server it's AJAX
            })
            .then(response => response.text()) // Parse the response as HTML
            .then(html => {
                document.getElementById('modalContainer').innerHTML = html; // Inject modal HTML
                setupModalBehavior(); // Setup modal UI toggling
                setupAjaxForms(); // Setup AJAX form logic for login/signup
            });
        });
    }

    // 🔷 Handles modal UI behavior (switching between login and signup)
    function setupModalBehavior() {
        const modal = document.getElementById('loginModal'); // Get modal element
        const loginCard = modal.querySelector('.login-card'); // Login form section
        const signupCard = modal.querySelector('.signup-card'); // Signup form section

        modal.style.display = 'flex'; // Show modal
        document.body.classList.add('modal-open'); // Optional: prevent background scroll
        loginCard.style.display = 'block'; // Show login by default
        signupCard.style.display = 'none'; // Hide signup initially

        // 🔸 Close modal when clicking close buttons
        modal.querySelectorAll('.close-modal').forEach(btn => {
            btn.addEventListener('click', (e) => {
                e.preventDefault();
                modal.style.display = 'none';
                document.body.classList.remove('modal-open');
            });
        });

        // 🔸 Switch to signup form
        modal.querySelector('#switchToSignup')?.addEventListener('click', (e) => {
            e.preventDefault();
            loginCard.style.display = 'none';
            signupCard.style.display = 'block';
        });

        // 🔸 Switch back to login form
        modal.querySelector('#switchToLogin')?.addEventListener('click', (e) => {
            e.preventDefault();
            signupCard.style.display = 'none';
            loginCard.style.display = 'block';
        });
    }

    // 🔷 Handles AJAX submission for both forms
    function setupAjaxForms() {
        const modal = document.getElementById('loginModal');
        const loginForm = modal.querySelector('form[action$="login"]:not(#signup-form)'); // Login form
        const signupForm = modal.querySelector('#signup-form'); // Signup form

        function clearFieldErrors(form) {
            form.querySelectorAll('.error-message').forEach(e => e.remove());
        }

        function showFieldErrors(form, errors) {
            for (const [fieldName, errorList] of Object.entries(errors)) {
                const input = form.querySelector(`[name="${fieldName}"]`);
                if (input) {
                    const errorEl = document.createElement('div');
                    errorEl.classList.add('error-message', 'text-danger', 'small');
                    errorEl.textContent = errorList.join(', ');
                    input.insertAdjacentElement('afterend', errorEl);
                }
            }
        }

        // 🟢 AJAX SIGNUP SUBMISSION
        if (signupForm) {
            signupForm.addEventListener('submit', function (e) {
                e.preventDefault();
                clearFieldErrors(this);
                const formData = new FormData(this);
                formData.append('submit_reg', 'true'); // Needed to differentiate logic in the Django view

                fetch(this.action, {
                    method: 'POST',
                    headers: { 'X-Requested-With': 'XMLHttpRequest' },
                    body: formData
                })
                .then(res => res.json()) // Parse JSON response
                .then(data => {
                    if (data.status === 'success') {
                        // ✅ Show success message and switch to login form
                        alertify.success(data.message || "Account created successfully!");
                        modal.querySelector('.login-card').style.display = 'block';
                        modal.querySelector('.signup-card').style.display = 'none';
                    } else {
                        // ❌ Show error messages
                        alertify.error(data.message || "Signup failed.");
                        if (data.errors) showFieldErrors(this, data.errors);
                    }
                })
                .catch(() => {
                    alertify.error("Something went wrong during signup.");
                });
            });
        }

        // 🟢 AJAX LOGIN SUBMISSION
        if (loginForm) {
            loginForm.addEventListener('submit', function (e) {
                e.preventDefault();
                clearFieldErrors(this);
                const formData = new FormData(this);
                formData.append('submit_login', 'true'); // Needed to differentiate logic in Django view

                fetch(this.action, {
                    method: 'POST',
                    headers: { 'X-Requested-With': 'XMLHttpRequest' },
                    body: formData
                })
                .then(response => response.json()) // Parse JSON response
                .then(data => {
                    if (data.status === 'success') {
                        // ✅ Login was successful
                        alertify.success(data.message || "Login successful!");
                        // 🔸 Open dashboard in new tab (if URL was sent)
                        if (data.new_tab && data.redirect_url) {
                            window.open(data.redirect_url, '_blank');
                        }
                        // 🔸 Refresh current page to reflect login state
                        window.location.reload();
                    } else {
                        // ❌ Login failed
                        alertify.error(data.message || "Login failed.");
                        if (data.errors) showFieldErrors(this, data.errors);
                    }
                })
                .catch(error => {
                    console.error('Login error:', error);
                    alertify.error("An unexpected error occurred.");
                });
            });
        }
    }
});




