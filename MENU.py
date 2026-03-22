import sqlite3
from inserirDados import *
from listarTarefas import *
from deletarDados import *
from atualizartarefas import *

conexao = sqlite3.connect('projetos.db')
cursor = conexao.cursor()

while True:
    print("\nMenu de Opções:")
    print("1. Inserir Projetos")
    print("2. Listar Projetos")
    print("3. Deletar Projetos")
    print("4. Atualizar Projetos")
    print("5. Sair")

    escolha = input("Escolha uma opção (1-5): ").strip()

    if escolha == '1':
        inserirDados()
    elif escolha == '2':
        listarTarefas()
    elif escolha == '3':
        deletarDados()
    elif escolha == '4':
        atualizarDados()
    elif escolha == '5':
        print("Saindo do programa.")
        break
    else:
        print("Opção inválida. Por favor, escolha uma opção entre 1 e 5.")

conexao.close()