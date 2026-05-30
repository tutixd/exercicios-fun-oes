def soma(a, b):
    return a + b

def sub(a, b):
    return a - b

def mult(a, b):
    return a * b

def div(a, b):
    return a / b

while True:
    op = input("+, -, *, / ou sair: ")

    if op == "sair":
        break

    a = float(input("Número 1: "))
    b = float(input("Número 2: "))

    if op == "+":
        print(soma(a, b))
    elif op == "-":
        print(sub(a, b))
    elif op == "*":
        print(mult(a, b))
    elif op == "/":
        print(div(a, b))