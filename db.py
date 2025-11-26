import mysql.connector

def conectar():
    """Estabelece a conexão com o banco de dados MySQL."""
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="sua_senha", # troque pela sua senha
        database="loja"
    )

def criar_tabela():
    """Cria a tabela 'produto' se ela ainda não existir."""
    conexao = conectar()
    cursor = conexao.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS produto (
            id INT AUTO_INCREMENT PRIMARY KEY,
            nome VARCHAR(100),
            preco DECIMAL(10,2)
        )
    """)
    conexao.commit()
    cursor.close()
    conexao.close()

def inserir_produto(nome, preco):
    """Insere um novo produto na tabela 'produto'."""
    conexao = conectar()
    cursor = conexao.cursor()
    cursor.execute("INSERT INTO produto (nome, preco) VALUES (%s, %s)", (nome, preco))
    conexao.commit()
    cursor.close()
    conexao.close()

def listar_produtos():
    """Lista todos os produtos da tabela 'produto'."""
    conexao = conectar()
    cursor = conexao.cursor()
    cursor.execute("SELECT * FROM produto")
    dados = cursor.fetchall()
    cursor.close()
    conexao.close()
    return dados
