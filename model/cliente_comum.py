from model.cliente import Cliente


class ClienteComum(Cliente):
    def calcular_desconto(self, valor):
        return valor  # paga o valor integral
