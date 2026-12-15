document.addEventListener("DOMContentLoaded", () => {
    const forms = document.querySelectorAll(".validated-form");

    function setFieldError(field, message) {
        field.classList.toggle("is-invalid", Boolean(message));
        field.setAttribute("aria-invalid", message ? "true" : "false");

        const wrapper = field.closest(".form-field");
        const errorElement = wrapper?.querySelector(".field-error:not(.server-error)");
        if (errorElement) errorElement.textContent = message || "";
    }

    function validateField(field) {
        if (field.disabled || field.type === "hidden" || field.type === "submit") {
            return true;
        }

        const value = field.value.trim();
        let message = "";

        if (field.required && !value) {
            message = "This field is required.";
        } else if (value && field.type === "email") {
            const emailPattern = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;
            if (!emailPattern.test(value)) message = "Enter a valid email address.";
        } else if (value && field.minLength > 0 && value.length < field.minLength) {
            message = `Enter at least ${field.minLength} characters.`;
        } else if (value && field.maxLength > 0 && value.length > field.maxLength) {
            message = `Use no more than ${field.maxLength} characters.`;
        }

        const fieldName = (field.name || "").toLowerCase();
        if (!message && value && (fieldName.includes("phone") || fieldName.includes("contact"))) {
            const digits = value.replace(/\D/g, "");
            if (digits.length !== 10) message = "Enter a valid 10-digit mobile number.";
        }

        if (!message && value && field.type === "date") {
            const dateValue = new Date(`${value}T00:00:00`);
            if (Number.isNaN(dateValue.getTime())) message = "Enter a valid date.";
        }

        setFieldError(field, message);
        return !message;
    }

    forms.forEach((form) => {
        const fields = Array.from(form.querySelectorAll("input, textarea, select"))
            .filter((field) => field.type !== "hidden" && field.type !== "submit");

        fields.forEach((field) => {
            field.addEventListener("blur", () => validateField(field));
            field.addEventListener("input", () => {
                if (field.classList.contains("is-invalid")) validateField(field);
                updatePasswordMatch(form);
            });
            field.addEventListener("change", () => validateField(field));
        });

        form.addEventListener("submit", (event) => {
            let isValid = true;

            fields.forEach((field) => {
                if (!validateField(field)) isValid = false;
            });

            const passwordOne = form.querySelector('input[name="password1"]');
            const passwordTwo = form.querySelector('input[name="password2"]');
            if (passwordOne && passwordTwo && passwordOne.value !== passwordTwo.value) {
                setFieldError(passwordTwo, "The two passwords do not match.");
                isValid = false;
            }

            const startDate = form.querySelector('input[name="start_date"]');
            const endDate = form.querySelector('input[name="end_date"]');
            if (startDate?.value && endDate?.value && endDate.value < startDate.value) {
                setFieldError(endDate, "End date cannot be before the start date.");
                isValid = false;
            }

            if (!isValid) {
                event.preventDefault();
                const firstInvalid = form.querySelector(".is-invalid");
                firstInvalid?.focus();
            }
        });
    });

    function updatePasswordMatch(form) {
        const passwordOne = form.querySelector('input[name="password1"]');
        const passwordTwo = form.querySelector('input[name="password2"]');
        if (!passwordOne || !passwordTwo || !passwordTwo.value) return;

        if (passwordOne.value !== passwordTwo.value) {
            setFieldError(passwordTwo, "The two passwords do not match.");
        } else {
            setFieldError(passwordTwo, "");
        }
    }

    document.querySelectorAll("[data-password-toggle]").forEach((button) => {
        button.addEventListener("click", () => {
            const input = button.closest(".password-field")?.querySelector("input");
            if (!input) return;
            const shouldShow = input.type === "password";
            input.type = shouldShow ? "text" : "password";
            button.textContent = shouldShow ? "Hide" : "Show";
            button.setAttribute("aria-label", shouldShow ? "Hide password" : "Show password");
        });
    });

    document.querySelectorAll("[data-char-counter]").forEach((counter) => {
        const field = counter.closest(".form-field")?.querySelector("textarea, input");
        if (!field) return;
        const maxLength = Number(counter.dataset.charCounter) || 500;

        function updateCount() {
            counter.textContent = `${field.value.length} / ${maxLength}`;
        }
        field.addEventListener("input", updateCount);
        updateCount();
    });
});
