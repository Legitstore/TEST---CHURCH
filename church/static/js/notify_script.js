


// function markNotificationAsRead(id) {
//     fetch(`/ajax/notifications/mark_read/${id}/`, {
//         method: 'POST',
//         headers: {
//             'X-CSRFToken': getCookie('csrftoken'),
//             'Content-Type': 'application/json'
//         }
//     })
//     .then(res => res.json())
//     .then(data => {
//         if (data.status === 'success') {
//             const badge = document.getElementById("note_total_count");
//             if (badge) {
//                 if (data.unread_count > 0) {
//                     badge.textContent = data.unread_count;
//                     badge.style.display = 'inline-block';
//                 } else {
//                     badge.style.display = 'none';
//                 }
//             }
//         }
//     });
// }


function getCookie(name) {
    let cookieValue = null;
    if (document.cookie && document.cookie !== '') {
        const cookies = document.cookie.split(';');
        for (let cookie of cookies) {
            const [key, value] = cookie.trim().split('=');
            if (key === name) {
                cookieValue = decodeURIComponent(value);
                break;
            }
        }
    }
    return cookieValue;
}

function markNotificationAsRead(notificationId) {
    fetch(`/ajax/notifications/mark_read/${notificationId}/`, {
        method: 'POST',
        headers: {
            'X-CSRFToken': getCookie('csrftoken'),
            'Content-Type': 'application/json',
        }
    })
    .then(res => res.json())
    .then(data => {
        if (data.status === 'success') {
            const badge = document.getElementById("note_total_count");
            if (badge) {
                if (data.unread_count > 0) {
                    badge.textContent = data.unread_count;
                } else {
                    badge.style.display = 'none';
                }
            }
        }
    })
    .catch(err => console.error("Error:", err));
}