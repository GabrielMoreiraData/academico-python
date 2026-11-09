lista1 = [1, 2, 5, 6, 8, 3]
lista2 = lista1[:] # copia a lista toda

lista3 = lista1[1:3] # copiando parte da lista

print ('\n',lista2)
print (lista3, "\nlembrar index começa em 0, e é 3-1 \n(mesma logica do range)\n")



# start é o índice do primeiro elemento incluído na fatia;
# end é o índice do primeiro elemento não incluído na fatia.
# É assim que os índices negativos trabalham com o particionamento:
my_list = [10, 8, 6, 4, 2]
new_list = my_list[1:-1]
print(new_list)

