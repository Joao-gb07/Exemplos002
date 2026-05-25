dia = input("Digite o dia: ").strip().lower()

match dia:
    case "segunda":
        print("Começando a semana com tudo!")
    case "sexta":
        print("Já é sexta! Quase lá!")
    case "sábado" | "sabado":
        print("Dia de descansar.")
    case "domingo":
        print("Dia de descansar e se preparar para recomeçar.")
    case "terça" | "quarta" | "quinta":
        print("Dia comum, siga em frente com garra!")
    case _:
        print("Dia inválido!")