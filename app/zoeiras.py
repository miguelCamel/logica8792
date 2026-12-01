#8- Par ou Impar

def impar_par(a):
   if a % 2 == 0:
      return "Seu número é par!"
   return "Seu número é impar!"
        
var = int(input("Digite um número:"))

mensagem = impar_par(var)
print(mensagem)