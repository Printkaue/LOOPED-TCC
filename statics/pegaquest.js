let cont = 0;
const totalQuestoes = 5;

const host = window.location.hostname;

const API_URL = (host === "localhost" || host === "127.0.0.1")
  ? "http://127.0.0.1:5000"
  : "https://looped-tcc.onrender.com";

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
                if (escolha === q.altercorrect) {
                    alert('✅ Resposta correta!');
                } else {
                    alert('❌ Resposta errada!');
                }

                cont += 1;

                if (cont < totalQuestoes) {
                    carregarQuestao(); 
                    document.getElementById("nrat").innerText = cont;
                } else {
                    alert('Você completou as ' + totalQuestoes + ' questões!');
                    window.location.href = "index.html";
                }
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
