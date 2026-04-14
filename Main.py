from Cao import Cao
from Gato import Gato

animal_01 = Cao('Caramelo')
animal_02 = Gato('Gigi')

print(animal_01.nome)
print(animal_02.nome)
print()
animal_01.comer()
animal_02.comer()
print()
animal_01.emitir_som()
animal_02.emitir_som()
print()
animais = [animal_01, animal_02]
for x in animais:
    x.emitir_som()
