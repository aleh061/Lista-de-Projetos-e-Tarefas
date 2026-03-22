import sqlite3

conexao = sqlite3.connect('projetos.db')
cursor = conexao.cursor()

print("Criando tabelas")

cursor.execute("""
 CREATE TABLE IF NOT EXISTS projetos (
     id INTEGER PRIMARY KEY AUTOINCREMENT,
     nome TEXT NOT NULL,
     data DATETIME DEFAULT CURRENT_TIMESTAMP       
)""")

cursor.execute("""
 CREATE TABLE IF NOT EXISTS tarefas (
     id INTEGER PRIMARY KEY AUTOINCREMENT,
     nome TEXT NOT NULL,
     status INTEGER NOT NULL,          
     projeto_id INTEGER NOT NULL,
     FOREIGN KEY (projeto_id) REFERENCES projetos(id)
)""") 

conexao.commit()
print("Tabelas criadas com sucesso")
conexao.close()