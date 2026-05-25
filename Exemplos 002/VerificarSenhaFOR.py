senha_correta = "python123"
tentativas = 0
print("=== Bem-vindo ao sistema ===")

while True:
    senha = input("Digite a senha: ")
    if senha == "":
        print("Senha vazia! Tente novamente.\n")
        continue                                #não executa o restante do bloco e volta para o início do while
    tentativas += 1
    if senha == senha_correta:
        print("Acesso permitido!")
        break
    print("Senha incorreta.\n")
    if tentativas >= 3:
        print("Número de tentativas excedido. Acesso bloqueado.")
        break