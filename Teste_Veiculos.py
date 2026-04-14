from Barco import Barco
from Carro import Carro

carro_01 = Carro('Ford', 'Focus', 4, 'preto')
barco_01 = Barco('Agua Marinha', 'Super Nova', 2, 3)

carro_01.ligar()
barco_01.ligar()

print(carro_01.exibir_dados())
print(barco_01.exibir_dados())