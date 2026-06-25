constante_bonus = 1000

# 1) Solicita ao usuário que digite seu nome

nome_usuario = input("Por favor, informe seu nome: ")

# 2) Solicita ao usuário que digite o valor do seu salário
# Converte a entrada para um número de ponto flutuante
salario_usuario = float(input("Agora, informe seu salario: "))

# 3) Solicita ao usuário que digite o valor do bônus recebido
# Converte a entrada para um número de ponto flutuante
bonus_usuario = float(input("Agora, informe seu bonus: "))

# 4) Calcule o valor do bônus final
kpi = constante_bonus + salario_usuario * bonus_usuario

# 5) Imprime a mensagem personalizada incluindo o nome do usuário, salário e bônus
print(f"Olá {nome_usuario}, o valor de bonus kpi é de {kpi}")