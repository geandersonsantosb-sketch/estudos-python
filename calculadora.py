
print("=== CALCULADORA EM PYTHON ===")
print("escolha a operação:")
print("1 - soma (+)")
print("2 - subtração (-)")
print("3 - mutplicação (*)")
print("4 - divisão (/)")

opção = input("escolha a operação:")
num1 = float(input("Digite o primeiro numero:"))
num2 = float(input("Digite o segundo numero:"))
if opção == "1":
    resultado = num1 + num2 
    print(f"Resultado: {num1} + {num2} = {resultado}")
elif opção == "2":
    resultado = num1 - num2
    print(f"Resultado: {num1} - {num2} = {resultado}")
elif opção == "3":
    resultado = {num1} * {num2}
    print(f"Resultado: {num1} * {num2} = {resultado}")
elif opção == "4":
    if num2 == 0:
        print("Erro: Não é possivel dividir por 0!")
    else:
        resultado = num1 / num2
        print(f"Resultado: {num1} / {num2} = {resultado}")
else: 
    print("Opção inválida!")