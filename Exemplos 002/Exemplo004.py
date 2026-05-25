temperatura = float(input("Digite a temperatura em °C: "))
chuva = input("Está chovendo? (sim/não): ").strip().lower() #strip = tirar os espaços | lower = converter qualquer maiusculo em miniusculo

if temperatura > 30:
    print("Está muito quente hoje!")

if chuva == "sim":
    print("Leve um guarda-chuva.")
else:
    print("Não precisa de guarda-chuva.")

if temperatura >= 25:
    roupa = "roupa leve (shorts e camiseta)"
elif temperatura >= 15:
    roupa = "roupa confortável (calça e camiseta)"
elif temperatura >= 5:
    roupa = "roupa quente (casaco leve)"
else:
    roupa = "roupa bem quente (casaco pesado e cachecol)"

print(f"Você deve usar {roupa}.")