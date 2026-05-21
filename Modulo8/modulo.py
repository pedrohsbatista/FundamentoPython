import math
from math import sqrt
import random
import datetime
#import string
from tools import string, int

raizQuadrada = math.sqrt(100)
print(raizQuadrada)

raizQuadrada = sqrt(25)
print(raizQuadrada)

numeroAleatorio = random.randint(1, 25)
print(numeroAleatorio)

dataAtual = datetime.datetime.now()
print(dataAtual)

print(string.toUpper("Pedro"))

print(string.toLower("Pedro"))

print(string.equal("PEDRO", "pedro"))

print(int.media(1, 2, 3, 4, 5))