from Calendario import Calendario
from Relogio import Relogio

class SmartWatch(Relogio, Calendario):
    def exibir_data_hora(self):
        super().exibir_data()
        super().exibir_horas()