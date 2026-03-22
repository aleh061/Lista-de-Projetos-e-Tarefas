import sqlite3

conexao = sqlite3.connect('projetos.db')
cursor = conexao.cursor()

print("Listando tarefas")

def listarTarefas():
    while True:
        escolha = input("Deseja listar tarefas? (s/n): ").strip().lower()
        if escolha == 'n':
                break
        elif escolha == 's':
            projeto_id = input("Digite o numero do projeto cujas tarefas deseja listar: ").strip()
            cursor.execute('SELECT id, nome, status FROM tarefas WHERE projeto_id = ?', (projeto_id,))
            tarefas = cursor.fetchall()
            if tarefas:
                print(f"Tarefas do projeto {projeto_id}:")
                for tarefa in tarefas:
                    print(f"ID - {tarefa[0]} | Nome - {tarefa[1]} | Status - {tarefa[2]}")
            else:
                print("Nenhuma tarefa encontrada para este projeto.")
    
    conexao.close()             