def mostrarTexto():
    print("OI")

mostrarTexto()

def mostrarTexto(nome):
    print(f"OI, {nome}")

mostrarTexto("Pedro")

def soma(a, b):
    return a + b

resultado = soma(1, 3)
print(resultado)
    
exponenciacao = lambda x: x ** 2
print(exponenciacao(10))

def media(*numeros):
    """
    Obter média

    Args: 
       numeros: números a serem somados para obter a média

    Returns: 
      float: retorna a média
    """
    soma = sum(numeros)
    quantidade = len(numeros)
    return soma / quantidade

resultadoMedia = media(10, 20, 30, 40, 50)

print(resultadoMedia)
   