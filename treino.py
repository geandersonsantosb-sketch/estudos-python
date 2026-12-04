num1 = int(input('digite um numero:'))
print(f'o sucessor desse numero é: {num1 + 1} e o antecessor é {num1 - 1}')

num = int(input('digite um numero:'))
print(f'o dobro desse numero é: {num * 2} \n e o triplo é {num * 3} \n e a raiz quadrada é {num ** (1/2)}')

nota = float(input('nota do aluno:'))
if nota >= 7:
    print('aprovado')
else:
    print('reprovado')

metros = float(input('quantos metros você quer converter?'))
print(f'metros para centimetros: {metros * 100} \n metros para milimetros: {metros * 1000}')