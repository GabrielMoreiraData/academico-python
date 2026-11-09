my_list = []  # Criando uma lista vazia.
 
for i in range(5):
    my_list.insert(0, i + 1) # mostra ao contrário porque insere sempre na posição 0, passando o numero do
    # loop anterior para a DIREITA.
 
print(my_list)