vogais = "aeiou"
contador_vogais = 0

palavra = input("Digite uma palavra: ").strip().lower()

print(f"\nAnalisando a palavra: {palavra}\n")

for i in range(len(palavra)):
    letra = palavra[i]
    if letra in vogais:
        contador_vogais += 1
        print(f"Vogal '{letra}' encontrada na posição {i}")

print(f"\nTotal de vogais na palavra: {contador_vogais}")