import random

def classe():
    print("1- Needle knight Leda")
    print("2- Preceptor Selluvis")
    print("3- Sir Ansbach")

    while True:
        sla = input("Escolha um personagem: ")

        if sla == "1":
            return "Leda", 120, 25
        elif sla == "2":
            return "Sellen", 80, 35
        elif sla == "3":
            return "Ansbach", 90, 30
        else:
            print("personagem invalido")


def boss():
    lista = []

    lista.append(["Rellana,twin moon knight", 120, 25])
    lista.append(["Messmer,the impaler", 110, 35])
    lista.append(["Malenia,goddess of rot", 100, 15])

    print("\n=== bosses ===")

    for i in range(len(lista)):
        print(i + 1, "-", lista[i][0])

    while True:
        sla = int(input("Escolha um boss: "))

        if sla >= 1 and sla <= len(lista):
            return lista[sla - 1]
        else:
            print("boss inválido")


def jogo(vida, ataque, chefe):
    nome = chefe[0]
    vidaBoss = chefe[1]
    danoBoss = chefe[2]

    pocao = 3

    while True:
        print("\n========================")
        print("seu hp:", vida)
        print(nome + ":", vidaBoss)
        print("Poções:", pocao)
        print("==========================")

        print("1- atacar")
        print("2- usar poção")

        sla = input("Escolha: ")

        if sla == "1":

            dano = random.randint(1, ataque)
            vidaBoss = vidaBoss - dano

            print("você deu", dano, "de dano")

            if vidaBoss <= 0:
                print("você derrotou ", nome + "!")
                break

            danoChefe = random.randint(1, danoBoss)
            vida = vida - danoChefe

            print(nome, "causou", danoChefe, "de dano")

            if nome == "Malenia,goddess of rot":
                vidaBoss = vidaBoss + danoChefe
                print("Malenia recuperou",danoChefe,"de vida")

            if vida <= 0:
                print("você morreu")
                break

        elif sla == "2":

            if pocao > 0:
                vida = vida + 30
                pocao = pocao - 1

                print("você usou uma poção e recuperou 30 de vida")

            else:
                print("suas poções acabaram")

        else:
            print("opçao inválida")


nomeClasse, vida, ataque = classe()

print("\nvocê escolheu:", nomeClasse)
print("vida:", vida)
print("ataque máximo:", ataque)

chefe = boss()

jogo(vida, ataque, chefe)