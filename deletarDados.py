import sqlite3

conexao = sqlite3.connect('projetos.db')
cursor = conexao.cursor()

print("Deletando dados das tabela")

def deletarDados():
    while True:
        escolha = input("Deseja deletar um projeto? (s/n): ").strip().lower()
        if escolha == 'n':
            break
        elif escolha == 's':
            id_projeto = input("Digite o numero do projeto que deseja deletar: ").strip()

            #Verificar dentro do banco se existem tarefas que NÃO estão 'Concluída' para este projeto
            cursor.execute("""
                SELECT COUNT(*) FROM tarefas 
                WHERE projeto_id = ? AND status != 'Concluída'
            """, (id_projeto,))
            
            tarefas_pendentes = cursor.fetchone()[0]

            if tarefas_pendentes > 0:
                print(f"Erro: Não é possível deletar. Existem {tarefas_pendentes} tarefas pendentes neste projeto.")
            else:
                #Se não houver pendências, apaga as tarefas concluídas e depois o projeto
                cursor.execute('DELETE FROM tarefas WHERE projeto_id = ?', (id_projeto,))
                cursor.execute('DELETE FROM projetos WHERE id = ?', (id_projeto,))
                conexao.commit()
                #retorno para usuario
                if cursor.rowcount > 0:
                    print("Projeto e suas tarefas concluídas foram deletados com sucesso!")
                else:
                    print("Projeto não encontrado.")
        else:
            print("Opção inválida.")

    while True:
        escolha = input("Deseja deletar uma tarefa? (s/n): ").strip().lower()
        if escolha == 'n':
            break
        elif escolha == 's':
            id_tarefa = input("Digite o numero da tarefa que deseja deletar: ").strip()
            cursor.execute('DELETE FROM tarefas WHERE id = ?', (id_tarefa,))
            conexao.commit()
            print("Dados deletados com sucesso") 
        else:
            print("Opção inválida. Por favor, digite 's' para sim ou 'n' para não.")
    conexao.close()          