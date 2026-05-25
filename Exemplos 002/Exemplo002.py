idade = int(input("Digite sua idade: "))
tem_carteira = True

if idade >= 18:
    if tem_carteira:
        print("Pode dirigir.")
    else:
        print("Precisa tirar a carteira de motorista.")
else:
    print("Ainda não pode dirigir.")