async function logar(){
    const email = document.getElementById("email").value;
    const senha = document.getElementById("senha").value;
    try{
        const resposta = await fetch("https://looped-tcc.onrender.com/login", {
            method: "POST",
            headers: { "Content-Type": "application/json" }, 
            body: JSON.stringify({email, senha})
        });

        const data = await resposta.json();
        if (resposta.ok) {
            alert(data.mensagem + " | Tipo de conta: " + data.tipo_conta);

        } else {
            alert(data.erro);
        }
        if (data.tipo_conta == "normal"){
            window.location.href = "index.html";

        }else if (data.tipo_conta == "professor"){
            window.location.href = "index_prof.html"
        }


    } catch(erro){
       console.error("Erro ao logar:", erro); // Vai aparecer no console do navegador
       alert("Não foi possível logar. Detalhes no console.");
    }

}