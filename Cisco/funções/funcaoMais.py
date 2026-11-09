def address(street, city, postal_code):
    print("Seu endereço é:", street, "St.,", city, postal_code)
 
rua = input("Street: ")
cep = input("Código postal: ")
cidade = input("Cidade: ")
address(rua, cidade, cep)
 
