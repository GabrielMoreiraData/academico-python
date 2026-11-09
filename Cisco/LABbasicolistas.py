#Sua tarefa:

# escreva uma linha de código que solicite que o usuário substitua 
# o número do meio na lista por um número inteiro inserido pelo usuário (Etapa 1)

# escreva uma linha de código que remova o último elemento da lista (Etapa 2)

# escreva uma linha de código que imprima o comprimento da lista atual (Etapa 3).

hat_list = [1, 2, 3, 4, 5]

hat_list[3] = int(input("digite o num 3 da Hat_List: "))

del hat_list[-1]

print(len(hat_list))

print (hat_list)