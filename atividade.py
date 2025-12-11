# Utilizando função, desenvolva um algoritmo,  que solicite ao usuário, o preço e a quantidade, referente a 3 vendas.
# Para cada venda, o sistema deve calcular o valor total e exibir o resultado.

def somar_total(preço, qnt):
    total = preço * qnt
    print(f'O valor total é: {total}')
    return total

for n in range(3):
    preço = float(input('Digite o preço: '))
    qnt = float(input('Digite a quantidade: '))
    somar_total(preço, qnt)
