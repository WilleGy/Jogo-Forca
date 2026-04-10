from jogar_forca import digitar
from palavras import escolher_palavra
from utils import limpar_tela

def forca():
    letras_tentadas = []
    palavra = escolher_palavra()
    letra_desc = ["_" for letra in palavra]
    vidas = 6

    while "_" in letra_desc:

        print(letra_desc)

        chute = digitar(palavra, letra_desc)

        if chute in letras_tentadas:
            print(f"Você já tentou a letra {chute}. Tente outra.")
            continue

        if chute not in palavra:
            vidas -= 1
            print(f"Não está na palavra: {chute}")

        letras_tentadas.append(chute)
        print(" ".join(letras_tentadas))

        print("_"*50)
        print(" ")
        
        if "_" not in letra_desc:
            print("Você ganhou!")
        
        if vidas == 0:
            print("Você perdeu!")
            break