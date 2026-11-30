const form = document.getElementById("registrationForm");
const errorAlert = document.getElementById("errorAlert");
const successAlert = document.getElementById("successAlert");
const registerButton = document.getElementById("registerButton");

function showError(message) {
    document.getElementById("errorMessage").textContent = message;
    errorAlert.classList.remove("hidden");
    successAlert.classList.add("hidden");
}

function showSuccess(message) {
    document.getElementById("successMessage").textContent = message;
    successAlert.classList.remove("hidden");
    errorAlert.classList.add("hidden");
}

function isValidEmail(email) {
    return /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email);
}

form.addEventListener("submit", async (event) => {
    event.preventDefault();

    errorAlert.classList.add("hidden");
    successAlert.classList.add("hidden");

    const userData = {
        username: form.elements.username.value.trim(),
        email: form.elements.email.value.trim(),
        password: form.elements.password.value,
        confirm_password: form.elements.confirm_password.value
    };

    if (userData.username.length < 3 ||
        userData.username.length > 50) {
        showError("Username must contain between 3 and 50 characters.");
        return;
    }

    if (!isValidEmail(userData.email)) {
        showError("Please enter a valid email address.");
        return;
    }

    if (userData.password.length < 8) {
        showError("Password must contain at least 8 characters.");
        return;
    }

    if (userData.password !== userData.confirm_password) {
        showError("Passwords do not match.");
        return;
    }

    registerButton.disabled = true;
    registerButton.textContent = "Registering...";

    try {
        const response = await fetch("/register", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(userData)
        });

        const data = await response.json();

        if (!response.ok) {
            const message = Array.isArray(data.detail)
                ? data.detail.map(item => item.msg).join("; ")
                : data.detail || "Registration failed.";

            showError(message);
            return;
        }

        showSuccess("Registration successful! You can now log in.");
        form.reset();

    } catch (error) {
        showError("Unable to connect to the server. Please try again.");
    } finally {
        registerButton.disabled = false;
        registerButton.textContent = "Register";
    }
});
