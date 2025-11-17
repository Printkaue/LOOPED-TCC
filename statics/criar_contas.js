//Sistema de adaptaçaõ muito bem feito
const host = window.location.hostname;

const API_URL = (host === "localhost" || host === "127.0.0.1")
  ? "http://127.0.0.1:5000"
  : "https://looped-tcc.onrender.com";

async function criarconta() {

    const email = document.getElementById("email").value;
    const senha = document.getElementById("senha").value;
    const tipo = document.getElementById("tipo").value;

    try {

        // MANDA TUDO EM FORMATO DE JSON PRO BACKEND
        const resposta = await fetch(`${API_URL}/criarconta`, {
            method: "POST",
            headers: { "Content-Type": "application/json" }, 
            body: JSON.stringify({ email, senha, tipo})
        });

        const data = await resposta.json();
        console.log(data);
        alert(data.mensagem || data.erro);
    } catch (erro) {
        console.log(erro);
        alert("ALGO DEU ERRADO, MAS NÃO SE PREOCUPE, NÃO É SUA CULPA");
    }
}
