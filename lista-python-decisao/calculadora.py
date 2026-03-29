
# Calculadora
n1 = float(input("Primeiro número: "))
n2 = float(input("Segundo número: "))

print("1 - Adição")
print("2 - Subtração")
print("3 - Multiplicação")
print("4 - Divisão")
print("5 - Potência")
print("6 - Raiz quadrada")

op = int(input("Escolha: "))

if op == 1:
    print(n1 + n2)
elif op == 2:
    print(n1 - n2)
elif op == 3:
    print(n1 * n2)
elif op == 4:
    print(n1 / n2)
elif op == 5:
    print(n1 ** n2)
elif op == 6:
    print(n1 ** 0.5)
else:
    print("Opção inválida")
