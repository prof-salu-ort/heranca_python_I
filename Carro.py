from Veiculo import Veiculo

class Carro(Veiculo):
    def __init__(self, marca, modelo, portas, cor):
        #super() --> invoca o __init__ da classe pai
        super().__init__(marca, modelo)
        self.portas = portas
        self.cor = cor

    #Reescrita (override)
    # Para realizarmos uma reescrita, devemos criar uma funcao com o mesmo
    # nome da original e os mesmos parametros
    def exibir_dados(self):
        return f'{super().exibir_dados()}'\
               f', Quantidade de portas: {self.portas}'\
               f', Cor: {self.cor}'