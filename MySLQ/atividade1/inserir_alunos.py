import mysql.connector

conexao = mysql.connector.connect(
    host="localhost",
    user="root",
    password="1234",
    database="db_aula_python"
)

cursor = conexao.cursor()

sql = """
    INSERT INTO tb_turma_b
    (nome, idade, turma, matriculado, data_final)
    VALUES (%s, %s, %s, %s, %s)
"""

alunos = [
    ("Gabriel", 20, "Turma B", True, "2026-12-03"),
    ("Maria", 22, "Turma B", True, "2026-12-03"),
    ("Pedro", 25, "Turma B", True, "2026-12-03")
]

cursor.executemany(sql, alunos)

conexao.commit()

cursor.close()
conexao.close()

print("Alunos cadastrados com sucesso!")