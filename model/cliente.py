from abc import ABC, abstractmethod


class Cliente(ABC): # Molde de todos os clientes do estacionamento. É abstrata porque não existe "cliente genérico": só os tipos concretos (comum, VIP, mensalista) podem ser criados.

    def __init__(self, nome):
        self._nome = nome  # atributo protegido

    @property
    def nome(self):
        return self._nome

    @abstractmethod
    def calcular_desconto(self, valor):
        #Recebe o valor bruto e devolve o valor que o cliente vai pagar.
        pass
