document.addEventListener('DOMContentLoaded', function () {
    document.querySelectorAll('form[data-prevent-double-submit]').forEach(function (form) {
        form.addEventListener('submit', function () {
            const submitButton = form.querySelector('button[type="submit"]');

            if (!submitButton || submitButton.disabled) {
                return;
            }

            submitButton.disabled = true;
            submitButton.dataset.originalText = submitButton.textContent.trim();
            submitButton.textContent = 'Saving…';
        });
    });
});
