numeros = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

for numero in numeros:
  print(numero)

print("---")

numero = numeros[9]

while numero > 5:
   print(numero)
   numero -= 1

print("---")

while True:
    print(numero)
    numero += 1
   
    if (numero > 10):
      break

print("---")

for numero in numeros:
   if numero % 2 == 0:
      continue
   print(numero)