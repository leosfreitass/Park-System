from abc import ABC, abstractmethod


class Cliente(ABC):
    TIPO = None

    def __init__(self, nome):
        nome = (nome or "").strip()
        if not nome:  # a própria classe garante que nunca existe cliente sem nome
            raise ValueError("O nome do cliente não pode ser vazio.")
        self._nome = nome  # atributo protegido

    @property
    def nome(self):
        return self._nome  # somente leitura: não há setter

    @abstractmethod
    def calcular_desconto(self, valor):
        """Recebe o valor bruto e devolve o valor que o cliente vai pagar."""
        pass
