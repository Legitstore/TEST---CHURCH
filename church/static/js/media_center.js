

// <!--  TOGGLE SERMON SECTION -->

 document.addEventListener("DOMContentLoaded", function () {
    const selectors = document.querySelectorAll('#sermonSelector');

    selectors.forEach(function (selector) {
        selector.addEventListener('click', function () {
            const sermonSection = this.nextElementSibling;

            // Get the plus and dash icons
            const plusIcon = this.querySelector('.bi-plus');
            const dashIcon = this.querySelector('.bi-dash');

            // Toggle open class
            if (sermonSection.classList.contains('open')) {
                sermonSection.classList.remove('open');
                this.classList.remove('active');

                // Show plus, hide dash
                plusIcon.style.display = 'block';
                dashIcon.style.display = 'none';
            } else {
                sermonSection.classList.add('open');
                this.classList.add('active');

                // Show dash, hide plus
                plusIcon.style.display = 'none';
                dashIcon.style.display = 'block';
            }
        });
    });
});


// <!-- Plyr JS -->
document.addEventListener('DOMContentLoaded', () => {
    const players = Plyr.setup('.player');
});

// <!-- ! TO STOP THE CURRENT AUDIO PLAYING AND PLAY THE ONE YOU CLICKED ON -->
// document.addEventListener('DOMContentLoaded', () => {
//     const players = Plyr.setup('.player', {
//         controls: ['play', 'progress', 'current-time', 'mute', 'volume', 'settings'],
//     });

//     // Prevent multiple audios from playing
//     players.forEach(player => {
//         player.on('play', () => {
//             players.forEach(other => {
//                 if (other !== player) {
//                     other.pause();
//                 }
//             });
//         });
//     });
// });

document.addEventListener('DOMContentLoaded', () => {
    const players = Plyr.setup('.player', {
        controls: ['play', 'progress', 'current-time', 'mute', 'volume', 'settings'],
    });

     if (Array.isArray(players)) {
    players.forEach(player => {
        // same as above
    });
    } else if (players) {
        // only one player returned
        players.on('play', () => {
            console.log('Playing:', players);
            // no need to pause others
        });
    }


    console.log('Plyr initialized:', players);

    // Prevent multiple audios from playing at once
    players.forEach(player => {
        player.on('play', () => {
            console.log('Playing:', player);

            players.forEach(other => {
                if (other !== player) {
                    other.pause();
                }
            });
        });
    });
});
