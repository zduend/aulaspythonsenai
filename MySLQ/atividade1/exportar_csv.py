import mysql.connector
import pandas as pd

conexao = mysql.connector.connect(
    host="localhost",
    user="root",
    password="1234",
    database="db_aula_python"
)

cursor = conexao.cursor()

cursor.execute("SELECT * FROM tb_turma_b")

dados = cursor.fetchall()

colunas = cursor.column_names

df = pd.DataFrame(dados, columns=colunas)

print(df)

df.to_csv("alunos.csv", index=False, encoding="utf-8-sig")

cursor.close()
conexao.close()

print("Arquivo CSV criado com sucesso!")