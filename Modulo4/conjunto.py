#conjuntos para coleções não ordenadas de elementos únicos

conjuntoA = { 1, 2, 3, 4}
conjuntoB = { 4, 5, 6, 7}

print(conjuntoA)
print(conjuntoB)

uniao = conjuntoA | conjuntoB

print(uniao)

intersecao = conjuntoA & conjuntoB

print(intersecao)

diferenca = conjuntoA - conjuntoB

print(diferenca)

diferencaSimetrica = conjuntoA ^ conjuntoB

print(diferencaSimetrica)