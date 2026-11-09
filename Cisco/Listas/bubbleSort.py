my_list = [8, 10, 6, 2, 4]  
swapped = True  # Assume que é true para entrar no loop

 
while swapped:
    swapped = False  # volta a false para nao ficar preso no loop
    for i in range(len(my_list) - 1):
        if my_list[i] > my_list[i + 1]:
            swapped = True  # true novamente para re-fazer o loop
            my_list[i], my_list[i + 1] = my_list[i + 1], my_list[i] # realiza a troca
 
print(my_list)