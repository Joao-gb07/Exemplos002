nota = float(input("Digite sua nota: "))

if nota >= 90:
    print("Aprovado com excelência!")
elif nota >= 70:
    print("Aprovado.")
elif nota >= 50:
    print("Recuperação.")
else:
    print("Reprovado.")