const host = window.location.hostname;

const API_URL = (host === "localhost" || host === "127.0.0.1")
  ? "http://127.0.0.1:5000"
  : "https://looped-tcc.onrender.com";

function abrirLicoes(){
    window.location.href = "licoesmenu.html";
}

async function abrirquest(){
    window.location.href = "materiais.html";
}

async function abriirestudos() {
    window.location.href = "estudos.html";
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

async function pegardadosdouser() {
  try{
  const res = await fetch(`${API_URL}/getuser`);
  const dados = await res.json();

  if (dados.status === "ok"){
  document.getElementById("useremail").innerText = dados.email;
  document.getElementById("userpontos").innerText = dados.pontos;
  }
 }catch(err){
  console.error("erro ao carregar os dados", err);
}
}

pegardadosdouser();