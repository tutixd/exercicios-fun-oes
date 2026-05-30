def maior_elemento(lista):
    maior = lista[0]

    for numero in lista:
        if numero > maior:
            maior = numero

    return maior


numeros = [5, 8, 2, 15, 3]
print(maior_elemento(numeros))