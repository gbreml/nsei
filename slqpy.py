import sqlite3

conexao = sqlite3.connect(":memory:")
cursor = conexao.cursor()

cursor.execute("""
    CREATE TABLE alunos(
    id INTEGER PRIMARY KEY,
    nome VARCHAR,
    idade INT,
    curso VARCHAR,
    cidade VARCHAR
)

""")

cursor.execute(
    "INSERT INTO alunos VALUES" \
    "('5','Olinto','36','informática','Belo-Horizonte'),"
    "('4','Leonidas','16','culinária','Lagoa-Santa'),"
    "('3','Aline','18','enfermagem','Belo-Horizonte'),"
    "('2','Geovanna','26','administração','Lagoa-Santa'),"
    "('1','Paulo','17','programação','Belo-Horizonte')"
         
)

cursor.execute("SELECT * FROM alunos")

print(cursor.fetchall())

conexao.close