async function carregarProdutos() {
  const resposta = await fetch("/api/produto");
  const produtos = await resposta.json();

  const tbody = document.querySelector("#tabela tbody");
  tbody.innerHTML = "";

  produtos.forEach(prod => {
    const tr = document.createElement("tr");
    tr.innerHTML = `
      <td>${prod[1]}</td>
      <td>R$ ${parseFloat(prod[2]).toFixed(2)}</td>
      <td>${prod[3]}</td>
      <td class="actions">
        <button onclick="excluir(${prod[0]})">🗑️</button>
      </td>
    `;
    tbody.appendChild(tr);
  });
}

document.getElementById("crud-form").addEventListener("submit", async function(e) {
  e.preventDefault();

  const nome = document.getElementById("nome").value;
  const preco = document.getElementById("preco").value;
  const tipo = document.getElementById("tipo").value;

  await fetch("/api/produto", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ nome, preco, tipo })
  });

  carregarProdutos();
  this.reset();
});

carregarProdutos();