numero = int(input("Digite um Número (0 para interromer): "))

par = 0
impar = 0

while numero != 0:
    if numero % 2 == 0:
        print("Número par.")
        par+=1
    else:                   #  += em Python serve para somar um valor a uma variável e guardar o resultado nela mesma
        print("Número impar")
        impar+=1

    numero = int(input("Digite um Número (0 para interromer): "))
print("Quantidade de números pares: " , par)
print("Quantidade de números ímpares: " , impar)
    
  