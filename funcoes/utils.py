
def verifica_pagamento(forma, valor):
    if forma == "cartao" and valor > 20:
        return True, "Aceito (Cartão)."
    elif forma == "pix":
        return True, "Aceito (Pix)."
    elif forma == "dinheiro" and valor == 10.0:
        return True, "Aceito (Dinheiro - valor exato)."
    else:
        return False, "Não aceito. Verifique a forma e o valor."

if __name__ == "__main__":
    
    for i in range(3):
        print(f"\n--- Pedido {i + 1} de 3 ---")
        forma = input("Forma de pagamento (cartao, pix, dinheiro): ").lower()
        
        try:
            valor = float(input("Valor do pedido (ex: 10.00): "))
            
            aceito, mensagem = verifica_pagamento(forma, valor)
            
            print(mensagem)
            
        except ValueError:
            print("Valor inválido.")