const authStatus = document.getElementById("authStatus");
const dashboardContent = document.getElementById("dashboardContent");
const errorAlert = document.getElementById("errorAlert");
const successAlert = document.getElementById("successAlert");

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

function logout() {
    sessionStorage.removeItem("access_token");
    window.location.href = "/login";
}

async function loadDashboard() {
    const token = sessionStorage.getItem("access_token");

    if (!token) {
        window.location.href = "/login";
        return;
    }

    try {
        const response = await fetch("/calculations", {
            method: "GET",
            headers: {
                "Authorization": `Bearer ${token}`
            }
        });

        if (response.status === 401) {
            logout();
            return;
        }

        if (!response.ok) {
            throw new Error("Unable to load account information.");
        }

        const calculations = await response.json();

        authStatus.textContent = "You are authenticated.";

        document.getElementById("calculationCount").textContent =
            `Saved calculations: ${calculations.length}`;

        dashboardContent.classList.remove("hidden");

        showSuccess("Your account was loaded successfully.");

    } catch (error) {
        authStatus.textContent = "Unable to verify your session.";
        showError(error.message);
    }
}

document.getElementById("logoutButton")
    .addEventListener("click", logout);

loadDashboard();
