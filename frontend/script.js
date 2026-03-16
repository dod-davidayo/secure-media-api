const API_URL = "http://127.0.0.1:8000"; // Change if backend runs on different port

let token = ""; // Store JWT after login

// --- REGISTER ---
document.getElementById("registerForm").addEventListener("submit", async (e) => {
    e.preventDefault();
    const email = document.getElementById("regEmail").value;
    const password = document.getElementById("regPassword").value;

    const res = await fetch(`${API_URL}/auth/register`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ email, password })
    });

    const data = await res.json();
    document.getElementById("output").textContent = JSON.stringify(data, null, 2);
});

// --- LOGIN ---
document.getElementById("loginForm").addEventListener("submit", async (e) => {
    e.preventDefault();
    const email = document.getElementById("loginEmail").value;
    const password = document.getElementById("loginPassword").value;

    const formData = new URLSearchParams();
    formData.append("username", email);
    formData.append("password", password);

    const res = await fetch(`${API_URL}/auth/login`, {
        method: "POST",
        headers: { "Content-Type": "application/x-www-form-urlencoded" },
        body: formData
    });

    const data = await res.json();
    token = data.access_token;
    document.getElementById("output").textContent = JSON.stringify(data, null, 2);
});

// --- UPLOAD IMAGE ---
document.getElementById("uploadForm").addEventListener("submit", async (e) => {
    e.preventDefault();
    const fileInput = document.getElementById("imageFile");
    const formData = new FormData();
    formData.append("file", fileInput.files[0]);

    const res = await fetch(`${API_URL}/media/upload`, {
        method: "POST",
        headers: { "Authorization": `Bearer ${token}` },
        body: formData
    });

    const data = await res.json();
    document.getElementById("output").textContent = JSON.stringify(data, null, 2);
});

// --- GET PROFILE ---
document.getElementById("getProfile").addEventListener("click", async () => {
    const res = await fetch(`${API_URL}/users/me`, {
        headers: { "Authorization": `Bearer ${token}` }
    });
    const data = await res.json();
    document.getElementById("output").textContent = JSON.stringify(data, null, 2);
});