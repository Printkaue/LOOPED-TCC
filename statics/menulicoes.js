const host = window.location.hostname;

const API_URL = (host === "localhost" || host === "127.0.0.1")
  ? "http://127.0.0.1:5000"
  : "https://looped-tcc.onrender.com";

//Funçao para mostrar os questionarios
async function mostrarquestionarios() {
  try{
    const req = await fetch(`${API_URL}/mostrarquestionariosoficiais`, {
      method: "GET",
      headers: { "Content-Type": "application/json" }
    });

    const json = await req.json();

    const div = document.getElementById("lista-questionarios");
    div.innerHTML = "";

    json.forEach(q => {
      const card = document.createElement("div");
      card.className = "card-questionario";

      card.innerHTML = `
        <h3>${q.titulo}</h3>
        <p>ID: ${q.id}</p>
        <p>Criador: loopedserverce</p>
      `;

      card.onclick = () => respoderquest(q.id);

      div.appendChild(card);
    });

  }catch(err){
    console.error("Erro ao carregar questionários", err);
  }
}

function respoderquest(id){
   window.location.href = `licoesquest.html?questionario_id=${id}`;
}