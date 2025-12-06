import mysql.connector


def conectar():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",  
        database="academia_m3"
    )


# ------------ CRUD ALUNO ------------ #

def criar_aluno():
    nome = input("Nome: ")
    cpf = input("CPF: ")
    telefone = input("Telefone: ")
    email = input("Email: ")
    data_nasc = input("Data de nascimento (AAAA-MM-DD): ")
    id_plano = input("ID do Plano: ")

    db = conectar()
    cursor = db.cursor()

    sql = """
    INSERT INTO aluno (nome, cpf, telefone, email, data_nascimento, id_plano)
    VALUES (%s, %s, %s, %s, %s, %s)
    """

    cursor.execute(sql, (nome, cpf, telefone, email, data_nasc, id_plano))
    db.commit()

    print("Aluno cadastrado com sucesso!")
    db.close()


def listar_alunos():
    db = conectar()
    cursor = db.cursor()

    cursor.execute("SELECT * FROM aluno")
    registros = cursor.fetchall()

    for r in registros:
        print(r)

    db.close()


def atualizar_aluno():
    id_aluno = input("ID do aluno para atualizar: ")
    novo_nome = input("Novo nome: ")

    db = conectar()
    cursor = db.cursor()

    sql = "UPDATE aluno SET nome = %s WHERE id_aluno = %s"
    cursor.execute(sql, (novo_nome, id_aluno))
    db.commit()

    print("Aluno atualizado!")
    db.close()


def deletar_aluno():
    id_aluno = input("ID do aluno para deletar: ")

    db = conectar()
    cursor = db.cursor()

    sql = "DELETE FROM aluno WHERE id_aluno = %s"
    cursor.execute(sql, (id_aluno,))
    db.commit()

    print("Aluno removido!")
    db.close()



# ------------ CRUD PLANO ------------ #

def criar_plano():
    nome = input("Nome do plano: ")
    valor = input("Valor: ")
    duracao = input("Duração em meses: ")

    db = conectar()
    cursor = db.cursor()

    sql = """
    INSERT INTO plano (nome_plano, valor, duracao_meses)
    VALUES (%s, %s, %s)
    """

    cursor.execute(sql, (nome, valor, duracao))
    db.commit()

    print("Plano cadastrado!")
    db.close()


def listar_planos():
    db = conectar()
    cursor = db.cursor()

    cursor.execute("SELECT * FROM plano")
    for x in cursor.fetchall():
        print(x)

    db.close()


def atualizar_plano():
    id_plano = input("ID do plano a atualizar: ")
    nome = input("Novo nome do plano: ")

    db = conectar()
    cursor = db.cursor()

    sql = "UPDATE plano SET nome_plano = %s WHERE id_plano = %s"
    cursor.execute(sql, (nome, id_plano))
    db.commit()

    print("Plano atualizado!")
    db.close()


def deletar_plano():
    id_plano = input("ID do plano para deletar: ")

    db = conectar()
    cursor = db.cursor()

    sql = "DELETE FROM plano WHERE id_plano = %s"
    cursor.execute(sql, (id_plano,))
    db.commit()

    print("Plano removido!")
    db.close()



# ------------ CRUD TREINO ------------ #

def criar_treino():
    id_aluno = input("ID do aluno: ")
    descricao = input("Descrição do treino: ")
    data_inicio = input("Data início (AAAA-MM-DD): ")

    db = conectar()
    cursor = db.cursor()

    sql = """
    INSERT INTO treino (id_aluno, descricao, data_inicio)
    VALUES (%s, %s, %s)
    """

    cursor.execute(sql, (id_aluno, descricao, data_inicio))
    db.commit()

    print("Treino cadastrado!")
    db.close()


def listar_treinos():
    db = conectar()
    cursor = db.cursor()

    cursor.execute("SELECT * FROM treino")
    for x in cursor.fetchall():
        print(x)

    db.close()


def atualizar_treino():
    id_treino = input("ID do treino: ")
    desc = input("Nova descrição: ")

    db = conectar()
    cursor = db.cursor()

    sql = "UPDATE treino SET descricao = %s WHERE id_treino = %s"
    cursor.execute(sql, (desc, id_treino))
    db.commit()

    print("Treino atualizado!")
    db.close()


def deletar_treino():
    id_treino = input("ID do treino para deletar: ")

    db = conectar()
    cursor = db.cursor()

    sql = "DELETE FROM treino WHERE id_treino = %s"
    cursor.execute(sql, (id_treino,))
    db.commit()

    print("Treino removido!")
    db.close()



# ------------ MENU ------------ #

def menu():
    while True:
        print("\n--- MENU ACADEMIA ---")
        print("1 - CRUD Aluno")
        print("2 - CRUD Plano")
        print("3 - CRUD Treino")
        print("4 - Sair")

        op = input("Escolha: ")

        if op == "1":
            menu_aluno()
        elif op == "2":
            menu_plano()
        elif op == "3":
            menu_treino()
        elif op == "4":
            break



def menu_aluno():
    while True:
        print("\n--- CRUD ALUNO ---")
        print("1 - Cadastrar")
        print("2 - Listar")
        print("3 - Atualizar")
        print("4 - Deletar")
        print("5 - Voltar")

        op = input("Escolha: ")

        if op == "1": criar_aluno()
        elif op == "2": listar_alunos()
        elif op == "3": atualizar_aluno()
        elif op == "4": deletar_aluno()
        elif op == "5": break



def menu_plano():
    while True:
        print("\n--- CRUD PLANO ---")
        print("1 - Cadastrar")
        print("2 - Listar")
        print("3 - Atualizar")
        print("4 - Deletar")
        print("5 - Voltar")

        op = input("Escolha: ")

        if op == "1": criar_plano()
        elif op == "2": listar_planos()
        elif op == "3": atualizar_plano()
        elif op == "4": deletar_plano()
        elif op == "5": break



def menu_treino():
    while True:
        print("\n--- CRUD TREINO ---")
        print("1 - Cadastrar")
        print("2 - Listar")
        print("3 - Atualizar")
        print("4 - Deletar")
        print("5 - Voltar")

        op = input("Escolha: ")

        if op == "1": criar_treino()
        elif op == "2": listar_treinos()
        elif op == "3": atualizar_treino()
        elif op == "4": deletar_treino()
        elif op == "5": break




menu()
