const host = window.location.hostname;

const API_URL = (host === "localhost" || host === "127.0.0.1")
  ? "http://127.0.0.1:5000"
  : "https://looped-tcc.onrender.com";

function abrirLicoes(){
    window.location.href = "licoes_screen.html";
}

async function atualizarrank(){
    
}