CREATE TABLE produto(
	idProduto INTEGER NOT NULL,
	nome VARCHAR(100) NOT NULL,
	tipo VARCHAR(30) NOT NULL,
	preco INTEGER NOT NULL,

	CONSTRAINT pk_produto_idProduto PRIMARY KEY(idProduto)
)