const host = window.location.hostname;

const API_URL = (host === "localhost" || host === "127.0.0.1")
  ? "http://127.0.0.1:5000"
  : "https://looped-tcc.onrender.com";

function abrirLicoes(){
    window.location.href = "licoes_screen.html";
}

async function abrirquest(){
    window.location.href = "materiais.html";
}

//Funçao para atualizar o ranking
async function atualizarrank() {
  try {
    const resposta = await fetch(`${API_URL}/rank`);
    const dados = await resposta.json();

    const divRanking = document.getElementById("RankingN");

    if (!dados.length) {
      divRanking.innerHTML = "Nenhum usuário encontrado.";
      return;
    }

    let texto = "";

    dados.forEach((u, i) => {
      texto += `#${i+1} — ${u.email} (${u.pontos} pontos)<br>`;
    });

    divRanking.innerHTML = texto;

  } catch (err) {
    console.error("Erro ao buscar ranking:", err);
    document.getElementById("RankingN").innerHTML = "Erro ao carregar ranking.";
  }
}

atualizarrank();