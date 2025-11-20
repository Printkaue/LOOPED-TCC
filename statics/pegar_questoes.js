const host = window.location.hostname;

const API_URL = (host === "localhost" || host === "127.0.0.1")
  ? "http://127.0.0.1:5000"
  : "https://looped-tcc.onrender.com";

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