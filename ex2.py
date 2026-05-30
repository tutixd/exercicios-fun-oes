def e_palindromo(texto):
    return texto == texto[::-1]


palavra = input("Digite uma palavra: ")

if e_palindromo(palavra):
    print("É um palíndromo!")
else:
    print("Não é um palíndromo!")