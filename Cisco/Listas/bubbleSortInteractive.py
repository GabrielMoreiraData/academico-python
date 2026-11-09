my_list = [] # cria o array
swapped = True # assume true para entrar no loop a 1 vz
num = int(input("Quantos elementos você deseja embaralhar? "))

for i in range(num): # num é o numero inserio pelo usuario para determinar o tamnho da lista
 val = float(input("Entre com a lista de elementos:")) # input no loop para preencher até num
 my_list.append(val) # append insere no ultimo

while swapped:
    swapped = False # volta a falso pra poder sair do loop
    for i in range(len(my_list) - 1): # -1 para nao sair do index
        if my_list[i] > my_list[i + 1]: # se o i for maior que o proximo
            swapped = True # troca == true para refazer o loop
            my_list[i], my_list[i + 1] = my_list[i + 1], my_list[i] # troca o atual pelo proximo

print("\nSorted:")
print(my_list)