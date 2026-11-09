ano = int(input("Digite o ano: "))
if ano < 1582:
    print("Not within the Gregorian calendar period!")
elif ano % 4 != 0:
    print("Common Year.")
elif ano % 100 != 0:
    print("Leap year.")
elif ano % 400 != 0:
    print("Common Year.")
else:
    print("Leap year.")
