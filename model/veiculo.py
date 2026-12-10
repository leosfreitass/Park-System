from abc import ABC, abstractmethod


class Veiculo(ABC):
    def __init__(self, placa, modelo, cliente):  # Quando carro for instanciado ele deverá receber como parâmetro placa e modelo
        self._placa = placa # atributo protegido -> Como só existe o "get", o Python não deixa atribuir, e o atributo vira somente leitura. 
        self._modelo = modelo
        self._cliente = cliente  # o veículo tem um cliente (o dono)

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
