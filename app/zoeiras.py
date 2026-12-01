def cadastro(n, e):
    cadastro1 = {
        "Nome": n,
        "Email": e
    }
    print(f"{n}<{e}>")

nome = str(input("Digite seu nome: "))
email = str(input("Digite seu email: "))

cadastro(nome, email)