
from funcoes.jogo import jogo_adivinha
from caixa import simular_caixa

def pode_entrar(idade):
    if idade >= 18:
        return True
    else:
        return False

while True:
    print("\n--- Cadastro (Exercício 1) ---")
    nome = input("Nome (ou digite 'sair' para encerrar): ")
    
    if nome.lower() == 'sair':
        print("Programa de cadastro encerrado.")
        break
    
    try:
        idade = int(input("Idade: "))
        
        if pode_entrar(idade):
            print(f"Olá, {nome}, você pode entrar. Entrada permitida.") 
        else:
            print(f"Olá, {nome}, você não pode entrar. Entrada negada.")
            
    except ValueError:
        print("Idade inválida. Digite um número.")

print("\n**************************************")
print("INICIANDO EXERCÍCIO 3: JOGO DA ADIVINHAÇÃO")
print("**************************************")
jogo_adivinha()

print("**************************************")
print("INICIANDO MINI PROJETO: SIMULADOR DE CAIXA")
print("**************************************")
simular_caixa()