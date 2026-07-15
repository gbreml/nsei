import random

num = random.randint(1, 100)
tentativas = 0

print("digite um número de 1 a 100")

while True:
    try:
        palpite = int(input("Seu palpite: "))
        tentativas += 1

        if palpite < num:
            print("Muito baixo")
        elif palpite > num:
            print("Muito alto")
        else:
            print(f"Acertou! O número era {num}")
            print(f"Você conseguiu em {tentativas} tentativas")
            break

    except ValueError:
        print("Digite um número válido.")
