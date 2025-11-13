while True:
    operacao = input("Digite a operação (adição, subtração, multiplicação, divisão) ou 'saída' para encerrar: ")

    if operacao == "saída":
        print("Programa encerrado.")
        break  # Sai do loop

    num1 = float(input("Digite o primeiro número: "))
    num2 = float(input("Digite o segundo número: "))

    if operacao == "adição":
        resultado = num1 + num2
    elif operacao == "subtração":
        resultado = num1 - num2
    elif operacao == "multiplicação":
        resultado = num1 * num2
    elif operacao == "divisão":
        if num2 == 0:
            print("Erro: divisão por zero não é permitida.")
            continue  # volta ao início do loop
        else:
            resultado = num1 / num2
    else:
        print("Operação inválida. Tente novamente.")
        continue

    print(f"Resultado: {resultado}")
