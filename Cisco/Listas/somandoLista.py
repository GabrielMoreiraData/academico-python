my_list = [10, 1, 8, 3, 5]

total = 0

for i in range(len(my_list)):
# len é usado para saber o cumprimento da lista, evitando valores fixos.
  total += my_list[i]
# O operador += em Python serve para somar um valor 
# a uma variável e guardar o resultado nela mesma
print(total)