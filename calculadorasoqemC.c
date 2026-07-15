#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>

int main()
{
    char opc;
    float num1, num2, resultado;

    printf("====== CALCULADORA ======\n");
    printf("1 - adicao\n");
    printf("2 - subtracao\n");
    printf("3 - multiplicacao\n");
    printf("4 - divisao\n");
    printf("Escolha uma opcao: ");
    scanf(" %c", &opc);

    printf("Digite o primeiro numero: ");
    scanf("%f", &num1);

    printf("Digite o segundo numero: ");
    scanf("%f", &num2);

    switch(opc)
    {
        case '1':
            resultado = num1 + num2;
            printf("Resultado: %.2f\n", resultado);
            break;

        case '2':
            resultado = num1 - num2;
            printf("Resultado: %.2f\n", resultado);
            break;

        case '3':
            resultado = num1 * num2;
            printf("Resultado: %.2f\n", resultado);
            break;

        case '4':
            if (num2 != 0)
            {
                resultado = num1 / num2;
                printf("Resultado: %.2f\n", resultado);
            }
            else
            {
                printf("Erro: divisao por zero nao e permitida.\n");
            }
            break;

        default:
            printf("Opcao invalida.\n");
    }

    return 0;
}