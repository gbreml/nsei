import sqlite3

conexao = sqlite3.connect(":memory:")
cursor = conexao.cursor()

cursor.execute("""
CREATE TABLE servicos(
    id INTEGER PRIMARY KEY,
    nome_cliente VARCHAR,
    equip VARCHAR,
    servicos VARCHAR,
    valor INT
)
""")

for i in range(4):
    nome_cliente = input("\ninforme o nome do cliente: ")
    equip = input("\ninforme o equipamento: ")
    servicos = input("\ninforme o serviço: ")
    valor = int(input("\ninforme o valor: "))

    cursor.execute("INSERT INTO servicos VALUES (NULL,?,?,?,?)", (nome_cliente, equip, servicos, valor))

conexao.commit()

print("\nTodos os serviços cadastrados:")
cursor.execute("SELECT * FROM servicos")
print(cursor.fetchall())

print("\nServiços com valor acima de R$ 100:")
cursor.execute("SELECT * FROM servicos WHERE valor > 100")
print(cursor.fetchall())

print("\nValor total dos serviços:")
cursor.execute("SELECT SUM(valor) FROM servicos")
print(cursor.fetchone())

conexao.close()
