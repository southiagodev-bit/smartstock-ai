import sqlite3

def criar_banco():
	# Conecta ao banco ( se não existir, o Python cria o arquivo automaticamente)
	conexao = sqlite3.connect("estoque.db")
	cursor = conexao.cursor()

	# Cria a tabela de produtos

	cursor.execute("""
	CREATE TABLE IF NOT EXISTS produtos (
		id INTEGER PRIMARY KEY AUTOINCREMENT,
		nome TEXT NOT NULL,
		categoria TEXT NOT NULL,
		quantidade INTEGER NOT NULL DEFAULT 0,
		estoque_minimo INTEGER NOT NULL DEFAULT 5,
		preco_unitario REAL NOT NULL
		)
		""")

	# Cria a tabela de movimentações (entradas e saídas)
	cursor.execute("""
	CREATE TABLE IF NOT EXISTS movimentacoes (
		id INTEGER PRIMARY KEY AUTOINCREMENT,
		produto_id INTEGER NOT NULL,
		tipo TEXT CHECK(tipo IN ('ENTRADA', 'SAIDA')) NOT NULL,
		quantidade INTEGER NOT NULL,
		data_movimentacao DATETIME DEFAULT CURRENT_TIMESTAMP,
		FOREIGN KEY (produto_id) REFERENCES produtos(id)
		)
		""")

	conexao.commit()
	conexao.close()
	print("Sucesso! Banco de dados e tabelas criados.")

if __name__ == "__main__":
	criar_banco()
