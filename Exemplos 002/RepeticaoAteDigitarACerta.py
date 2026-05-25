#Laço de repetição até o usuaria digitar o senha certa

senha_correta = "python123"
senha_digitada = ""

while senha_digitada != senha_correta:
 print("Digite a senha para acessar o sistema.")
 senha_digitada = input("Senha: ")

print("Acesso permitido!")

