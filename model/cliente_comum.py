from model.cliente import Cliente


class ClienteComum(Cliente):
    TIPO = "comum"

    def calcular_desconto(self, valor):
        return valor  # paga o valor integral
