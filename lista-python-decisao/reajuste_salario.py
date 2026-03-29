
# Reajuste salarial
salario = float(input("Digite o salário: "))

if salario <= 1000:
    perc = 0.20
elif salario <= 1700:
    perc = 0.15
elif salario <= 2300:
    perc = 0.10
else:
    perc = 0.05

aumento = salario * perc
print(f"Novo salário: R$ {salario + aumento:.2f}")
