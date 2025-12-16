const host = window.location.hostname;

const API_URL = (host === "localhost" || host === "127.0.0.1")
  ? "http://127.0.0.1:5000"
  : "https://looped-tcc.onrender.com";


// APENAS PARA UM DETALHE
const btn = document.getElementById("btn-toggle");
    const conteudo = document.getElementById("conteudo");

    btn.addEventListener("click", () => {
        if (conteudo.style.display === "none") {
            conteudo.style.display = "block";   
        } else {
            conteudo.style.display = "none";    
        }
    });
// FIM DO DETALHE

async function listarQuestoes() {
    const r = await fetch(`${API_URL}/api/questoes`);
    const data = await r.json();

    let html = "<h2>Questões</h2><ul>";
    data.forEach(q => {
        html += `<li>
            <b>${q.id}</b> — ${q.enunciado}<br>
            A: ${q.alter1}<br>
            B: ${q.alter2}<br>
            C: ${q.alter3}<br>
            D: ${q.alter4}<br>
            Correta: ${q.correta}<br>
            <button onclick="removerQuestao(${q.id})">Remover</button>
            <hr>
        </li>`;
    });
    html += "</ul>";

    document.getElementById("resultado").innerHTML = html;
}

async function removerQuestao(id) {
    await fetch(`${API_URL}/api/remover_questao/${id}`, {
        method: "DELETE"
    });

    listarQuestoes(); 
}

async function listarUsuarios() {
    const r = await fetch(`${API_URL}/api/usuarios`);
    const data = await r.json();

    let html = "<h2>Usuários</h2><ul>";
    data.forEach(u => {
        html += `<li>
            <b>${u.id}</b> — ${u.email} — ${u.tipo}
        </li>`;
    });
    html += "</ul>";

    document.getElementById("resultado").innerHTML = html;

}

//funçao para enviar questoes 
async function enviarQuestao() {
    const dados = {
        enunciado: document.getElementById("enunciado").value,
        alter1: document.getElementById("alter1").value,
        alter2: document.getElementById("alter2").value,
        alter3: document.getElementById("alter3").value,
        alter4: document.getElementById("alter4").value,
        altercorrect: document.getElementById("altercorrect").value,
        feddback: document.getElementById("feedback").value
    };

    const resp = document.getElementById("resp");

    try {
        const req = await fetch(`${API_URL}/add_questao`, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify(dados)
        });

        const json = await req.json();

        if (json.status === "ok") {
            resp.style.color = "greenyellow";
            resp.innerText = "Questão adicionada com sucesso!";
        } else {
            resp.style.color = "red";
            resp.innerText = "Erro: " + json.msg;
        }
    } catch (err) {
        resp.style.color = "red";
        resp.innerText = "Falha ao conectar com o servidor!";
    }
}