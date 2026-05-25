saldo_inicial= 1000
def sacar():
    global saldo
    valor = int(input("quanto quer sacar?"))
    saldo = saldo - valor
    print("Saque de", saldo)

def depositar():
    global saldo
    valor = int(input("quanto quer depositar?"))
    saldo = saldo + valor   
    print("Saldo atual", saldo)
def sair():
    print("fechar sistema")