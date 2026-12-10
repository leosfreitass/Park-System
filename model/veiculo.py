from abc import ABC, abstractmethod


class Veiculo(ABC):
    def __init__(self, placa, modelo, cliente):  # Quando carro for instanciado ele deverá receber como parâmetro placa e modelo
        self._placa = placa # atributo protegido -> Como só existe o "get", o Python não deixa atribuir, e o atributo vira somente leitura. 
        # Se você quisesse permitir mudar, com validação, escreveria um @saldo.setter. 
        # A placa de um veículo não deveria mudar depois que ele é criado, então "somente leitura" é a justificativa real aqui.
        # mas e se a pessoa tiver anotado errado a placa? Como faz pra modificar?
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
