def ler_float(mensagem):
    valido = False
    valor = 0.0
    while not valido:
        try:
            valor = float(input(mensagem))
            valido = True
        except ValueError:
            print("Erro: Insira um número válido.")
    return valor

def ler_inteiro(mensagem):
    valido = False
    valor = 0
    while not valido:
        try:
            valor = int(input(mensagem))
            valido = True
        except ValueError:
            print("Erro: Insira um número inteiro válido.")
    return valor

def ler_genero(mensagem):
    valido = False
    res = ""
    while not valido:
        res = input(mensagem).lower()
        if res == 'm' or res == 'f':
            valido = True
        else:
            print("Erro: Digite apenas 'm' ou 'f'.")
    return res

def calcular_tmb():
    print()
    print("--- Calculadora de Metabolismo Basal ---")
    gender = ler_genero("Informe seu gênero (m/f): ")
    kg = ler_float("Insira sua massa em kg: ")
    h = ler_float("Insira sua altura em cm: ")
    age = ler_inteiro("Insira sua idade em anos: ")

    if gender == 'm':
        tmb = 66 + (13.7 * kg) + (5 * h) - (6.8 * age)
    else:
        tmb = 655 + (9.6 * kg) + (1.8 * h) - (4.7 * age)

    print()
    print("Sua taxa de metabolismo basal é de", round(tmb, 2), "kcal.")

continuar = "s"
while continuar == "s":
    calcular_tmb()
    
    valido_repetir = False
    while not valido_repetir:
        print()
        resp = input("Deseja calcular novamente? (s/n): ").lower()
        if resp == 's' or resp == 'n':
            continuar = resp
            valido_repetir = True
        else:
            print("Digite apenas 's' ou 'n'.")

print()
print("Programa encerrado.")