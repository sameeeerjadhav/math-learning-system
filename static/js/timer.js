// Timer functionality for quiz system

/**
 * Start countdown timer for quiz
 * @param {number} duration - Duration in seconds
 * @param {HTMLElement} display - Element to display timer
 */
function startTimer(duration, display) {
    let timer = duration;
    let hours, minutes, seconds;
    
    const interval = setInterval(function () {
        // Calculate hours, minutes, seconds
        hours = parseInt(timer / 3600, 10);
        minutes = parseInt((timer % 3600) / 60, 10);
        seconds = parseInt(timer % 60, 10);

        // Format with leading zeros
        hours = hours < 10 ? "0" + hours : hours;
        minutes = minutes < 10 ? "0" + minutes : minutes;
        seconds = seconds < 10 ? "0" + seconds : seconds;

        // Display in HH:MM:SS format
        display.textContent = hours + ":" + minutes + ":" + seconds;

        // Decrement timer
        if (--timer < 0) {
            clearInterval(interval);
            // Auto-submit quiz when timer reaches 0
            const quizForm = document.getElementById('quiz-form');
            if (quizForm) {
                // Add a hidden input to indicate auto-submit
                const autoSubmitInput = document.createElement('input');
                autoSubmitInput.type = 'hidden';
                autoSubmitInput.name = 'submit_quiz';
                autoSubmitInput.value = 'auto';
                quizForm.appendChild(autoSubmitInput);
                
                // Submit the form
                quizForm.submit();
            }
        }
    }, 1000);
}

// Initialize timer when page loads
document.addEventListener('DOMContentLoaded', function() {
    const timerDisplay = document.getElementById('timer');
    if (timerDisplay) {
        // Get remaining time from data attribute (in seconds)
        const duration = parseInt(timerDisplay.getAttribute('data-duration'));
        if (duration && duration > 0) {
            startTimer(duration, timerDisplay);
        }
    }
});
