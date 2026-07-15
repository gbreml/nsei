def soma (a,b):
    return a+b
def sub (a,b):
    return a-b
def mult (a,b):
    return a*b
def div (a,b):
    return a/b

num1 = float(input("digite o primeiro numero:\n"))
num2 = float(input("digite o primeiro numero:\n"))

print ("=====CALCULADORA=====")
print("1-soma")
print("2-subtração")
print("3-multiplicação")
print("4-divisão\n")

opcao = int(input("digite o tipo de operação que você deseja realizar:\n"))

print("\n==============================\n")

if opcao == "1":
    print("resultado:\n",soma(num1,num2))

elif opcao == "2":
    print("resultado:\n",sub(num1,num2))

elif opcao == "3":
    print("resultado:\n",mult(num1,num2))

elif opcao == "4":
    print("resultado:\n",div(num1,num2))    

else:
    print("digite uma opção válida")