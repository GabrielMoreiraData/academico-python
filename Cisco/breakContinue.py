print("contagem: ")
for i in range(1, 6):
    print("num: ",i)
    if i == 3:
        break

print("exemplo continue: ")
for i in range(1, 6):
    if i == 3:
        continue
    print("Dentro do laço.", i)
print ("fim")