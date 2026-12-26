double = lambda x : x * 2
print(double(5))  # Output: 10
print(double(17))
carré = lambda x : x ** 2
print(carré(4))  # Output: 16
print(carré(7))
aireCcarré = lambda x : x * x
print(aireCcarré(3))  # Output: 9
print(aireCcarré(4))
#function qui multiplier 
def multiplier(x):
  return lambda n: n * x

doubler = multiplier(2)
triplé = multiplier(3)
quadriplé = multiplier(4)
print(doubler(5))  # Output: 10
print(triplé(5))    # Output: 15
print(quadriplé(5))  # Output: 20
#créer un fonction qui retourne la puissance d'un nombre
def puissance(x):
  return lambda n: n ** x

carre = puissance(2)
cube = puissance(3)
print(carre(4))  # Output: 16
print(cube(4))   # Output: 64