const host = window.location.hostname;

const API_URL = (host === "localhost" || host === "127.0.0.1")
  ? "http://127.0.0.1:5000"
  : "https://looped-tcc.onrender.com";

const params = new URLSearchParams(window.location.search);
const questionarioId = params.get("questionario_id");

let questoesRespondidas = [];
let totalQuestoes = 0;
let respondidas = 0;
let contador =0;

async function carregarTotal() {
    const res = await fetch(`${API_URL}/questionario/${questionarioId}/total`);
    const data = await res.json();
    totalQuestoes = data.total;
}

carregarTotal();

function carregarQuestao() {
    fetch(`${API_URL}/questionario/${questionarioId}/questoes`)
        .then(res => res.json())
        .then(q => { 

            //Aqui existe um risco de cair
            //em um loop eterno, se o backend sempre retornar 
            //questoes repitidas... Tem como resolver mas por enquanto
            //Vai ficar assim mesmo 

            if (questoesRespondidas.includes(q.id)) {
                carregarQuestao();
                return;
            }

            // salva a questao como respondida
            questoesRespondidas.push(q.id);


            document.getElementById("texto_enunciado").innerText = q.enunciado;
            
            document.querySelector(".r1").innerText = q.alternativas.alter1;
            document.querySelector(".r2").innerText = q.alternativas.alter2;
            document.querySelector(".r3").innerText = q.alternativas.alter3;
            document.querySelector(".r4").innerText = q.alternativas.alter4;

        async function checarResposta(escolha) {
        const feedbackDiv = document.getElementById("feedback");

        // trava os botões
        document.querySelectorAll(".opcoes button").forEach(btn => {
            btn.disabled = true;
        });

        if (escolha === q.altercorrect) {
            feedbackDiv.innerText = "✅ Resposta correta!";
            feedbackDiv.style.background = "#e8f5e9";
            feedbackDiv.style.borderLeft = "4px solid #43a047";
            contador ++;
            adicionarPontos(10)
        } else {
            feedbackDiv.innerText = q.feedback || "Sem feedback disponível :(";
            feedbackDiv.style.background = "#ffecec";
            feedbackDiv.style.borderLeft = "4px solid #e53935";
        }

        feedbackDiv.style.display = "block";

        respondidas += 1;
        document.getElementById("nrat").innerText = respondidas;

        // espera o usuário LER
        setTimeout(async () => {
            feedbackDiv.style.display = "none";

            document.querySelectorAll(".opcoes button").forEach(btn => {
                btn.disabled = false;
            });

            if (respondidas < totalQuestoes) {
                carregarQuestao();
            } else {
                await Finalizar();
                alert('Você completou as ' + totalQuestoes + ' questões!');
                window.location.href = "index.html";
            }
        }, 4000); //Tempo que o feedback aparece na tela

    }


            // liga as funções aos botões
            document.querySelector(".r1").onclick = () => checarResposta("alter1");
            document.querySelector(".r2").onclick = () => checarResposta("alter2");
            document.querySelector(".r3").onclick = () => checarResposta("alter3");
            document.querySelector(".r4").onclick = () => checarResposta("alter4");
        })
        .catch(err => console.error('Erro ao carregar questão:', err));

}

carregarQuestao();

async function Finalizar() {
  await fetch(`${API_URL}/finalizar_questionario`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      questionario_id: questionarioId,
      pontuacao: contador * 10 
    })
  });
  console.log("Deu tudo certo");
}

async function adicionarPontos(qtd) {
    try {
        const req = await fetch(`${API_URL}/addpontos`, {
            method: "POST",
            credentials: "include",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ pontos: qtd })
        });

        const json = await req.json();

        if (req.status !== 200) {
            alert("Erro: " + (json.erro || "Não foi possível adicionar pontos."));
            return;
        }

        alert(`+${qtd} pontos! Total atual: ${json.pontos_totais}`);
    } catch (err) {
        alert("Erro ao conectar ao servidor.");
    }
}
