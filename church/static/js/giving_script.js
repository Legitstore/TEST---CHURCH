


document.querySelectorAll('[data-target]').forEach(button => {
    button.addEventListener('click', function () {
        // Hide all sections
        document.querySelectorAll('.giving_inner2 .content-section').forEach(section => {
            section.style.display = 'none';
        });

        // Get the target section id
        const targetId = this.getAttribute('data-target');
        const targetSection = document.getElementById(targetId);

        // Show the target section
        if (targetSection) {
            targetSection.style.display = 'block';
        }
    });
});

// Handle "Go Back" functionality for all .go-back-btn links
document.querySelectorAll('.go-back-btn').forEach(button => {
    button.addEventListener('click', function () {
        // Hide all content sections
        document.querySelectorAll('.giving_inner2 .content-section').forEach(section => {
            section.style.display = 'none';
        });

        // Show the default section (card)
        const defaultSection = document.getElementById('card');
        if (defaultSection) {
            defaultSection.style.display = 'block';
        }
    });
});




//777777777777777777777777777
// Handle USSD selector change
const ussdSelect = document.getElementById('ussdSelector');
const ussdSections = document.querySelectorAll('.ussd-section');

ussdSelect.addEventListener('change', function () {
    const selectedId = this.value;

    // Hide all bank sections
    ussdSections.forEach(section => {
        section.style.display = 'none';
    });

    // Show the selected one
    const selectedSection = document.getElementById(selectedId);
    if (selectedSection) {
        selectedSection.style.display = 'block';
    }
});


// <!-- BANK  TRANSFER -->
// Handle USSD selector change
const bankSelect = document.getElementById('bankSelector');
const bankSections = document.querySelectorAll('.bank-section');

bankSelect.addEventListener('change', function () {
    const selectedId = this.value;

    // Hide all bank sections
    bankSections.forEach(section => {
        section.style.display = 'none';
    });

    // Show the selected one
    const selectedSection = document.getElementById(selectedId);
    if (selectedSection) {
        selectedSection.style.display = 'block';
    }
});


// <!--INTERNATIONAL BANK  TRANSFER -->

// Handle USSD selector change
const bankintSelect = document.getElementById('bankintSelector');
const bankintSections = document.querySelectorAll('.bankint-section');

bankintSelect.addEventListener('change', function () {
    const selectedId = this.value;

    // Hide all bank sections
    bankintSections.forEach(section => {
        section.style.display = 'none';
    });

    // Show the selected one
    const selectedSection = document.getElementById(selectedId);
    if (selectedSection) {
        selectedSection.style.display = 'block';
    }
});
