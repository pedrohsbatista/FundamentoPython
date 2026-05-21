try:
    resultado = 10 / 0
    print(resultado)
except ZeroDivisionError:
    print("Erro: Divisão por zero")


try:
    resultado = 10 / 0
    print(resultado)
except ZeroDivisionError:
    print("Erro: Divisão por zero")
except ValueError:
    print("Erro: Valor inválido")    

try:
     arquivo = open("./Modulo6/arquivo.txt", "r")          
except FileNotFoundError:
     print("Erro: Arquivo não encontrado")
finally:
     arquivo.close()


def mostrarErro():
    raise Exception("Teste")

try:
   mostrarErro()
except Exception as e:
    print(f"Erro: {e}")
