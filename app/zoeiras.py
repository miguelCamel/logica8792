#9 - Qual o maior?

def Qual_Maior(a, b):
    if a > b:
        print(f"O maior número é {a}")
    elif b > a:
        print(f"O maior número é {b}")
    else:
        print("Os dois número são iguais")

v1 = int(input("Digite o primeiro número: "))
v2 = int(input("Digite o segundo número: "))

Qual_Maior(v1, v2)

