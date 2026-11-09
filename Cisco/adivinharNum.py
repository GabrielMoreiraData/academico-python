secret_number = 90

numero = int(input("Bem vindo ao loop, adivinhe um numero: "))

while numero != secret_number:
    print("Eeeerrooou!, Você está preso no loop até adivinhar! ")
    numero = int(input("Tente novamente: "))
print("Acertou! Você está livre!")