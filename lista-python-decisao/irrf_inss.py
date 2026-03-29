
# Cálculo simples INSS e IRRF
salario = float(input("Digite o salário: "))

inss = salario * 0.08
irrf = salario * 0.11

print(f"INSS: R$ {inss:.2f}")
print(f"IRRF: R$ {irrf:.2f}")
print(f"Salário líquido: R$ {salario - inss - irrf:.2f}")
