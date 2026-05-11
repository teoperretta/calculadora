def suma(a, b):
    return a + b

def resta(a, b):
    return a - b

def multiplicacion(a, b):
    return a * b

def division(a, b):
    if b == 0:
        return "Error: no se puede dividir entre cero"
    return a / b
print("CACULADORA")
print(" ")
print("+, para Sumar")
print("-, para Restar")
print("*, para Multiplicar")
print("/, para Dividir")
print("--------------------------")

opcion = input("Elige una opción +,-,* o /: ")

print("--------------------------")
num1 = float(input("Ingresa el primer número: "))
num2 = float(input("Ingresa el segundo número: "))
print("--------------------------")

if opcion == "+":
    print("El resultado de tu suma es:", suma(num1, num2))
elif opcion == "-":
    print("El resultado de tu resta es:", resta(num1, num2))
elif opcion == "*":
    print("El resultado de tu multiplicacion es:", multiplicacion(num1, num2))
elif opcion == "/":
    print("El resultado de tu division es:", division(num1, num2))
else:
    print("Opción no válida")
