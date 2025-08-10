
document.addEventListener('DOMContentLoaded', () => {
    const modal = document.getElementById('dynamicModal');
    const modalContent = document.getElementById('modalContent');

   
    function openModal(action) {
        const title = document.querySelector("#dynamicModal .modal-title");
        // if (title) {
        //     if (action === 'delete') {
        //         title.textContent = "Delete Details";
        //     } else if (action === 'view') {
        //         title.textContent = "View Details";
        //     } else {
        //         title.textContent = "Edit Details";
        //     }else {
        //         title.textContent = "Profile Details";
        //     }
        // }
        if (title) {
            if (action === 'delete') {
                title.textContent = "Delete Details";
            } else if (action === 'view') {
                title.textContent = "View Details";
            } else if (action === 'edit') {
                title.textContent = "Edit Details";
            } else if (action === 'profile') {
                title.textContent = "Profile Details";
            } else {
                title.textContent = "Details";
            }
        }

    }

    function attachFormHandler() {
        // Handle both edit and delete forms by common class
        document.querySelectorAll('form.ajax-delete-form, form.sermon-forms').forEach(form => {
            form.addEventListener('submit', function (e) {
                e.preventDefault();
                const formData = new FormData(this);

                fetch(this.action, {
                    method: 'POST',
                    body: formData,
                    headers: {
                        'X-Requested-With': 'XMLHttpRequest'
                    }
                })
                .then(res => res.json())
                .then(result => {
                    if (result.success) {
                        modal.style.display = 'none';
                        document.body.classList.remove('modal-open');
                        location.reload(); // Or update UI dynamically
                    } else if (result.html) {
                        modalContent.innerHTML = result.html;
                        attachFormHandler(); // Re-attach after replace
                    }
                });
            });
        });
    }

    document.querySelectorAll('.editBtn').forEach(btn => {
        btn.addEventListener('click', function (e) {
            e.preventDefault();
            const url = this.getAttribute('href');
            const action = this.dataset.action || (url.includes('delete') ? 'delete' : 'edit');

            openModal(action);

            fetch(url, {
                headers: { 'X-Requested-With': 'XMLHttpRequest' }
            })
            .then(res => res.json())
            .then(data => {
                modalContent.innerHTML = data.html;
                modal.style.display = 'flex';
                document.body.classList.add('modal-open');
                attachFormHandler(); // Attach form handler after content loads
            });
        });
    });

    // Close modal
    document.querySelectorAll('.close-modal').forEach(btn => {
        btn.addEventListener('click', () => {
            modal.style.display = 'none';
            document.body.classList.remove('modal-open');
        });
    });
});
