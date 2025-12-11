# nome = input('Informe o nome: ')
# idade = input('Informe a idade: ')
# saudacao(nome, idade)

# def saudacao(n, i):
#     print(f'Olá, {n} sua idade é {i}')


# def soma(n1, n2):
#     total = n1 + n2
#     print(f'O total é: {total}')
#     # sum(n1, n2)

# def maior_numero(a, b):
#     if a > b:
#         print(f'O maior é {a}')
#     elif a > b:
#         print(f' O maior é {b}')
#     else:
#         print('Os dois são iguais')

# # ------------------------------------------------ programa principal
# num1 = float(input('Digite um número: '))
# num2 = float(input('Digite outro número: '))
# soma(num1, num2)

# # ------------------------------------------------ Descobre o maior
# numero1 = float(input('Informe o primeiro número: '))
# numero2 = float(input('Informe o primeiro número: '))
# maior_numero(numero1,numero2)


def somar_numeros(x, y):
    total = x + y 
    print(f'O total é: {total}')


# ----------------------------------------------- Soma 3 pares de números 
for n in range(3):
    n1 = float(input('Digite o número: '))
    n2 = float(input('Digite o número: '))
    somar_numeros(n1,n2)