const form = document.getElementById("loginForm");
const errorAlert = document.getElementById("errorAlert");
const successAlert = document.getElementById("successAlert");
const loginButton = document.getElementById("loginButton");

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

form.addEventListener("submit", async (event) => {
    event.preventDefault();

    errorAlert.classList.add("hidden");
    successAlert.classList.add("hidden");

    const credentials = {
        email: form.elements.email.value.trim(),
        password: form.elements.password.value
    };

    if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(credentials.email)) {
        showError("Please enter a valid email address.");
        return;
    }

    if (!credentials.password) {
        showError("Please enter your password.");
        return;
    }

    loginButton.disabled = true;
    loginButton.textContent = "Logging in...";

    try {
        const response = await fetch("/login", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(credentials)
        });

        const data = await response.json();

        if (!response.ok) {
            const message = Array.isArray(data.detail)
                ? data.detail.map(item => item.msg).join("; ")
                : data.detail || "Login failed.";

            showError(message);
            return;
        }

        if (!data.access_token) {
            showError("Authentication token was not received.");
            return;
        }

        sessionStorage.setItem("access_token", data.access_token);

        showSuccess("Login successful! Redirecting to dashboard...");

        form.reset();

        setTimeout(() => {
            window.location.href = "/dashboard";
        }, 1500);

    } catch (error) {
        showError("Unable to connect to the server. Please try again.");
    } finally {
        loginButton.disabled = false;
        loginButton.textContent = "Log in";
    }
});
