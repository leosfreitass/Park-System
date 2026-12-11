from abc import ABC, abstractmethod


class Veiculo(ABC):
    def __init__(self, placa, modelo, cliente):  
        self._placa = placa 
        self._modelo = modelo
        self._cliente = cliente  

    @property
    def placa(self):
        return self._placa

    @property
    def modelo(self):
        return self._modelo

    @property
    def cliente(self):
        return self._cliente

    @abstractmethod
    def calcular_tarifa(self, horas):
        pass
