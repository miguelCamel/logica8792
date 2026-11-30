valores = []

v1 = int(input("Digite um valor: "))
v2 = int(input("Digite um valor: "))
v3 = int(input("Digite um valor: "))
v4 = int(input("Digite um valor: "))
v5 = int(input("Digite um valor: "))
v6 = int(input("Digite um valor: "))

if v1 > v2 and v1 > v3 and v1 > v4 and v1 > v5:
    print(f"O maior número é o {v1}")
elif v2 > v1 and v2 > v3 and v2 > v4 and v2 > v5:
    print(f"O maior número é o {v2}")
elif v3 > v2 and v3 > v3 and v3 > v4 and v3 > v5:
    print(f"O maior número é o {v3}")
elif v4 > v2 and v4 > v3 and v4 > v4 and v4 > v5:
    print(f"O maior número é o {v4}")
elif v5 > v2 and v5 > v3 and v5 > v4 and v5 > v5:
    print(f"O maior número é o {v5}")
elif v6 > v2 and v6 > v3 and v6 > v4 and v6 > v5:
    print(f"O maior número é o {v6}")
else:
    print("Todos os números são iguais!")