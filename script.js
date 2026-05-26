const API = "http://127.0.0.1:5000"; //conecta no py pela porta 5K

function getData() {
    return {
        username: document.getElementById("username").value,
        password: document.getElementById("password").value
    }
}

function register() {
    fetch(API + "/register", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify(getData())
    })
    .then(res => res.json())
    .then(data => {
        document.getElementById("resposta").innerText = data.message || data.error;
    });
}

function login() {
    fetch(API + "/login", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify(getData())
    })
    .then(res => res.json())
    .then(data => {
        document.getElementById("resposta").innerText = data.message || data.error;
    });
}