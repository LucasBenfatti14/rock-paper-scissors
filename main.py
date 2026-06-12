from random import randint
from time import sleep

def limpar_tela() -> None:
    import os
    if os.name == "nt":
        os.system("cls")
    else:
        os.system("clear")

def resposta_usuario() -> int:
    while True:
        try:
            resposta = int(input("1- Pedra, 2- Papel, 3- Tesoura : "))
        except ValueError:
            print("A resposta precisa ser um número: 1, 2 ou 3")
            continue
        if 1 <= resposta <= 3:
            mostrar_opcao_escolhida(resposta)
            return resposta
        else:
            print("A resposta precisa ser inteiro: 1, 2 ou 3")

def mostrar_opcao_escolhida(escolha) -> None:
    print(f"Você escolheu {opcoes[escolha - 1]}")

def dizer_jokenpo() -> None:
    print("JO")
    sleep(1)
    print("KEN")
    sleep(1)
    print("POOO")
    sleep(1)

def resposta_computador() -> int:
    resposta = randint(1, 3)
    print(f"O computador escolheu {opcoes[resposta - 1]}")
    return resposta

def definir_vencedor(p1:int, p2:int) -> int:
    if p1 == 1 and p2 == 3:
        vencedor = 1
    elif p1 == 2 and p2 == 1:
        vencedor = 1
    elif p1 == 3 and p2 == 2:
        vencedor = 1
    elif p1 == p2:
        vencedor = 0
    else:
        vencedor = 2
    return vencedor

def dizer_quem_ganhou(v) -> None:
    if v == 1:
        print("VOCÊ GANHOUU!!")
    elif v == 2:
        print("VOCÊ PERDEUU!!")
    else:
        print("DEU EMPATEE!!")

def mostrar_placar() -> str:
    return f"\033[1;41m - {pontos_usuario} - \033[m X \033[1;42m - {pontos_computador} - \033[m"

cont = 0
pontos_usuario = 0
pontos_computador = 0
opcoes = ["pedra", "papel", "tesoura"]
while True:
    limpar_tela()
    if cont > 0:
        print(f"O placar está: {mostrar_placar()}")
    escolha_usuario = resposta_usuario()
    dizer_jokenpo()
    escolha_computador = resposta_computador()
    vencedor = definir_vencedor(escolha_usuario, escolha_computador)
    if vencedor == 1:
        pontos_usuario += 1
    elif vencedor == 2:
        pontos_computador += 1
    dizer_quem_ganhou(vencedor)
    resp = input("Pressione ENTER para jogar de novo ou digite 'E' para sair: ")
    if resp == "E":
        print(f"O placar final ficou: {mostrar_placar()}")
        break
    cont += 1