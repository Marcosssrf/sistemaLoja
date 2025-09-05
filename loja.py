produtos = [
    {"nome": "Camisa", "preco": 50.0, "estoque": 20},
    {"nome": "Calça", "preco": 120.0, "estoque": 5},
]
vendas = []
totalPago = 0


def cadastrarProduto():

    nome = str(input("Digite o nome do produto: "))
    preco = float(input("Digite o preço do produto: "))
    estoque = int(input("Digite o estoque do produto:"))
    produtos.append({"nome": nome, "preco": preco, "estoque": estoque})
    print(f"{nome} cadastrado com sucesso!\n")


def listarProdutos():
    if not produtos:
        print("Nenhum produto cadastrado ainda!")
        return
    for i, p in enumerate(produtos, start=1):
        print(f"{i}. {p['nome']} - R${p['preco']} (Estoque: {p['estoque']})")
    print()


def realizarVenda():
    nomeCliente = input("Qual seu nome? ")
    print(f"\nProdutos disponíveis:\n")
    listarProdutos()

    id = int(input("Selecione qual item você deseja comprar: "))
    if id < 1 or id > len(produtos):
        print("Item inválido")
        return

    produto = produtos[id - 1]

    qtd = int(input("Quantos produtos você deseja comprar? "))
    if qtd > produto["estoque"]:
        print(f"Desculpe, só temos {produto['estoque']} unidades disponíveis.")
        return

    calcularVenda(produto, qtd, nomeCliente)

    print(
        f"Venda realizada! {nomeCliente} comprou {qtd} {produto['nome']}(s). Estoque restante: {produto['estoque']}\n"
    )


def calcularVenda(
    produto,
    qtd,
    nomeCliente,
):
    global totalPago
    total = produto["preco"] * qtd
    desconto = 0
    if qtd > 10:
        desconto = total * 0.05
    valorFinal = total - desconto
    produto["estoque"] -= qtd
    vendas.append(
        {
            "cliente": nomeCliente,
            "produto": produto["nome"],
            "quantidade": qtd,
            "valorBruto": total,
            "desconto": desconto,
            "valorFinal": valorFinal,
        }
    )
    totalPago += valorFinal
    print(f"Venda realizada! {nomeCliente} comprou {qtd} {produto['nome']}(s).")
    print(f"Valor final: R${valorFinal:.2f}\n")
    return total


def gerarRelatorio():
    if not vendas:
        print("Nenhuma venda registrada!")
        return
    print("=== Relatório de Vendas ===")
    for venda in vendas:
        print(
            f"Cliente: {venda['cliente']}\n"
            f"Produto: {venda['produto']}\n"
            f"Quantidade: {venda['quantidade']}\n"
            f"Valor Bruto: R${venda['valorBruto']:.2f}\n"
            f"Desconto: R${venda['desconto']:.2f}\n"
            f"Valor Final: R${venda['valorFinal']:.2f}\n"
        )
    print(f"Total Arrecadado pela loja: R$ {totalPago:.2f}")


def salvarRelatorio():
    if not vendas:
        print("Nenhuma venda registrada para salvar.")
        return
    with open("relatorio_vendas.txt", "w", encoding="utf-8") as arquivo:
        arquivo.write("=== Relatório de Vendas ===\n\n")

        for venda in vendas:
            arquivo.write(
                f"Cliente: {venda['cliente']}\n"
                f"Produto: {venda['produto']}\n"
                f"Quantidade: {venda['quantidade']}\n"
                f"Valor Bruto: R${venda['valorBruto']:.2f}\n"
                f"Desconto: R${venda['desconto']:.2f}\n"
                f"Valor Final: R${venda['valorFinal']:.2f}\n\n"
            )

        arquivo.write(f"Total arrecadado pela loja: R${totalPago:.2f}\n")

    print("Relatório salvo em 'relatorio_vendas.txt'.")


def mostrarMenu():
    print(
        f"""
1. Cadastrar Produtos
2. Realizar Venda
3. Gerar Relatório
4. Salvar Relatório
5. Sair
"""
    )


def main():
    while True:
        mostrarMenu()
        opcao = int(input("Escolha uma opção: "))
        match opcao:
            case 1:
                cadastrarProduto()
            case 2:
                realizarVenda()
            case 3:
                gerarRelatorio()
            case 4:
                salvarRelatorio()
            case 5:
                break
            case _:
                print("Digite uma opção valída")


main()
