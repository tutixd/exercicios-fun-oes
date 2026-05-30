def soma_elementos(lista):
    soma = 0

    for numero in lista:
        soma += numero

    return soma


numeros = [10, 20, 30, 40]
print(soma_elementos(numeros))