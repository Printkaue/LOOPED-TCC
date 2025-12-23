let cont = 0;
const totalQuestoes = 5;

const host = window.location.hostname;

const API_URL = (host === "localhost" || host === "127.0.0.1")
  ? "http://127.0.0.1:5000"
  : "https://looped-tcc.onrender.com";
  

  //Essa funçao pega a questao e todos os dados delas.
function carregarQuestao() {
    fetch(`${API_URL}/questao`)
        .then(res => res.json())
        .then(q => {
            document.getElementById("texto_enunciado").innerText = q.enunciado;
            
            document.querySelector(".r1").innerText = q.alternativas.alter1;
            document.querySelector(".r2").innerText = q.alternativas.alter2;
            document.querySelector(".r3").innerText = q.alternativas.alter3;
            document.querySelector(".r4").innerText = q.alternativas.alter4;

        function checarResposta(escolha) {
        const feedbackDiv = document.getElementById("feedback");

        // trava os botões
        document.querySelectorAll(".opcoes button").forEach(btn => {
            btn.disabled = true;
        });

        if (escolha === q.altercorrect) {
            feedbackDiv.innerText = "✅ Resposta correta!";
            feedbackDiv.style.background = "#e8f5e9";
            feedbackDiv.style.borderLeft = "4px solid #43a047";
            adicionarPontos(10);
        } else {
            feedbackDiv.innerText = q.feedback || "Sem feedback disponível :(";
            feedbackDiv.style.background = "#ffecec";
            feedbackDiv.style.borderLeft = "4px solid #e53935";
        }

        feedbackDiv.style.display = "block";

        cont += 1;
        document.getElementById("nrat").innerText = cont;

        // espera o usuário LER
        setTimeout(() => {
            feedbackDiv.style.display = "none";

            document.querySelectorAll(".opcoes button").forEach(btn => {
                btn.disabled = false;
            });

            if (cont < totalQuestoes) {
                carregarQuestao();
            } else {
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

//Funçaoo para adicionar pontos 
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
