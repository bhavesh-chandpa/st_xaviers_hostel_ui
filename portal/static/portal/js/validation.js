document.addEventListener("DOMContentLoaded", () => {
    const forms = document.querySelectorAll("form[data-validate]");

    function showFieldError(field, message) {
        field.classList.toggle("is-invalid", Boolean(message));

        const wrapper = field.closest(".form-field");
        const errorElement = wrapper?.querySelector(".field-error");

        if (errorElement) {
            errorElement.textContent = message;
        }
    }

    function validateField(field) {
        const value = field.value.trim();
        let message = "";

        if (field.required && !value) {
            message = "This field is required.";
        } else if (value && field.type === "email" && !field.validity.valid) {
            message = "Enter a valid email address.";
        } else if (value && field.type === "date") {
            const selectedDate = new Date(value + "T00:00:00");
            const today = new Date();
            today.setHours(0, 0, 0, 0);

            if (selectedDate >= today) {
                message = "Date of birth must be in the past.";
            }
        } else if (value && field.type === "tel") {
            const digitCount = value.replace(/\D/g, "").length;

            if (digitCount < 10 || digitCount > 15) {
                message = "Enter a valid contact number.";
            }
        } else if (value && field.type === "number") {
            const number = Number(value);

            if (!Number.isInteger(number)) {
                message = "Enter a whole number.";
            } else if (number < Number(field.min || 1)) {
                message = "Year of study must be at least 1.";
            }
        }

        showFieldError(field, message);
        return message === "";
    }

    forms.forEach((form) => {
        const fields = Array.from(
            form.querySelectorAll("input, textarea, select")
        );

        fields.forEach((field) => {
            field.addEventListener("blur", () => validateField(field));
            field.addEventListener("change", () => validateField(field));
            field.addEventListener("input", () => {
                if (field.classList.contains("is-invalid")) {
                    validateField(field);
                }
            });
        });

        form.addEventListener("submit", (event) => {
            event.preventDefault();

            let formIsValid = true;

            fields.forEach((field) => {
                if (!validateField(field)) {
                    formIsValid = false;
                }
            });

            if (!formIsValid) {
                form.querySelector(".is-invalid")?.focus();
                return;
            }

            const message = form.querySelector("[data-form-message]");

            if (message) {
                message.classList.remove("hidden");
                message.classList.add("form-message-info");
                message.textContent = form.dataset.demoForm !== undefined
                    ? "This is a design preview. Your information has not been submitted or stored."
                    : "Form preview complete.";
            }
        });
    });
});
