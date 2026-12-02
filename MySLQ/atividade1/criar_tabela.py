import mysql.connector

conexao = mysql.connector.connect(
    host="localhost",
    user="root",
    password="1234",
    database="db_aula_python"
)

cursor = conexao.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS tb_turma_b (
        id INT AUTO_INCREMENT PRIMARY KEY,
        nome VARCHAR(100) UNIQUE,
        idade INT,
        turma VARCHAR(50),
        matriculado BOOLEAN,
        data_final DATE
    )
""")

conexao.commit()

cursor.close()
conexao.close()

print("Tabela criada com sucesso!")