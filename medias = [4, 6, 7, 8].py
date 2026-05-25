medias = [4, 6, 7, 8]

for nota in medias:
    if nota >=7:
        print("aprovado")
    elif nota == 5 or nota <=6 :
        print("recuperação")
    else:
        print("reprovado")