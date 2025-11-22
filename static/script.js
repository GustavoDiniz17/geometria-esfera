document.getElementById('esfera-form').addEventListener('submit', async (event) => {

    event.preventDefault();


    const a = parseFloat(document.getElementById('a').value);
    const b = parseFloat(document.getElementById('b').value);
    const c = parseFloat(document.getElementById('c').value);
    const r = parseFloat(document.getElementById('r').value);

    const resultadosContainer = document.getElementById('resultados-container');
    resultadosContainer.innerHTML = 'Carregando...'; 

    try {

        const response = await fetch('/esfera', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
 
            body: JSON.stringify({ a, b, c, r })
        });

        const data = await response.json();


        if (response.status !== 200) {
            resultadosContainer.innerHTML = `<p class="error">Erro: ${data.error}</p>`;
            return;
        }


        resultadosContainer.innerHTML = ''; // 


        const tituloFinal = document.createElement('h3');
        tituloFinal.innerHTML = `Resultados Finais para Raio R=${r}:`;
        resultadosContainer.appendChild(tituloFinal);


        const resumo = document.createElement('p');
        resumo.innerHTML = `
            **Equação Padrão:** ${data.equacao} <br>
            **Volume (V):** ${data.volume.toFixed(4)} <br>
            **Área da Superfície (A):** ${data.area.toFixed(4)}
        `;
        resultadosContainer.appendChild(resumo);


        const passosTitulo = document.createElement('h4');
        passosTitulo.textContent = 'Detalhe do Passo a Passo:';
        resultadosContainer.appendChild(passosTitulo);

        const ul = document.createElement('ul');
        data.passos.forEach(passo => {
            const li = document.createElement('li');
            li.textContent = passo;
            ul.appendChild(li);
        });

        resultadosContainer.appendChild(ul);

    } catch (error) {
        resultadosContainer.innerHTML = `<p class="error">Falha ao conectar com o servidor: ${error.message}</p>`;
    }
});