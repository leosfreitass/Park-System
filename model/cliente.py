from abc import ABC, abstractmethod


class Cliente(ABC):
    """Molde de todos os clientes do estacionamento.

    É abstrata porque não existe "cliente genérico": só os tipos concretos
    (comum, VIP, mensalista) podem ser criados. Cada tipo decide, por conta
    própria, quanto desconta (polimorfismo).
    """

    # Chave usada no cadastro e na persistência. Cada subclasse define a sua.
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
