


document.addEventListener('DOMContentLoaded', function () {
    function formatRelativeTime(dateString) {
        const now = new Date();
        const msgDate = new Date(dateString);
        const seconds = Math.floor((now - msgDate) / 1000);

        if (seconds < 60) return `${seconds}s `;
        const minutes = Math.floor(seconds / 60);
        if (minutes < 60) return `${minutes}m `;
        const hours = Math.floor(minutes / 60);
        if (hours < 24) return `${hours}h `;
        const days = Math.floor(hours / 24);
        if (days === 1) return `Yesterday`;
        if (days < 8) return `${days}d ago`;
        const weeks = Math.floor(days / 7);
        return `${weeks} week${weeks > 1 ? 's' : ''} ago`;
    }

    function updateTimestamps() {
        const elements = document.querySelectorAll('.timestamp');
        elements.forEach(el => {
            const timeString = el.getAttribute('data-timestamp');
            if (timeString) {
                el.textContent = formatRelativeTime(timeString);
            }
        });
    }

    updateTimestamps('.timestamp');

    // // Update timestamps every 10 seconds
    setInterval(updateTimestamps, 100);
    updateTimestamps(); // Initial run
   

});
