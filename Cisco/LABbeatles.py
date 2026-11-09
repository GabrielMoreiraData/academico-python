beatles = []

print("Etapa 1: " , beatles)

beatles.append('John Lennon')
beatles.append('Paul McCartney')
beatles.append('George Harrison')

print("Etapa 2: " , beatles)

for i in range(1, 3):
    beatles.append(input("Digite o restante: "))
print("Etapa 3: " , beatles)

del beatles[3:5]
print("Etapa 4: " , beatles)

beatles.insert(3, 'Ringo Starr')

print("Etapa 5: " , beatles)



