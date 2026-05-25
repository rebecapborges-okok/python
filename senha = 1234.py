senha_correta = 1234
senha = input()
while senha != senha_correta:
    print ("tente novamente")
    senha = input()
else:
        print ("acesso permitido")