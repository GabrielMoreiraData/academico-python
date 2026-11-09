word_without_vowels = ""
palavra = input("Digite ai mo rei: ")
palavra = palavra.upper()

for letter in palavra:
    if letter == 'A':
        continue
    elif letter == 'E':
        continue
    elif letter == 'I':
        continue
    elif letter == 'O':
        continue
    elif letter == 'U':
        continue
    else:
        print(letter)
