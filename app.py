import sqlite3

def inicializar_banco():
    try:
        conexao = sqlite3.connect('meu_banco.db')
        cursor = conexao.cursor()

        #Criando a tabela
        cursor.execute('''
                CREATE TABLE IF NOT EXISTS produtos (
                    ID INTEGER PRIMARY KEY AUTOINCREMENT
                    ,NOME TEXT NOT NULL
                    ,PRECO REAL
                    ,STATUS TEXT NOT NULL
                )
        ''')

        #Inserindo produtos
        cursor.execute("SELECT COUNT(*) FROM PRODUTOS")
        if cursor.fetchone()[0] == 0:
            dados_teste = [
                ('Produto A', 29.90, 'Ativo')
                ,('Produto B', None, 'Inconsistente') #ERRO: Sem preço
                ,('Produto C', 99.90, 'Ativo')
                ,('Produto D', -5.00, 'Ativo') #ERRO: Preço negativo
            ]
            cursor.executemany("INSERT INTO PRODUTOS (NOME, PRECO, STATUS) VALUES (?, ?, ?)", dados_teste)
            conexao.commit()
            print("Banco de dados conectado e dados teste inseridos.")

    except sqlite3.Error as erro:
        print("Erro ao tentar conectar ou manipular o banco: {erro}")
    finally:
        if conexao:
            conexao.close()
    print('-' * 50)

def inserir_produto_direto(nome_prod, preco_prod, status_prod):
    try:
        conexao = sqlite3.connect('meu_banco.db')
        cursor = conexao.cursor()
        
        insert = """
            INSERT INTO PRODUTOS (NOME, PRECO, STATUS)
            VALUES (?, ?, ?)
        """

        cursor.execute(insert, (nome_prod, preco_prod, status_prod))
        conexao.commit() 
        print("Novo produto inserido direto no banco com sucesso!")
        
    except sqlite3.Error as erro:
        print(f"Erro ao inserir: {erro}")
    finally:
        if conexao:
            conexao.close()
    print('-' * 50)

def excluir_produto_direto(id_excluir):
    try:
        conexao = sqlite3.connect('meu_banco.db')
        cursor = conexao.cursor()

        cursor.execute("DELETE FROM PRODUTOS WHERE ID = ?", (id_excluir,))
        conexao.commit()
        print("Produto excluído com sucesso.")
    except sqlite3.Error as erro:
        print(f"Erro ao excluir o produto.")
    finally:
        if conexao:
            conexao.close()
    print('-' * 50)

def listar_todos_produtos():
    """
    Função para ler e exibir todos os dados salvos na tabela.
    """
    print("\n Lendo dados da tabela 'produtos':")
    print("-" * 50)
    print(f"{'ID': <5} | {'Produto': <10} | {'Status': <12}")
    print('-' * 50)

    try:
        conexao = sqlite3.connect('meu_banco.db')
        cursor = conexao.cursor()

        cursor.execute("SELECT ID, NOME, PRECO, STATUS FROM PRODUTOS")
        linhas = cursor.fetchall()

        for linha in linhas:
            id, nome, preco, status = linha
            if preco is None:
                preco = 'NULL'
            print(f"{id:<5} | {nome:<15} | {preco:<10} | {status:<12}")
    except sqlite3.Error as erro:
        print(f"Erro ao tentar ler os dados: {erro}")
    finally:
        if conexao:
            conexao.close()
    print('-' * 50)

def auditar_produtos():
    try:
        conexao = sqlite3.connect('meu_banco.db')
        cursor = conexao.cursor()

        auditoria = """
            SELECT ID, NOME, PRECO, STATUS
            FROM PRODUTOS
            WHERE PRECO IS NULL OR PRECO <= 0
        """
        cursor.execute(auditoria)
        itens_erro = cursor.fetchall()

        if not itens_erro:
            print("Sucesso! Nenhum item apresenta preço inválido.")
        else:
            print(f"Atenção: {len(itens_erro)} inconsistências foram encontradas.")
            print("-" * 50)
            for item in itens_erro:
                ID, NOME, PRECO, STATUS = item
                motivo = "Sem preço (NULL)" if PRECO is None else f"Preço inválido ({PRECO})"
                print(f"ID: {ID} | Produto: {NOME} | Motivo: {motivo}")
    except sqlite3.Error as erro:
        print(f"Erro ao rodar a auditoria: {erro}")
    finally:
        if conexao:
            conexao.close()
    print('-' * 50)

if __name__ == "__main__":
    inicializar_banco()
    #Para testar o insert ou delete, é necessário descomentar as linhas abaixo:
    # inserir_produto_direto()#colocar info do produto que quer inserir. Ex: 'Produto D', 45.90, 'Ativo'
    # excluir_produto_direto()#colocar o id a ser excluído
    listar_todos_produtos()
    auditar_produtos()
