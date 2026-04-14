from Veiculo import Veiculo

class Barco(Veiculo):
    def __init__(self, marca, modelo, ancora, velas):
        super().__init__(marca, modelo)
        self.ancora = ancora
        self.velas = velas

    # Reescrita (override)
    # Para realizarmos uma reescrita, devemos criar uma funcao com o mesmo
    # nome da original e os mesmos parametros

    def exibir_dados(self):
        return  f'{super().exibir_dados()}'\
                f', Quantidade de ancoras: {self.ancora}'\
                f', Quantidade de velas: {self.velas}'