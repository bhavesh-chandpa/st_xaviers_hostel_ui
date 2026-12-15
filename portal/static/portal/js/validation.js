document.addEventListener("DOMContentLoaded", () => {
    const forms = document.querySelectorAll("form[data-validate]");

    forms.forEach((form) => {
        form.addEventListener("submit", (event) => {
            let formIsValid = true;

            form.querySelectorAll("input[required], textarea[required], select[required]")
                .forEach((field) => {
                    const errorElement = field.parentElement.querySelector(".field-error");
                    let errorMessage = "";

                    if (!field.value.trim()) {
                        errorMessage = "This field is required.";
                    } else if (field.type === "email" && !field.validity.valid) {
                        errorMessage = "Enter a valid email address.";
                    } else if (field.minLength > 0 && field.value.length < field.minLength) {
                        errorMessage = "Enter at least " + field.minLength + " characters.";
                    }

                    field.classList.toggle("is-invalid", Boolean(errorMessage));

                    if (errorElement) {
                        errorElement.textContent = errorMessage;
                    }

                    if (errorMessage) {
                        formIsValid = false;
                    }
                });

            const password = form.querySelector('input[name="password1"]');
            const confirmPassword = form.querySelector('input[name="password2"]');

            if (password && confirmPassword && password.value !== confirmPassword.value) {
                const errorElement = confirmPassword.parentElement.querySelector(".field-error");

                confirmPassword.classList.add("is-invalid");
                if (errorElement) {
                    errorElement.textContent = "The passwords do not match.";
                }

                formIsValid = false;
            }

            if (!formIsValid) {
                event.preventDefault();
                form.querySelector(".is-invalid")?.focus();
            }
        });

        form.querySelectorAll("input, textarea, select").forEach((field) => {
            field.addEventListener("input", () => {
                field.classList.remove("is-invalid");

                const errorElement = field.parentElement.querySelector(".field-error");
                if (errorElement) {
                    errorElement.textContent = "";
                }
            });
        });
    });
});
