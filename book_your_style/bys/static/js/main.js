// Form validation
(function () {
    'use strict';
    window.addEventListener('load', function () {
        var forms = document.getElementsByClassName('needs-validation');
        Array.prototype.filter.call(forms, function (form) {
            form.addEventListener('submit', function (event) {
                if (form.checkValidity() === false) {
                    event.preventDefault();
                    event.stopPropagation();
                }
                form.classList.add('was-validated');
            }, false);
        });
    }, false);
})();

// Time-slot picker (example functionality)
function initializeTimeSlotPicker() {
    const timeSlotInput = document.getElementById('start_time');
    if (timeSlotInput) {
        timeSlotInput.addEventListener('change', function () {
            console.log('Selected time:', timeSlotInput.value);
        });
    }
}

document.addEventListener('DOMContentLoaded', initializeTimeSlotPicker);