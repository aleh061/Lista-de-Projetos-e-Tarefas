import sqlite3

conexao = sqlite3.connect('projetos.db')
cursor = conexao.cursor()

print("Inserindo dados nas tabelas")
def inserirDados():
    while True:
            escolha = input("Deseja inserir um novo projeto? (s/n): ").strip().lower()
            if escolha == 'n':
                break
            elif escolha == 's':
                nome_projeto = input("Digite o nome do projeto: ").strip()
                data_projeto = input("Digite a data do projeto (YYYY-MM-DD HH:MM:SS) ou deixe em branco para usar a data atual: ").strip()
                if data_projeto == '':
                    cursor.execute('INSERT INTO projetos (nome) VALUES (?)', (nome_projeto,))
                else:
                    cursor.execute('INSERT INTO projetos (nome, data) VALUES (?, ?)', (nome_projeto, data_projeto))
                conexao.commit()
                print("Dados inseridos com sucesso") 
            else:
                print("Opção inválida. Por favor, digite 's' para sim ou 'n' para não.")


    while True:
            escolha = input("Deseja inserir uma nova tarefa? (s/n): ").strip().lower()
            if escolha == 'n':
                break
            elif escolha == 's':
                nome_tarefa = input("Digite o nome da tarefa: ").strip()
                status_tarefa = input("Digite o status da tarefa (0 para pendente, 1 para concluída): ").strip()
                projeto_id = input("Digite o numero do projeto dessa tarefa: ").strip()
                if status_tarefa not in ['0', '1']:
                    print("Status inválido. Use 0 para pendente e 1 para concluída.")
                    continue
                elif status_tarefa == '0':
                    cursor.execute('INSERT INTO tarefas (nome, status, projeto_id) VALUES (?, ?, ?)', (nome_tarefa, 'Pendente', projeto_id))
                elif status_tarefa == '1':
                    cursor.execute('INSERT INTO tarefas (nome, status, projeto_id) VALUES (?, ?, ?)', (nome_tarefa, 'Concluída', projeto_id))
                conexao.commit()
                print("Dados inseridos com sucesso") 
            else:
                print("Opção inválida. Por favor, digite 's' para sim ou 'n' para não.")

    conexao.close()