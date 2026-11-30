def ler_produto():
    id      = int(input("Digite o ID: "))
    nome    = input("Digite o nome: ")
    valor   = float(input("Digite o valor: "))
    return {
        "id": id,
        "nome": nome,
        "valor": valor
    }

lista_produtos = []
for i in range(3):
    lista_produtos.append(ler_produto())

print(lista_produtos)