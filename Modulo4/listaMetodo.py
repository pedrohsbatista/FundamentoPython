numeros = [1, 2, 3]

print(numeros)

numeros.append(4)

print(numeros)

numeros.insert(0, 0)

print(numeros)

numeros.remove(2)

print(numeros)

numerosRemovidos = numeros.pop(2)

print(numeros)
print(numerosRemovidos)

numerosDesordenados = [4, 2, 3, 1, 0]

numerosDesordenados.sort()

print(numerosDesordenados)

numerosDesordenados.reverse()

print(numerosDesordenados)

numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

print(numeros)

numerosImpares = [n for n in numeros if n % 2 != 0]

print(numerosImpares)