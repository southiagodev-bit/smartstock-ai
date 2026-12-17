import sqlite3

def conectar():
    return sqlite3.connect("estoque.db")

def cadastrar_produto(nome, categoria, quantidade, estoque_minimo, preco_unitario):
    conexao = conectar()
    cursor = conexao.cursor()
    
    cursor.execute("""
    INSERT INTO produtos (nome, categoria, quantidade, estoque_minimo, preco_unitario)
    VALUES (?, ?, ?, ?, ?)
    """, (nome, categoria, quantidade, estoque_minimo, preco_unitario))
    
    conexao.commit()
    conexao.close()
    print(f"Produto '{nome}' cadastrado com sucesso!")

def registrar_movimentacao(produto_id, tipo, quantidade):
    conexao = conectar()
    cursor = conexao.cursor()
    
    # Busca o nome e o saldo atual do produto no banco
    cursor.execute("SELECT nome, quantidade FROM produtos WHERE id = ?", (produto_id,))
    produto = cursor.fetchone()
    
    if not produto:
        print("Erro: Produto não encontrado!")
        conexao.close()
        return

    nome_produto, saldo_atual = produto

    # Regra de negócio: calcula o novo saldo e bloqueia estoque negativo
    if tipo == "ENTRADA":
        novo_saldo = saldo_atual + quantidade
    elif tipo == "SAIDA":
        if quantidade > saldo_atual:
            print(f"Erro: Estoque insuficiente para '{nome_produto}'. Saldo atual: {saldo_atual}")
            conexao.close()
            return
        novo_saldo = saldo_atual - quantidade
    else:
        print("Erro: Tipo deve ser 'ENTRADA' ou 'SAIDA'.")
        conexao.close()
        return

    # Atualiza o saldo na tabela produtos e grava o histórico em movimentacoes
    cursor.execute("UPDATE produtos SET quantidade = ? WHERE id = ?", (novo_saldo, produto_id))
    cursor.execute("""
    INSERT INTO movimentacoes (produto_id, tipo, quantidade)
    VALUES (?, ?, ?)
    """, (produto_id, tipo, quantidade))

    conexao.commit()
    conexao.close()
    print(f"{tipo} de {quantidade} un. registrada para '{nome_produto}'. Novo saldo: {novo_saldo}")

def listar_produtos():
    conexao = conectar()
    cursor = conexao.cursor()
    cursor.execute("SELECT id, nome, categoria, quantidade, estoque_minimo, preco_unitario FROM produtos")
    produtos = cursor.fetchall()
    conexao.close()

    print("\n--- ESTOQUE ATUAL ---")
    for p in produtos:
        alerta = " [ESTOQUE BAIXO!]" if p[3] <= p[4] else ""
        print(f"ID: {p[0]} | {p[1]} ({p[2]}) | Qtd: {p[3]} | Mín: {p[4]} | R$ {p[5]:.2f}{alerta}")
    print("---------------------\n")

# Bloco de teste para validar as regras
if __name__ == "__main__":
    cadastrar_produto("Teclado Mecânico", "Periféricos", 10, 5, 250.00)
    cadastrar_produto("Mouse Gamer", "Periféricos", 3, 5, 120.00)
    
    listar_produtos()
    
    registrar_movimentacao(1, "SAIDA", 4)
    registrar_movimentacao(2, "SAIDA", 5)  # Deve bloquear por saldo insuficiente!
    
    listar_produtos()
