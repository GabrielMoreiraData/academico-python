while True:
    try:
        numero = int(input("Digite um numero: "))
        print(5/numero)
        break
    except ValueError:
        print("Eu falei numeroo! ")
    except ZeroDivisionError:
        print("Nao da pra dividir por 0")
    except:
        print("Erro desconhecido") # padrao
    