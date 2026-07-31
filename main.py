import sqlite3

conexao = sqlite3.connect("banco.db")
cursor = conexao.cursor()
conexao.commit()

cursor.execute("""CREATE TABLE IF NOT EXISTS usuarios (
                id INTEGER NOT NULL PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL,
                senha INTEGER NOT NULL)""")


def criarconta(nome, senha):
    cursor.execute("""INSERT INTO usuarios (nome, senha) VALUES (?, ?)""", (nome, senha))
    conexao.commit()

def login(nome, senha):
    cursor.execute("SELECT * FROM usuarios WHERE nome = ? AND senha = ?", (nome, senha))
    usuario = cursor.fetchone()

    if usuario:
        print("Login realizado!")
        return True
    else:
        print("Conta não encontrada, tente novamente")
        return False
    




while True:
    print("""=====BB=====
[1]CRIAR CONTA
[2]LOGIN
[3]SAIR""")
    escolha = int(input("Escolha um número"))
    if escolha == 1:
        print("=====Criar conta=====")
        nomes = input("Nome: ")
        senhas = int(input("Senha: "))
        criarconta(nomes, senhas)
        print("Conta criada!")
    elif escolha == 2:
        print("=====Login=====")
        nomelogin = input("Digite seu nome: ")
        senhalogin = int(input("Agora a senha: "))
        login(nomelogin, senhalogin)
    elif escolha == 3:
        print("Ok, finalizando....")
        break

    conexao.close()
