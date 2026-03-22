import sqlite3

conexao = sqlite3.connect('projetos.db')
cursor = conexao.cursor()

print("Atulizando dados")

def atualizarDados():
    # Atualizar Projetos
    while True:
            escolha = input("Deseja atualizar um projeto? (s/n): ").strip().lower()
            if escolha == 'n':
                break
            elif escolha == 's':
                id_projeto = input("Digite o numero do projeto que deseja atualizar: ").strip()
                novo_nome = input("Digite o novo nome do projeto: ").strip()
                cursor.execute('UPDATE projetos SET nome = ? WHERE id = ?', (novo_nome, id_projeto))
                conexao.commit()
                print("Dados atualizados com sucesso") 
            else:
                print("Opção inválida. Por favor, digite 's' para sim ou 'n' para não.")

    # Atualizar Tarefas
    while True:
            escolha = input("Deseja atualizar uma tarefa? (s/n): ").strip().lower()
            if escolha == 'n':
                break
            elif escolha == 's':
                escolha2 = input("Atualizar tarefa - 1 / Atualizar Status - 2: ").strip().lower()
                if escolha2 not in ['1', '2']:
                    print("Opção inválida. Por favor, digite '1' para atualizar tarefa ou '2' para atualizar status.")
                    continue
                elif escolha2 == '1':
                    id_tarefa = input("Digite o numero da tarefa que deseja atualizar: ").strip()
                    novo_nome = input("Digite o novo nome da tarefa: ").strip()
                    cursor.execute('UPDATE tarefas SET nome = ? WHERE id = ?', (novo_nome, id_tarefa))
                elif escolha2 == '2':
                    id_tarefa = input("Digite o numero da tarefa que deseja atualizar: ").strip()
                    novo_status = input("Digite o novo status da tarefa (0 para pendente, 1 para concluída): ").strip()
                    if novo_status not in ['0', '1']:
                        print("Status inválido. Use 0 para pendente e 1 para concluída.")
                        continue
                    elif novo_status == '0':
                        cursor.execute('UPDATE tarefas SET status = ? WHERE id = ?', ('Pendente', id_tarefa))
                    elif novo_status == '1':
                        cursor.execute('UPDATE tarefas SET status = ? WHERE id = ?', ('Concluída', id_tarefa))
                conexao.commit()
                print("Dados atualizados com sucesso") 
            else:
                print("Opção inválida. Por favor, digite 's' para sim ou 'n' para não.")
    conexao.close()            