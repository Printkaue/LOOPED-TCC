const host = window.location.hostname;

const API_URL = (host === "localhost" || host === "127.0.0.1")
  ? "http://127.0.0.1:5000"
  : "https://looped-tcc.onrender.com";


//Faz os form aarecer 

const btn = document.getElementById("btn-toggle");
    const conteudo = document.getElementById("conteudo");

    btn.addEventListener("click", () => {
        if (conteudo.style.display === "none") {
            conteudo.style.display = "block";   
        } else {
            conteudo.style.display = "none";    
        }
    });

//Funçao para criar os formularios
async function CriarQuestionario() {

  //Pega os dados
  const dados = {
    titulo: document.getElementById("titulo").value
  }

  try{
    //Faz a requicisao pro backend
    const req = await fetch(`${API_URL}/add_questionario`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(dados)
    });

    const json = await req.json();
    if(json.status === 'ok'){
      alert("Deu certo" + " ID do questionario: " + json.questionario_id);
    }
  }catch(err){
    alert("DEU ERRADO");

  }
  
}

//Funçao para criar as questoes
async function criarquestoes() {
  const dados = {
        enunciado: document.getElementById("enunciado").value,
        alter1: document.getElementById("alter1").value,
        alter2: document.getElementById("alter2").value,
        alter3: document.getElementById("alter3").value,
        alter4: document.getElementById("alter4").value,
        altercorrect: document.getElementById("altercorrect").value,
        feddback: document.getElementById("feedback").value,
        idquestt: document.getElementById("id_quest").value
    };

  try{
    const req = await fetch(`${API_URL}/add_questaoper`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(dados)
    });

    const json = await req.json();
    if (json.status === "ok"){
      alert("Questao adicionada com sucesso ")
    }
  }catch(err){
    alert("OPS ! Sua questao não foi adicionada")
  }
  
}

//Funçao para mostrar os questionarios
async function mostrarquestionarios() {
  try{
    const req = await fetch(`${API_URL}/mostrarmeusquestionarios`, {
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
        <p>Criador: ${q.criador_id}</p>
      `;

      card.onclick = () => verResultados(q.id);

      div.appendChild(card);
    });

  }catch(err){
    console.error("Erro ao carregar questionários", err);
  }
}

async function verResultados(questionarioId) {
  const res = await fetch(`${API_URL}/professor/questionario/${questionarioId}/resultados`);
  const data = await res.json();

  const div = document.getElementById("resultado");
  div.style.color = "white";

  div.innerHTML = `<h2>${data.questionario}</h2>`;

  data.resultados.forEach(r => {
    const p = document.createElement("p");
    p.innerText = `${r.email} — ${r.pontuacao} pontos`;
    div.appendChild(p);
  });
}

async function removerquest() {

  const questionarioId = document.getElementById("idquest").value;

  const res = await fetch(`${API_URL}/removerquest`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      questionario_id: questionarioId
    })
  });

  const data = await res.json();

  if (data.status === "ok") {
    alert("Questionário removido com sucesso");
  } else {
    alert(data.erro || "Erro ao remover questionário");
  }
}
