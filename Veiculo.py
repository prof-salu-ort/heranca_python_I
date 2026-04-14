class Veiculo:
    def __init__(self, marca, modelo):
        self.marca = marca
        self.modelo = modelo

    def ligar(self):
        print(f'{self.modelo}: motor ligado')

    def exibir_dados(self):
        return  (f'{__name__} --> '
                 f'Marca: {self.marca} '
                 f', Modelo: {self.modelo}')