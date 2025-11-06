# calculadora.py
# Script básico para operaciones matemáticas
numero_1 = float(input("Primer número: "))
numero_2 = float(input("Segundo número: "))
operacion = input("Operación (+, -, *, /): ")
if operacion == '+':
    print(f"El resultado de sumar, {numero_1} mas {numero_2} es")
    print("Resultado:", numero_1 + numero_2)
elif operacion == '-':
    print(f"El resultado de restar, {numero_1} menos {numero_2} es")
    print("Resultado:", numero_1 - numero_2)
elif operacion == '*':
    print(f"El resultado de multiplicar, {numero_1} por {numero_2} es")
    print("Resultado:", numero_1 * numero_2)
elif operacion == '/':
    if numero_2 != 0:
        print(f"El resultado de dividir, {numero_1} entre {numero_2} es")
        print("Resultado:", numero_1 / numero_2)
    else:
     print("Error: no se puede dividir por cero.")
else:
 print("Operación no válida.")