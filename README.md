# SmartStock AI — Controle de Estoque e Reposição

Aplicação desenvolvida em Python e SQLite para gerenciar entradas, saídas e saldos de inventário, conectada à API do Google Gemini para auxiliar na análise de compras e reposição de produtos.

## Sobre o Projeto
A ideia deste sistema nasceu da minha vivência prática em rotinas de almoxarifado e controle de estoque, onde falhas no registro de movimentações ou demora para identificar itens críticos geram rupturas e prejuízo operacional.

Para resolver isso, construí uma base simples e segura que une regras de negócio no banco de dados com consultas rápidas em linguagem natural:
- *Consistência no banco:* Uso de chaves estrangeiras e restrições no SQLite para impedir que uma saída deixe o saldo negativo ou registre um produto inexistente.
- *Aviso de estoque mínimo:* Listagem que sinaliza automaticamente os itens que atingiram o limite definido para reposição.
- *Consulta inteligente:* Integração com o modelo Gemini para ler os dados atuais do banco e responder perguntas práticas sobre necessidades de compra e custos estimados.

## Tecnologias Utilizadas
- Python 3
- SQLite (modelagem relacional e consultas SQL)
- Google GenAI SDK (`gemini-3.5-flash-lite`)
- Git e GitHub (versionamento e proteção de variáveis sensíveis com `.env` e `.gitignore`)

## Estrutura dos Arquivos
- `database.py`: Cria o arquivo `estoque.db` e estrutura as tabelas `produtos` e `movimentacoes`.
- `estoque.py`: Contém as funções de cadastro, registro de entradas e saídas, validação de saldo e visualização do inventário.
- `assistente_ia.py`: Lê os registros atualizados do banco e envia o contexto para a API responder às perguntas do usuário no terminal.

## Como Rodar na Sua Máquina

1. Baixe o projeto e entre na pasta:
   ```bash
   git clone https://github.com
   cd smartstock-ai
   ```

2. Instale a biblioteca do Google GenAI:
   ```bash
   pip install google-genai
   ```

3. Configure sua chave de acesso:
   Crie um arquivo `.env` na pasta principal do projeto e adicione sua chave do Google AI Studio:
   ```env
   GEMINI_API_KEY=sua_chave_aqui
   ```

4. Execute os scripts na ordem abaixo para gerar o banco, inserir os dados iniciais e iniciar o assistente:
   ```bash
   python database.py
   python estoque.py
   python assistente_ia.py
   ```

---
Projeto desenvolvido durante a graduação em Análise e Desenvolvimento de Sistemas (ADS).
