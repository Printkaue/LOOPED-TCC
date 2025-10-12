async function criarconta() {

    const email = document.getElementById("email").value;
    const senha = document.getElementById("senha").value;
    const tipo = document.getElementById("tipo").value;

    try {

        // MANDA TUDO EM FORMATO DE JSON PRO BACKEND
        const resposta = await fetch("https://looped-tcc.onrender.com/criarconta", {
            method: "POST",
            headers: { "Content-Type": "application/json" }, 
            body: JSON.stringify({ email, senha, tipo})
        });

        const data = await resposta.json();
        console.log(data);
        alert(data.mensagem || data.erro);
    } catch (erro) {
        console.log(erro);
        alert("ALGO DEU ERRADO, MAS NÃO SE PREOCUPE, NÃO É SUA CULPA");
    }
}
