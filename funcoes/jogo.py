import random

def jogo_adivinha():

    segredo = random.randint(0, 10)
    tentativas = 0
    print("\n--- Jogo da Adivinhação ---")
    print("Tente adivinhar o número secreto entre 0 e 10.")
    
    while True:
        try:
            chute = int(input("Seu chute: "))
            tentativas += 1
            
            if chute == segredo:
                print(f"🎉 Acertou! O número era {segredo}. Você levou {tentativas} tentativas.")
                break
            elif chute < segredo:
                print("Muito baixo!")
            else:
                print("Muito alto!")
                
        except ValueError:
            print("Digite apenas números inteiros.")