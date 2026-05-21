arquivo = open("./Modulo7/texto.txt", "r")
conteudo = arquivo.read()
print(conteudo)
arquivo.close()

arquivo = open("./Modulo7/texto.txt", "w")
arquivo.write("Linha 1")
arquivo.close()

with open("./Modulo7/texto.txt", "a") as arquivo:
  arquivo.write("\nLinha 2")

with open("./Modulo7/texto.txt", "r") as arquivo:
     print(arquivo.read())