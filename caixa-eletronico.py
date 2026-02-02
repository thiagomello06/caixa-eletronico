
# Saldo Inicial
dinheiro_conta = float(input("Digite o valor do seu saldo: " ))

# Menu de Opçoes
opcao = int(input("" \
"\n1- Saldo " \
"\n2- Depositar " \
"\n3- Sacar  " \
"\n4- Sair " \
"\nEscolha uma das opções: "
))

# ============================= Opçao 1 =============================
if opcao == 1:
    print(f"Seu saldo atual é R$ {dinheiro_conta:.2f}")

# ============================= Opçao 2 =============================
elif opcao == 2:
    deposito = float(input("Digite o valor que deseja depositar: "))
    if deposito > 0:
        dinheiro_conta += deposito
        print(f"Voce depositou R$ {deposito:.2f}\nSeu saldo atual é R$ {dinheiro_conta}")
    else:
        print("Valor Invalido.")
# ============================== Opçao 3 ============================
elif opcao == 3:
    saque = float(input("Digite o valor de saque: "))
    if saque > 0:
        if saque <= dinheiro_conta:
            dinheiro_conta -= saque
            print(f"Voce sacou R$ {saque:.2f}\n Seu saldo atual é R$ {dinheiro_conta:.2f}")

        else:
            print("Saldo insuficiente.")

    else:
        print("Opçao Invalida.")
# ============================== Opçao 4 ============================
elif opcao == 4:
    print("Saindo do sistema...")

# ============================== Opçao Invalida ============================
else:
    print("Opçao inválida.")

exit()