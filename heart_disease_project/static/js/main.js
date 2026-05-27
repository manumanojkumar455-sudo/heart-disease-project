// main.js - Frontend JavaScript

// Animate progress bars on page load
document.addEventListener('DOMContentLoaded', function () {

    // Animate all progress bars
    const progressBars = document.querySelectorAll('.progress-fill');
    progressBars.forEach(bar => {
        const width = bar.getAttribute('data-width');
        setTimeout(() => {
            bar.style.width = width + '%';
        }, 300);
    });

    // Animate probability bar on result page
    const probFill = document.querySelector('.probability-fill');
    if (probFill) {
        const prob = probFill.getAttribute('data-prob');
        setTimeout(() => {
            probFill.style.width = prob + '%';
        }, 500);
    }

    // Form validation on predict page
    const form = document.querySelector('.predict-form');
    if (form) {
        form.addEventListener('submit', function (e) {
            const inputs = form.querySelectorAll('input[required], select[required]');
            let valid = true;
            inputs.forEach(input => {
                if (!input.value) {
                    input.style.borderColor = '#e94560';
                    valid = false;
                } else {
                    input.style.borderColor = '#e8e8e8';
                }
            });
            if (!valid) {
                e.preventDefault();
                alert('Please fill in all required fields!');
            } else {
                // Show loading state
                const btn = form.querySelector('.btn-predict');
                btn.textContent = 'Analyzing...';
                btn.disabled = true;
            }
        });
    }

    // Counter animation for stats
    const counters = document.querySelectorAll('.counter');
    counters.forEach(counter => {
        const target = parseInt(counter.getAttribute('data-target'));
        const duration = 2000;
        const step = target / (duration / 16);
        let current = 0;
        const timer = setInterval(() => {
            current += step;
            if (current >= target) {
                counter.textContent = target;
                clearInterval(timer);
            } else {
                counter.textContent = Math.floor(current);
            }
        }, 16);
    });
});