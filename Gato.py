from Animal import Animal

class Gato(Animal):
    # Reescrita (override)
    # Para realizarmos uma reescrita, devemos criar uma funcao com o mesmo
    # nome da original e os mesmos parametros
    def emitir_som(self):
        print('Miau miau...')