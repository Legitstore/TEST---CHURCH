

function loadThread(phone) {
    // Load the message thread into the right side
    fetch(`/ajax/thread/${phone}/`)
        .then(response => response.json())  // ✅ Parse as JSON
        .then(data => {
            document.getElementById('msg_detail_box').innerHTML = data.html;  // ✅ Use data.html

            // ✅ Mark messages as seen
            fetch(`/messages/mark-as-seen/${phone}/`, {
                method: 'POST',
                headers: {
                    'X-CSRFToken': getCookie('csrftoken'),
                    'Content-Type': 'application/json'
                }
            }).then(response => {
                if (response.ok) {
                    const msgCard = document.querySelector(`div[onclick="loadThread('${phone}')"] .msg_count`);
                    
                    if (msgCard) {
                        // ========== ADDED THIS NEW LINES FOR TOTAL_UNSEEN COUNT ======= 
                        const unseenForThisThread = parseInt(msgCard.innerText.trim());
                        // ========== ADDED THIS NEW LINES FOR TOTAL_UNSEEN COUNT end ======= 
                        msgCard.style.display = 'none';

                        // ========== ADDED THIS NEW LINES FOR TOTAL_UNSEEN COUNT ======= 
                        const sidebarBadge = document.querySelector('#side_total_counting');
                        if (sidebarBadge) {
                            let totalUnseen = parseInt(sidebarBadge.innerText.trim());
                            let newTotal = totalUnseen - unseenForThisThread;
                            if (newTotal <= 0) {
                                sidebarBadge.style.display = 'none';
                            }else{
                                sidebarBadge.innerText = newTotal
                            }
                        }

                        // ✅ Navbar Count Update (Top bar)
                        const navbarBadge = document.querySelector('#total_counting');
                        if (navbarBadge) {
                            let totalUnseen = parseInt(navbarBadge.innerText.trim());
                            let newTotal = totalUnseen - unseenForThisThread;
                            if (newTotal <= 0) {
                                navbarBadge.style.display = 'none';
                            }else{
                                navbarBadge.innerText = newTotal
                            }
                        }

                         // ✅ 🔔 Notification Bell Count Update
                        const notifBadge = document.getElementById("note_total_count");
                        if (notifBadge) {
                            let notifCount = parseInt(notifBadge.innerText.trim());
                            let newNotif = notifCount - unseenForThisThread;
                            if (newNotif <= 0) {
                                notifBadge.style.display = 'none';
                            } else {
                                notifBadge.innerText = newNotif;
                            }
                        }
                    }
                }
            });
        });
}



// ✅ Get CSRF token from cookie
function getCookie(name) {
    let cookieValue = null;
    if (document.cookie && document.cookie !== '') {
        const cookies = document.cookie.split(';');
        for (let i = 0; i < cookies.length; i++) {
            const cookie = cookies[i].trim();
            // Cookie string starts with name=
            if (cookie.substring(0, name.length + 1) === (name + '=')) {
                cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
                break;
            }
        }
    }
    return cookieValue;
}