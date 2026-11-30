def somar(a, b):
    return a + b

def subtrair(a, b):
    return a - b

def multiplicar(a, b):
    return a * b

def dividir(a, b):
    return a / b

def calcular(a, b, operacao="+"):
    match operacao:
        case "+":
            return somar(a, b)
        case "-":
            return subtrair(a, b)
        case "*":
            return multiplicar(a, b)
        case "/":
            try:
                return dividir(a, b)
            except ZeroDivisionError:
                return "Erro"
        case _:
            return "Erro"

def ler_valor(mensagem="Digite um valor"):
    while True:
        try:
            valor = float(input(f"{mensagem}: "))
            return valor
        except ValueError:
            print("Foram digitados valores inválidos")

a = ler_valor()
b = ler_valor("Digite outro valor")

respostas = [
    calcular(a, b),
    calcular(a, b, "-"),
    calcular(a, b, "*"),
    calcular(a, b, "/")
]

print(respostas)