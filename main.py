from forca import forca
from utils import limpar_tela

def main():
    print("Bem-vindo ao jogo da forca!")
    print("Tente adivinhar a palavra secreta.")
    print("Você tem 6 vidas.")
    print("_"*50)

    jogar = True

    while jogar:
        forca()

        resposta = input('Jogar novamente (Digite 1)? ')
        if resposta == "1":
            jogar = True
            limpar_tela()
        else:
            jogar = False
            limpar_tela()

if __name__ == "__main__":
    main()