constante_bonus = 1000

# 1) Solicita ao usuário que digite seu nome
while True:
    nome_usuario = input("Por favor, informe seu nome completo, apenas letras: ")
    if nome_usuario.replace(" ", "").isalpha():
        break
    else:
        print("por favor informe seu nome valido, sem numeros.")

# 2) Solicita ao usuário que digite o valor do seu salário
# Converte a entrada para um número de ponto flutuante
while True:
    try:
        salario_usuario = float(input("Agora, informe seu salario: "))
        if salario_usuario >= 0:
            break
        else:
            print("O salário deve ser um valor maior que zero.")
    except ValueError:
        print("Entrada inválida! Por favor, digite apenas números.")

# 3) Solicita ao usuário que digite o valor do bônus recebido
# Converte a entrada para um número de ponto flutuante
while True:
    try:
        bonus_usuario = float(input("Agora, informe seu bonus: "))
        if bonus_usuario >= 0:
            break
        else:
            print("O bônus não pode ser um valor negativo.")
    except ValueError:
        print("Entrada inválida! Por favor, digite apenas números.")

# 4) Calcule o valor do bônus final
kpi = constante_bonus + salario_usuario * bonus_usuario

# 5) Imprime a mensagem personalizada incluindo o nome do usuário, salário e bônus
print(f"Olá {nome_usuario}, o valor de bonus kpi é de {kpi}")
