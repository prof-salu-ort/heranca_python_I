from Animal import Animal

class Cao (Animal):
    # Reescrita (override)
    # Para realizarmos uma reescrita, devemos criar uma funcao com o mesmo
    # nome da original e os mesmos parametros
    def emitir_som(self):
        print('Au au...')
