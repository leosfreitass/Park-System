from abc import ABC, abstractmethod

class Cliente(ABC):
    def __init__(self, nome):
        self._nome = nome

    @property
    def nome(self):
        ...  # devolva o valor guardado

    @abstractmethod
    def calcular_desconto(self, valor):
        ...  # sem implementação aqui
