import random

numeros = []
for i in range(5):
    numero = random.randint(1, 100)
    numeros.append(numero)
    
print(numeros)
print(max(numeros))
print(min(numeros))
print(sum(numeros))
print(sum(numeros)/len(numeros))