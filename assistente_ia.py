import os
import sqlite3
from google import genai

# Carrega a chave do arquivo .env de forma simples
def carregar_chave():
    if os.path.exists(".env"):
        with open(".env", "r") as arquivo:
            for linha in arquivo:
                if linha.startswith("GEMINI_API_KEY="):
                    return linha.strip().split("=", 1)[1]
    return os.environ.get("GEMINI_API_KEY")

def buscar_dados_estoque():
    conexao = sqlite3.connect("estoque.db")
    cursor = conexao.cursor()
    cursor.execute("SELECT id, nome, categoria, quantidade, estoque_minimo, preco_unitario FROM produtos")
    produtos = cursor.fetchall()
    conexao.close()
    
    if not produtos:
        return "O estoque está vazio no momento."
        
    relatorio = "Lista atual de produtos no banco de dados:\n"
    for p in produtos:
        relatorio += f"- ID {p[0]}: {p[1]} (Categoria: {p[2]}) | Saldo atual: {p[3]} | Estoque mínimo: {p[4]} | Preço: R$ {p[5]:.2f}\n"
    return relatorio

def consultar_assistente(pergunta_usuario):
    api_key = carregar_chave()
    if not api_key or "cole_sua_chave" in api_key:
        print("Erro: Configure sua GEMINI_API_KEY válida no arquivo .env!")
        return

    client = genai.Client(api_key=api_key)
    dados_banco = buscar_dados_estoque()

    prompt = f"""
    Você é um analista de logística e suprimentos inteligente do sistema SmartStock AI.
    Com base EXCLUSIVAMENTE nos dados reais do estoque abaixo, responda à pergunta do gestor de forma direta, prática e profissional.

    {dados_banco}

    Pergunta do gestor: {pergunta_usuario}
    """

    print("Analisando estoque com IA...\n")
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt,
    )
    print(response.text)

if __name__ == "__main__":
    pergunta = input("O que você deseja saber sobre o estoque hoje? ")
    consultar_assistente(pergunta)
