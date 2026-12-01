Usuario = {
    "Nome": "Miguel",
    "Email": "miguelreispaim2010@gmail.com"
}

def cadastro(u):
    return u["Nome"]+ "<" + u["Email"] + ">"

perfil = cadastro(Usuario)
print(perfil)