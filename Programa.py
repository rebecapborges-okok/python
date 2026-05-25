def verificar_divisor():
    print("Olá! vamos verificar se um valor é divisor por outro.")
    valor1 = int(input("Digite o primeiro valor"))
    valor2 = int(input("Digite o segundo valor"))

    if valor1 > valor2:
        resto = valor1 % valor2

    elif valor2 > valor1:
        resto = valor2 % valor1

    else:
        resto = 0

    if resto == 0:
        print("É divisor")
    else:
        print("É não divisor")
    verificar_divisor