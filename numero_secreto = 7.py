numero_secreto = 7
numero = int(input("digite um numero"))
while numero != numero_secreto:
    print("não é esse")
    if numero < numero_secreto:
        print("tente um numero maior")
    elif numero > numero_secreto:
        print("tente um numero menor")
    numero = int(input("digite outro numero: "))
else:
    print("acertou")