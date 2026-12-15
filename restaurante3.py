cardapio = {"nome": "sushi", "preco": 34.55,"nome2": "camarão", "preco2": 22.55,"nome3": "lagosta", "preco3": 80.00, "nome4": "tentáculos de lula empanados", "preco4": 56.70}

bebidas = {"nome": "água", "preco": 7.00, "nome2": "coca cola", "preco2": 15.00}

def exibir_cardapio():
    print("Esse é o nosso cardápio")

    print("--- COMIDAS ---")
    print(cardapio["nome"])
    print(cardapio["preco"])
    print(cardapio["nome2"])
    print(cardapio["preco2"])
    print(cardapio["nome3"])
    print(cardapio["preco3"])
    print(cardapio["nome4"])
    print(cardapio["preco4"])

    print("--- BEBIDAS ---")
    print(bebidas["nome"])
    print(bebidas["preco"])
    print(bebidas["nome2"])
    print(bebidas["preco2"])


resposta = input("Bem-vindos! Gostariam de olhar o cardápio? sim ou não? ")
if resposta == "sim":
    exibir_cardapio()


def fechar_conta(pedidos):
    conta = 0
    for escolha in pedidos:
        if escolha == cardapio["nome"]:
            conta = conta + cardapio["preco"]
        elif escolha == cardapio["nome2"]:
            conta = conta + cardapio["preco2"]
        elif escolha == cardapio["nome3"]:
            conta = conta + cardapio["preco3"]
        elif escolha == cardapio["nome4"]:
            conta = conta + cardapio["preco4"]
        elif escolha == bebidas["nome"]:
            conta = conta + bebidas["preco"]
        elif escolha == bebidas["nome2"]:
            conta = conta + bebidas["preco2"]
    return conta


pedidos = []

while True:
    escolha = input("Digite a sua escolha: ")
    pedidos.append(escolha)
    controle = input("Você quer mais alguma coisa? sim ou não?")
    if not controle == "sim":
        break

print("Conta:")
print(f"Total: {fechar_conta(pedidos):.2f}")