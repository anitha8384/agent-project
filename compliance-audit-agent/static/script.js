
document.addEventListener("DOMContentLoaded", function () {

    const uploadForm = document.querySelector("form");

    if (uploadForm) {
        uploadForm.addEventListener("submit", function () {

            const button = uploadForm.querySelector("button");

            button.textContent = "Analyzing Document...";
            button.disabled = true;

        });
    }

});
