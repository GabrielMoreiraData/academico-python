lista1 = [1, 2, 4, 4, 1, 4, 2, 6, 2, 9]
listatemp = []

for i in lista1:
    if i not in listatemp:
        listatemp.append(i)
lista1 = listatemp[:]
print(lista1)














# del my_list[1:3]
