# parametros
def soma (num1 , num2):
    return num1 + num2


n = int(input("Digite um Número: "))

nn = int(input("Digite um Número: "))
# usando saidas como ARGUMENTOS
print(soma(n, nn))


# parametros
def nomes (primeiro_nome, segundo_nome):
    print("Meu primeiro nome é", primeiro_nome , "e meu segundo nome é", segundo_nome)
# trocando ordem de inserção mas saída é vide função.
# ou melhor, Passagem de parametro por palavra-chave.
nomes(segundo_nome="Alberto", primeiro_nome="Carlos")

def adding(a, b, c):
    print(a, "+", b, "+", c, "=", a + b + c)
# você precisa colocar argumentos posicionais antes dos argumentos das palavras-chave.
adding(1, 2, 3)

def hi_all(name_1, name_2):
    print("Oi,", name_2)
    print("Oi,", name_1)
 
hi_all("Sebastian", "Konrad")
 


