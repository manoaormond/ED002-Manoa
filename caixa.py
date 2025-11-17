
def simular_caixa():
    """
    """
    print("\n--- Simulador de Caixa ---")
    
    nome_cliente = input("Digite o nome do cliente: ")
    try:
        saldo_cliente = float(input("Digite o saldo inicial do cliente (ex: 50.00): "))
    except ValueError:
        print("Saldo inválido. Usando R$0.00.")
        saldo_cliente = 0.00

    produtos = {
        1: {"nome": "Café", "preco": 8.50},
        2: {"nome": "Sanduíche", "preco": 12.00},
        3: {"nome": "Suco", "preco": 6.00}
    }
    
    total_compra = 0.00
    
    while True:
        
        print(f"\nProdutos disponíveis (Saldo atual: R${saldo_cliente:.2f}):")
        for codigo, produto in produtos.items():
            print(f"[{codigo}] {produto['nome']} - R${produto['preco']:.2f}")
        
        print("[0] Finalizar compra")
        
        escolha = input("Escolha o código do produto ou [0] para sair: ")
        
        if escolha == '0':
            break

        try:
            codigo = int(escolha)
            if codigo not in produtos:
                print("Código de produto inválido.")
                continue

            produto_escolhido = produtos[codigo]
            
            quantidade = int(input(f"Quantas unidades de {produto_escolhido['nome']} você quer? "))
            if quantidade <= 0:
                print("Quantidade inválida.")
                continue

            valor_item = produto_escolhido['preco'] * quantidade
            total_compra += valor_item
            print(f"Item adicionado. Total parcial: R${total_compra:.2f}")

        except ValueError:
            print("Entrada inválida. Tente novamente.")
            continue
    
    print(f"\n--- Finalizando Compra ---")
    print(f"Cliente: {nome_cliente}")
    print(f"Total a pagar: R${total_compra:.2f}")
    
    if total_compra > saldo_cliente:
        print(f"❌ SALDO INSUFICIENTE. Você precisa de mais R${total_compra - saldo_cliente:.2f}.")
    else:
      
        saldo_cliente -= total_compra

        print(f"✅ Compra finalizada com sucesso!")
        print(f"Saldo final de {nome_cliente}: R${saldo_cliente:.2f}")

if __name__ == "__main__":
    simular_caixa()