import random

def escolher_palavra():
    palavras = (
        "python", "codigo", "desafio", "girafa", "arvore", 
        "projeto", "nuvem", "mouse", "teclado", "janela", 
        "quarto", "escola", "foguete", "planeta", "brisa", 
        "trovao", "alegria", "sucesso", "logica", "musica",
        "cafe", "game", "sorte", "perigo", "tesouro",
        "pneumoultramicroscopicossilicovulcanoconiose"
    )
    return random.choice(palavras)