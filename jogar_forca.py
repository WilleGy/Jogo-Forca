def digitar(palavra, letra_desc):
    chute = input("Digite uma letra: ")

    for i in range(len(palavra)):
        if palavra[i] == chute:
            letra_desc[i] = chute
            
    return chute

    