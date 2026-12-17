# Jokenpô do James!!! :D
import random
import time

nome = ""
jogadaSystem = 0
jogadaUser = 1
vitoria = 0
derrota = 0

print("----- Jokenpô do James!!! -----")
print("Tente vencer a máquina nesse jokenpô!")
print("[Não se preocupe, é 100""%"" aleatório]")

nome = (str(input("\nPara começar, nos diga o seu nome: ")))
print(f"Prazer em conhecer você {nome}")

time.sleep(2)

while(jogadaUser != 0):
    jogadaSystem=random.randint(1, 3)
    print("\n[----- Tabela de Pontos -----]")
    print(f"Vitórias de {nome}: {vitoria}")
    print(f"Vitórias da Máquina: {derrota}")
    print("________________________________________")

    jogadaUser = (int(input("\nEscolha a sua jogada:" \
    "\n1 - Pedra" \
    "\n2 - Papel" \
    "\n3 - Tesoura" \
    "\n0 - Fechar o programa" \
    "\n: ")))

    

    if(jogadaUser == 0):
        print("Obrigado por jogar o meu jogo :D")
        time.sleep(2)
        print("Até o meu próximo projeto.")
        time.sleep(2)
    elif(jogadaUser == jogadaSystem):
        print("A máquina está pensando no que jogar")
        time.sleep(1)
        print("Jo")
        time.sleep(1)
        print("ken")
        time.sleep(1)
        print("pô!")
        time.sleep(1)

        print(f"\nEmpate! ambos tiveram a mesma jogada")
        print("[Nenhum dos dois marcaram pontos]")
        time.sleep(2)
    elif(jogadaUser == 1 and jogadaSystem == 2):
        print("A máquina está pensando no que jogar")
        time.sleep(1)
        print("Jo")
        time.sleep(1)
        print("ken")
        time.sleep(1)
        print("pô!")
        time.sleep(1)

        print("\nVocê perdeu! Pedra é embrulhada pelo Papel")
        print("Ponto para a Máquina!")
        derrota = derrota+1
        time.sleep(2)
    elif(jogadaUser == 1 and jogadaSystem == 3):
        print("A máquina está pensando no que jogar")
        time.sleep(1)
        print("Jo")
        time.sleep(1)
        print("ken")
        time.sleep(1)
        print("pô!")
        time.sleep(1)

        print("\nVocê ganhou! Pedra quebra Tesoura!!")
        print(f"Ponto para você {nome}!")
        vitoria = vitoria+1
        time.sleep(2)
    elif(jogadaUser == 2 and jogadaSystem == 1):
        print("A máquina está pensando no que jogar")
        time.sleep(1)
        print("Jo")
        time.sleep(1)
        print("ken")
        time.sleep(1)
        print("pô!")
        time.sleep(1)

        print("\nVocê ganhou! Papel embrulha Pedra!")
        print(f"Ponto para você {nome}!")
        vitoria = vitoria+1
        time.sleep(2)
    elif(jogadaUser == 2 and jogadaSystem == 3):
        print("A máquina está pensando no que jogar")
        time.sleep(1)
        print("Jo")
        time.sleep(1)
        print("ken")
        time.sleep(1)
        print("pô!")
        time.sleep(1)

        print("\nVocê perdeu! Papel é cortado pela Tesoura")
        print("Ponto para a Máquina!")
        derrota = derrota+1
        time.sleep(2)
    elif(jogadaUser == 3 and jogadaSystem == 1):
        print("A máquina está pensando no que jogar")
        time.sleep(1)
        print("Jo")
        time.sleep(1)
        print("ken")
        time.sleep(1)
        print("pô!")
        time.sleep(1)

        print("\nVocê perdeu! Tesoura é quebrada pela Pedra")
        print("Ponto para a Máquina!")
        derrota = derrota+1
        time.sleep(2)
    elif(jogadaUser == 3 and jogadaSystem == 2):
        print("A máquina está pensando no que jogar")
        time.sleep(1)
        print("Jo")
        time.sleep(1)
        print("ken")
        time.sleep(1)
        print("pô!")
        time.sleep(1)

        print("\nVocê ganhou! Tesoura corta Papel!")
        print(f"Ponto para você {nome}!")
        vitoria = vitoria+1
        time.sleep(2)
    else:
        print("Escolha inválida, por favor escolha entre 1, 2, 3 ou Fechar o programa")
        time.sleep(2)
        

