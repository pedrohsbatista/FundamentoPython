pessoa = { "nome": "Pedro", "idade": 30 }

print(pessoa.keys())
print(pessoa.values())
print(pessoa.items())

pessoa.update({"nome": "Pedro Henrique"})
print(pessoa)

pessoa.update({"email": "email@teste.com"})
print(pessoa)