

nome = input("Qual é o seu nome? ") 
idade = int(input("Quantos anos você tem? "))
cpf = input("Qual é o seu CPF? ") 
senha = input("Qual é a sua senha? ")

if senha == "1111":
    print("Senha correta.")
else:
    print("Senha incorreta.")
    
if cpf == "000.000.000-00":
    print("CPF válido.")
else:
    print("CPF inválido.")
    
if idade >= 18:
    print(f"maior de idade.")
else:
    print("Dados de acesso negados")

# VERIFICAÇÃO COMPLETA: O sistema só avança se TUDO estiver correto!

if idade >= 18 and senha == "1111" and cpf == "000.000.000-00":
    print("\n✅ Acesso concedido ao sistema!")

    Saque_maximo = 1000.0
    saldo = float(input("\nDigite o saldo disponível: R$ "))

    if saldo >= 0:
        saque = float(input("Digite o valor do saque: R$ "))
        
        if saque > Saque_maximo:
            print(f"❌ O valor do saque excede o limite máximo de R$ {Saque_maximo:.2f}.")
        elif saque > saldo:
            print("❌ Saldo insuficiente para realizar o saque.")
        else:
            saldo -= saque  # CORRIGIDO: Subtrai o valor do saque ao saldo atual
            print(f"✅ Saque de R$ {saque:.2f} realizado com sucesso.")
            print(f"💰 Saldo restante: R$ {saldo:.2f}")
    else:
        print("❌ Saldo inválido.")

else:
    print("❌ Acesso negado. Dados incorretos ou menor de idade.")