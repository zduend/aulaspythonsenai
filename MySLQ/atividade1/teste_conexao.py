import mysql.connector

conexao = mysql.connector.connect(
    host="localhost",
    user="root",
    password="1234",
    database="db_aula_python"
)

print("Conexão realizada com sucesso!")

conexao.close()